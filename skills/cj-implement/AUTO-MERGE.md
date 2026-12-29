# Small PRs and auto-merge

Read when `conventions` allow auto-merge for small agent PRs, before a PR opens, or when auto-merge is already on, before a push to that PR. SKILL.md says when it is allowed.

**Size** is read on the committed `HEAD` after `git fetch`: `git diff <remote>/<base>...HEAD --shortstat` (three dots: only the PR's own lines), insertions plus deletions, a missing part read as 0, tests and generated files counted, no path filter. Under 100 is **small**; 100 or more is not. `<base>` is the PR's own base.

- **Not small, stacked** (the base is not the default branch), **or with an after-PR row** (step 7): draft, no merge command; a stacked PR would merge into its predecessor's branch, which neither closes its ticket nor has required checks. A repo without drafts gets a normal PR, as before.
- **Allowed and small:** open it not as a draft. After the push, `gh api repos/<repo>/branches/<base>/protection` must list required status checks; then run `gh pr merge <n> --auto --squash`. Not for the last PR of a spec whose Acceptance line is by hand (see the report step), meaning a PR after which no ticket of the spec is left without a PR that closes it, and every `one-pr` PR: acceptance runs before that merge, so it stays not-draft without auto-merge and the report names the reason.
- **No required checks** (the API answers 403 or 404, or lists none) **or the merge command fails:** the PR stays open, not a draft, without auto-merge. Run no direct merge. The report names the reason.
- **A later run pushes to a PR with auto-merge on** (`gh pr view <n> --json autoMergeRequest` is not null) **and the diff reaches 100 or more:** before the push, `gh pr merge <n> --disable-auto`, and `gh pr ready <n> --undo` where the repo has drafts.
