# After a merge (per-ticket stacks)

Read when an open PR of the spec says `Stacked on #<P>` and #P is merged.

After a squash merge git no longer recognises the merged PR's commits in the PR stacked on it, and GitHub may already have retargeted that PR to the default branch. Find each open PR of the spec whose description says `Stacked on #<P>` where #P is merged, then: `git fetch`, `git rebase --onto <remote>/<default branch> $(gh pr view <P> --json headRefOid -q .headRefOid) <ticket branch>`, `git push --force-with-lease`, `gh pr edit <n> --base <default branch>`, and drop the Stack line from its description. Only the ticket's own branch, never anyone else's.
