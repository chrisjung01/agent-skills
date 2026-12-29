# Typical wrong turns

| Situation | Required reaction |
| --- | --- |
| No spec, issue looks clear, time pressure | Only a typo, copy change, fix or refactor as step 1 names uses the issue as its spec. Money, data, security or an irreversible step beats small unless the user confirmed small: ask once, unless the latest `Tier:` line or a `## Challenge` comment settles it. A feature, also one called a fix, goes back to `/cj-grill-with-docs` and `/cj-to-spec`; a fix without its intended behaviour, or an open decision: ask first. |
| No mode given, several tickets | An open PR of the spec, also with fix-now rows: no question, name the PR and its mode. None: ask once. Never pick `one-pr` yourself. |
| A ticket grows past about 400 lines | Stop and propose a split. A big PR is the problem this skill avoids. |
| A ticket spans several layers but stays under 400 lines | Print its `Part cut:` line and propose the part cut before any branch (step 2). The 400-line stop is the last net, not the trigger. |
| A ticket that needs a cut, without the user's no, is already built on one branch, no PR yet | Before step 6, propose the part cut and re-cut the commits: order them by part, fold fixups, give parts 1 to n-1 their own linked branches (`gh issue develop`, part n on n-1) at their last commit, keep the old branch as the last part. `git diff <old tip> HEAD` is empty, each part's checks are green on its own. Then steps 6 to 9 per part. Never one big PR. |
| Two blockers still open | The ticket waits. Never stack on a local merge of two branches. |
| Stacked base was squash-merged | `rebase --onto` the default branch, `--force-with-lease` on this ticket's branch only. |
| Tempted to run the full suite after each commit | Targeted tests while working, full checks once per PR. |
| A technical detail differs from the spec | Deviation comment and continue. Never edit the spec for it. |
| Inline implementation, tests green | Still run the independent review. No reviewer: no push. |
| Own evidence for every AC is at hand | Still dispatch the verifiers: one on low complexity, two on high, unless a `review:` argument says otherwise. A row is met only when every one calls it met. No subagent: no push. |
| An inverted condition leaves its test green | A test is missing. Write it, invert again until it turns red, and name the new test in the Verified line. Never call the AC met on the old test. No input can tell the inverted condition apart: remove the dead condition. |
| A test fails and the expectation looks wrong | Ask. Never change the expectation to match the code. |
| Body names a test or file the diff lacks | Fix the body or the diff. No PR until they match. |
| Body needs more than 20 lines to be true | The unit is too big. Propose a split, as with 400 changed lines. |
| Everything green, PR text ready | Push and open the PR without asking: a draft, or, for a small PR on the default branch in a repo whose `conventions` allow it, not a draft with auto-merge on after the push (not for a stacked PR, not for the last PR of a by-hand spec). Never run a direct merge. |
| Small PR, `conventions` silent on auto-merge or restricting it | Draft, no merge command. Silence is not a yes. |
| Exactly 100 changed lines, or 60 insertions and 45 deletions | Not small: draft, no auto-merge. |
| Small PR, its default-branch base has no required checks, or `gh pr merge --auto` fails | Not-draft PR without auto-merge, no direct merge; the report names the reason. |
| Branch name contains the issue number, so it is linked | Only `gh issue develop` links it. |
