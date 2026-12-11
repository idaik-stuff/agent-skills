"""Hotspots of a git repository. Read-only, no author names."""
import argparse, json, re, subprocess, sys
from collections import Counter
from fnmatch import fnmatch
from itertools import combinations
from pathlib import Path

EXCLUDE = ["*.lock", "*package-lock.json", "*pnpm-lock.yaml", "*go.sum", "*.min.*", "*.map", "*.svg",
           "*.snap", "*.csv", "*CHANGELOG*", "*node_modules/*", "*vendor/*", "*dist/*", "*.pb.go"]
# Matches commit messages in English and Spanish.
FIX = r"\b(fix(es|ed)?|bug(fix)?|hotfix|revert|incident|arregl\w*|corrig\w*|correcci[oó]n\w*|incidencia)\b"


def git(repo, *args):
    r = subprocess.run(["git", "-c", "core.quotepath=false", "-C", str(repo), *args],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(f"git: {r.stderr.strip()}")
    return r.stdout


def lines(path):
    try:
        data = path.read_bytes()
    except OSError:
        return 0
    return 0 if b"\0" in data[:8000] else len(data.splitlines())


def rank(values):
    """Percentile 0-1; ties share a value."""
    ordered = sorted(set(values))
    top = max(len(ordered) - 1, 1)
    return {v: (i / top if len(ordered) > 1 else 1.0) for i, v in enumerate(ordered)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo")
    p.add_argument("--since", default="6 months ago")
    p.add_argument("--top", type=int, default=20)
    p.add_argument("--exclude", action="append", default=[], help="glob pattern; repeatable")
    p.add_argument("--fix-regex", default=FIX)
    p.add_argument("--max-files", type=int, default=100,
                   help="ignore commits touching more files than this (reformatting, migrations)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    root = Path(git(a.repo, "rev-parse", "--show-toplevel").strip())
    skip = EXCLUDE + a.exclude
    live = {f for f in git(root, "ls-files", "-z").split("\0")
            if f and not any(fnmatch(f, g) or fnmatch("/" + f, g) for g in skip)}
    fix = re.compile(a.fix_regex, re.I)
    commits, churn, fixes, pairs, ignored, used = Counter(), Counter(), Counter(), Counter(), 0, 0

    # --no-renames: a renamed file starts from zero. %x1e separates commits.
    log = git(root, "log", f"--since={a.since}", "--no-merges", "--no-renames", "--numstat", "--format=%x1e%s")
    for block in log.split("\x1e")[1:]:
        subject, _, body = block.partition("\n")
        rows = [l.split("\t", 2) for l in body.splitlines() if l.count("\t") >= 2]
        if len(rows) > a.max_files:
            ignored += 1
            continue
        used += 1
        touched = []
        for add, rem, f in rows:
            if f in live:
                touched.append(f)
                commits[f] += 1
                churn[f] += sum(int(x) for x in (add, rem) if x.isdigit())
                fixes[f] += bool(fix.search(subject))
        if len(touched) <= 30:
            pairs.update(combinations(sorted(touched), 2))

    loc = {f: lines(root / f) for f in commits}
    files = [f for f in commits if loc[f]]
    rc, rl = rank([commits[f] for f in files]), rank([loc[f] for f in files])
    ranked = sorted(files, key=lambda f: (-rc[commits[f]] * rl[loc[f]], -commits[f], f))
    hot = [{"file": f, "score": round(rc[commits[f]] * rl[loc[f]], 2), "commits": commits[f],
            "lines_changed": churn[f], "fix_commits": fixes[f], "size": loc[f]} for f in ranked[:a.top]]
    together = []
    for (x, y), n in pairs.most_common():
        if n < 3:
            break
        ratio = n / min(commits[x], commits[y])
        if ratio >= 0.5:
            together.append({"a": x, "b": y, "times": n, "ratio": round(ratio, 2),
                             "different_folder": Path(x).parent != Path(y).parent})
    together = sorted(together, key=lambda t: (not t["different_folder"], -t["times"]))[:a.top]
    shallow = git(root, "rev-parse", "--is-shallow-repository").strip() == "true"
    out = {"repo": root.name, "since": a.since, "commits_analysed": used, "bulk_commits_ignored": ignored,
           "shallow_clone": shallow, "hotspots": hot, "change_together": together}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    print(f"# Hotspots in {root.name} (since {a.since})\n\n{used} commits analysed; {ignored} bulk commits ignored.")
    if shallow:
        print("\n**WARNING: shallow clone; the history is incomplete.**")
    if not hot:
        print("\nNo changes in the period.")
        return
    print("\nScore = commit percentile × size percentile.\n\n"
          "| Score | File | Commits | Fixes | Lines changed | Size |\n|---|---|---|---|---|---|")
    for h in hot:
        print(f"| {h['score']:.2f} | `{h['file']}` | {h['commits']} | {h['fix_commits']} "
              f"({h['fix_commits'] / h['commits']:.0%}) | {h['lines_changed']} | {h['size']} |")
    if together:
        print("\n## Files that change together\n\n| A | B | Times | Ratio | Different folder |\n|---|---|---|---|---|")
        for t in together:
            print(f"| `{t['a']}` | `{t['b']}` | {t['times']} | {t['ratio']:.0%} | {'yes' if t['different_folder'] else 'no'} |")


if __name__ == "__main__":
    main()
