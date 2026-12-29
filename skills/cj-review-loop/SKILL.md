---
name: cj-review-loop
description: Use when the user's own branch should get an independent review, either one pass after finishing a feature or before merging ("review my branch", "einmal reviewen"), or reviewed and fixed in rounds until no high or medium findings remain ("review loop", "review and fix", "review until green"). Not for someone else's PR; that is cj-review-teammate-pr.
---

# Review loop

A fresh reviewer judges the branch diff; you assess each finding and the user sees every one before you touch code. Two modes:

- **once**: one review, nothing fixed, the user decides. Default when the user asks for a review or one pass, and on a call with no words besides a base, `low` or `high`.
- **loop**: fix high and medium, run the checks, review again until nothing high or medium is open. Default when the user asks to fix or for rounds, and when another skill calls this one.

The review runs even when the change "is simple".

## Setup

1. Arguments: a bare `low` or `high` anywhere among them is the model argument (none is `low`); any other word is the base, otherwise the default branch. `BASE=$(git merge-base <base> HEAD)`. The diff is two commands, run from the repo root: `git diff $BASE`, plus `git ls-files --others --exclude-standard` for new files `git add` has not seen. Every round's reviewer gets both. Both empty: stop and say so.
2. Requirements: the plan, the issue with its acceptance criteria verbatim, or a one-paragraph description of what the change should do.
3. Checks (loop mode): Call the Skill tool with "cj-project-context" for: commands. None found: tell the user once that you work without checks.
4. Ledger, in the todo list or your head: per finding `id, section, severity, location, title, status, attempts`.
5. Call the Skill tool with "cj-reviewing" for the reviewer brief and the severity scale, and pass it the model argument as it came; no cost question is asked. Each round gets a new reviewer that sees only the ledger, never your history.

Done when base, requirements, checks (or their absence) and the reviewer brief are in hand.

## once

1. Dispatch the reviewer.
2. Show all findings unchanged, by section, with your one-line take per high and medium: agree, disagree with reason, or unsure. Add the `Reviewer and verifiers: <model>, effort <effort>` line from `cj-reviewing`, and after a run without `high` one sentence naming `/cj-review-loop high` (plus the base when one was given).
3. Ask one choice question: fix all high and medium, decide per finding (then one finding per question: fix, ignore, or something else), or switch to loop mode. Change and commit nothing before the answers.

Done when the user has decided per finding.

## loop (max 5 rounds)

1. **Review.** Dispatch the reviewer with the ledger.
2. **Assess.** Show every finding, low included. Per high and medium:
   - legitimate: fix it, `attempts += 1`
   - wrong or not applicable: `rejected`, with a concrete reason from code or tests; when in doubt, fix
   - low: ledger only
   Fix the root cause: find the other callers before adding a guard in one place. Call the Skill tool with "cj-static-analysis" for them. Change only what the findings name.
3. **Check.** Run every check from setup. Red: repair first; a fix that breaks a check counts as another attempt.
4. **Stop?**
   - done: no new and no `still_open` high or medium
   - escalate: a finding still open after 3 attempts; stop at once with the escalation report
   - round limit: after 5 rounds, stop with everything still open
   Otherwise the next round.

Report with the templates in [REPORT.md](REPORT.md): the escalation report on escalate, the final report otherwise. Write it scannable: first line: result or decision needed. Be extremely concise, sacrifice grammar; text others read keeps full sentences. One sentence per bullet, max 25 words. Three or more items: one per line, never inline; 3-5 per list, max 7, else two headings or a page. No nested lists; tables only if this skill names one; code, logs, commands, `Next:` blocks keep shape. Bold only for line-start labels, code font for paths, commands. Headings in the reader's terms, nothing generic like Scope. No made-up abbreviations; glossary terms written out unless abbreviated there; identifiers, paths, issue/PR numbers stay. Before the first question, call the Skill tool with `cj-asking`, follow it. Tables keep their shape.

Done when one stop condition holds and its report is shown.

## Hand-off

Everything the user reads goes through the `unslop` skill. The changes stay uncommitted in the working tree; the final report names it once as `Worktree: <absolute path> (branch <branch>)`, unless the calling skill says otherwise; commit and push are the user's call. Call the Skill tool with "cj-posting" before any push.

After the final report, pass the `fixed` findings with their id, location, title and problem to the lint skill, fix marked `uncommitted`: call the Skill tool with "cj-lint-from-findings". Skip it after an escalation report and in once mode.
