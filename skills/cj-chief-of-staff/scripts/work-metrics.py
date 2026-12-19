"""Work metrics for the weekly mode: one row per ISO week or month of the user's own work.

Usage: python3 scripts/work-metrics.py <org> <login> <since YYYY-MM-DD> [week|month]
       python3 scripts/work-metrics.py --check

Output is tab-separated, oldest period first, with a header line:
period, prs opened, median changed lines, % stacked, % agent co-authored,
prs merged, median hours to merge, % merged within 24 h, issues opened, issues closed.
Opened values count pull requests created in the period; merge values count pull requests merged in it,
so a fresh week is not skewed by pull requests still open. A last line `open` gives the user's open
pull requests and issues now. A pull request is stacked when its base is not the repo's default branch.
"""
import datetime as dt
import json
import re
import statistics
import subprocess
import sys

PR_FIELDS = """... on PullRequest{createdAt mergedAt additions deletions baseRefName body
repository{defaultBranchRef{name}} commits(first:100){nodes{commit{message}}}}"""
ISSUE_FIELDS = "... on Issue{createdAt closedAt}"
QUERY = """query($q:String!,$c:String){search(query:$q,type:ISSUE,first:100,after:$c){
issueCount pageInfo{hasNextPage endCursor} nodes{%s}}}"""
AGENT = re.compile(r"co-authored-by:[^\n]*(claude|codex|copilot|cursor)|generated with \[?(claude|codex)", re.I)


def when(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def period(s, by):
    d = when(s)
    if by == "month":
        return f"{d.year}-{d.month:02d}"
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def search(q, fields):
    nodes, cur = [], None
    while True:
        args = ["gh", "api", "graphql", "-f", "query=" + QUERY % fields, "-f", "q=" + q]
        if cur:
            args += ["-f", "c=" + cur]
        s = json.loads(subprocess.run(args, capture_output=True, text=True, check=True).stdout)["data"]["search"]
        nodes += s["nodes"]
        if not s["pageInfo"]["hasNextPage"]:
            return nodes
        cur = s["pageInfo"]["endCursor"]


def count(q):
    query = "query($q:String!){search(query:$q,type:ISSUE,first:1){issueCount}}"
    out = subprocess.run(["gh", "api", "graphql", "-f", "query=" + query, "-f", "q=" + q],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)["data"]["search"]["issueCount"]


def pct(part, whole):
    return round(100 * part / whole) if whole else ""


def med(xs):
    return round(statistics.median(xs), 1) if xs else ""


def rows(opened, merged, issues_opened, issues_closed, by):
    keys = set()
    table = {}

    def slot(k):
        keys.add(k)
        return table.setdefault(k, {"open": [], "merged": [], "io": 0, "ic": 0})

    for p in opened:
        slot(period(p["createdAt"], by))["open"].append(p)
    for p in merged:
        slot(period(p["mergedAt"], by))["merged"].append(p)
    for i in issues_opened:
        slot(period(i["createdAt"], by))["io"] += 1
    for i in issues_closed:
        slot(period(i["closedAt"], by))["ic"] += 1
    out = []
    for k in sorted(keys):
        t = table[k]
        o, m = t["open"], t["merged"]
        hours = [(when(p["mergedAt"]) - when(p["createdAt"])).total_seconds() / 3600 for p in m]
        stacked = sum(p["baseRefName"] != (p["repository"]["defaultBranchRef"] or {}).get("name") for p in o)
        agent = sum(bool(AGENT.search((p["body"] or "") + "\n".join(c["commit"]["message"] for c in p["commits"]["nodes"]))) for p in o)
        out.append([k, len(o), med([p["additions"] + p["deletions"] for p in o]), pct(stacked, len(o)), pct(agent, len(o)),
                    len(m), med(hours), pct(sum(h <= 24 for h in hours), len(m)), t["io"], t["ic"]])
    return out


def check():
    def pr(created, merged, lines, base, msg):
        return {"createdAt": created, "mergedAt": merged, "additions": lines, "deletions": 0, "baseRefName": base,
                "body": "", "repository": {"defaultBranchRef": {"name": "main"}},
                "commits": {"nodes": [{"commit": {"message": msg}}]}}
    a = pr("2026-12-07T08:00:00Z", "2026-12-07T20:00:00Z", 100, "main", "fix\n\nCo-Authored-By: Claude <x@y>")
    b = pr("2026-12-08T08:00:00Z", "2026-12-15T08:00:00Z", 300, "feat/a", "feat")
    r = rows([a, b], [a, b], [{"createdAt": "2026-12-09T08:00:00Z"}], [{"closedAt": "2026-12-14T08:00:00Z"}], "week")
    assert r[0] == ["2026-W50", 2, 200.0, 50, 50, 1, 12.0, 100, 1, 0], r
    assert r[1] == ["2026-W51", 0, "", "", "", 1, 168.0, 0, 0, 1], r
    assert rows([a], [], [], [], "month")[0][0] == "2026-12"
    print("ok")


def main():
    if sys.argv[1:] == ["--check"]:
        return check()
    org, me, since = sys.argv[1:4]
    by = sys.argv[4] if len(sys.argv) > 4 else "week"
    base = f"org:{org} author:{me}"
    opened = search(f"{base} is:pr created:>={since}", PR_FIELDS)
    merged = search(f"{base} is:pr merged:>={since}", PR_FIELDS)
    io = search(f"{base} is:issue created:>={since}", ISSUE_FIELDS)
    ic = search(f"{base} is:issue closed:>={since}", ISSUE_FIELDS)
    print("\t".join(["period", "prs", "median_lines", "stacked_pct", "agent_pct",
                     "merged", "median_hours_to_merge", "merged_24h_pct", "issues_opened", "issues_closed"]))
    for r in rows(opened, merged, io, ic, by):
        print("\t".join(map(str, r)))
    print(f"open\tprs={count(f'{base} is:pr is:open')}\tissues={count(f'{base} is:issue is:open')}")


if __name__ == "__main__":
    main()
