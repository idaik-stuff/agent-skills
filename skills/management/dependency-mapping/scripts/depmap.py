"""Cycles, critical path, slack and Mermaid map from a JSON of epics and dependencies."""
import json, sys
from collections import Counter, defaultdict

TYPES = {"blocking", "coupling", "alignment"}


def validate(data):
    errors, ids = [], set()
    for e in data.get("epics", []):
        for k in ("id", "team"):
            if not e.get(k):
                errors.append(f"epic without '{k}': {e}")
        if e.get("id") in ids:
            errors.append(f"duplicate epic: {e['id']}")
        ids.add(e.get("id"))
        for k in ("weeks", "target"):
            v = e.get(k)
            if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0):
                errors.append(f"{e.get('id')}: '{k}' must be a number >= 0")
    if not ids:
        errors.append("there are no epics")
    for d in data.get("dependencies", []):
        for k in ("from", "needs"):
            if d.get(k) not in ids:
                errors.append(f"dependency with unknown epic in '{k}': {d.get(k)}")
        if d.get("type") not in TYPES:
            errors.append(f"invalid type: {d.get('type')} (use {', '.join(sorted(TYPES))})")
    if errors:
        sys.exit("Invalid JSON:\n- " + "\n- ".join(errors))


def topo(ids, needs):
    """Topological order, plus whatever cannot be ordered (cycles and what hangs from them)."""
    pending, order = {i: set(needs[i]) for i in ids}, []
    while ready := [i for i in pending if not pending[i]]:
        for i in ready:
            del pending[i]
        order += ready
        for s in pending.values():
            s.difference_update(ready)
    return order, pending


def cycles(ids, needs):
    """Groups of epics that depend on each other."""
    def reach(start):
        seen, stack = set(), list(needs[start])
        while stack:
            n = stack.pop()
            if n not in seen:
                seen.add(n)
                stack += needs[n]
        return seen
    r = {i: reach(i) for i in ids}
    groups, done = [], set()
    for i in ids:
        if i in r[i] and i not in done:
            g = [j for j in ids if j == i or (j in r[i] and i in r[j])]
            done.update(g)
            groups.append(g)
    return groups


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit("Usage: depmap.py roadmap.json")
    with open(sys.argv[1], encoding="utf-8-sig") as f:
        data = json.load(f)
    validate(data)
    ep = {e["id"]: e for e in data["epics"]}
    deps = data.get("dependencies", [])
    needs, feeds = defaultdict(set), defaultdict(set)
    for d in deps:
        if d["type"] == "blocking":
            needs[d["from"]].add(d["needs"])
            feeds[d["needs"]].add(d["from"])
    team = lambda i: ep[i]["team"]
    critical = set()

    print("# Result\n\n## Cycles\n")
    order, pending = topo(ep, needs)
    for g in cycles(list(ep), needs):
        print(f"- **{', '.join(g)}** depend on each other ({', '.join(sorted({team(i) for i in g}))})")
    if not pending:
        print("None.")

    print("\n## Critical path\n")
    missing = [i for i in ep if ep[i].get("weeks") is None]
    if pending:
        print("Not calculated until the cycles are broken.")
    elif missing:
        print(f"Not calculated: missing duration for {', '.join(missing)}.")
    else:
        dur = {i: ep[i]["weeks"] for i in ep}
        start, end, late = {}, {}, {}
        for i in order:
            start[i] = max((end[n] for n in needs[i]), default=0)
            end[i] = start[i] + dur[i]
        total = max(end.values())
        for i in reversed(order):
            late[i] = min((late[n] - dur[n] for n in feeds[i]), default=total)
        slack = {i: late[i] - end[i] for i in ep}
        critical = {i for i in ep if abs(slack[i]) < 1e-9}
        print(f"Minimum duration: **{total:g} weeks** (ignoring team capacity).\n")
        print("| Epic | Team | Start | End | Slack | Target | Status |\n|---|---|---|---|---|---|---|")
        for i in sorted(ep, key=lambda i: (start[i], end[i])):
            goal = ep[i].get("target")
            state = "no target" if goal is None else (f"**LATE {end[i] - goal:g} wk**" if end[i] > goal else "on time")
            print(f"| {i}{' (critical)' if i in critical else ''} | {team(i)} | {start[i]:g} | {end[i]:g} | "
                  f"{slack[i]:g} | {'—' if goal is None else f'{goal:g}'} | {state} |")

    print("\n## Epics that block the most\n")
    block = sorted(((len(feeds[i]), i) for i in ep if feeds[i]), key=lambda t: (-t[0], t[1]))
    for n, i in block[:5]:
        print(f"- {i} ({team(i)}): directly blocks {n} ({', '.join(sorted(feeds[i]))})")
    if not block:
        print("None.")

    print("\n## Across teams\n\n| Team | With | Type | Count |\n|---|---|---|---|")
    cross = Counter((team(d["from"]), team(d["needs"]), d["type"]) for d in deps if team(d["from"]) != team(d["needs"]))
    for (a, b, t), n in sorted(cross.items(), key=lambda x: (-x[1], x[0])):
        print(f"| {a} | {b} | {t} | {n} |")

    print("\n## Unconfirmed\n")
    unconfirmed = [d for d in deps if not d.get("confirmed")]
    for d in unconfirmed:
        hot = " — **on the critical path**" if d["type"] == "blocking" and {d["from"], d["needs"]} <= critical else ""
        print(f"- {d['from']} ({team(d['from'])}) → {d['needs']} ({team(d['needs'])}): {d['type']}{hot}")
    if not unconfirmed:
        print("None.")

    # Mermaid: arrows go from what is needed to whoever waits for it.
    clean = lambda s: str(s).replace('"', "'").replace("\n", " ")
    num, lines, groups = {i: f"n{k}" for k, i in enumerate(ep)}, ["flowchart LR"], defaultdict(list)
    for i in ep:
        groups[team(i)].append(i)
    for k, (t, members) in enumerate(groups.items()):
        lines.append(f'  subgraph t{k}["{clean(t)}"]')
        lines += [f'    {num[i]}["{clean(i)}: {clean(ep[i].get("name", ""))}"]' for i in members] + ["  end"]
    for d in deps:
        a, b = num[d["needs"]], num[d["from"]]
        if d["type"] == "blocking":
            lines.append(f"  {a} --> {b}" if d.get("confirmed") else f"  {a} -. unconfirmed .-> {b}")
        else:
            lines.append(f"  {a} -. {d['type']} .- {b}")
    if critical:
        lines += ["  classDef critical stroke:#d33,stroke-width:3px", f"  class {','.join(num[i] for i in ep if i in critical)} critical"]
    print("\n## Map\n\n```mermaid\n" + "\n".join(lines) + "\n```")


if __name__ == "__main__":
    main()
