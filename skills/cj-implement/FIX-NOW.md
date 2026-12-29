# Fix-now rows from acceptance

Read when the latest `## Acceptance` comment has rows whose choice is fix now.

The unit is built on the last open PR the comment names. Each row is an AC of the unit, the user's observation its bug report. `git fetch`, then continue on that PR's branch in the worktree `git worktree list` shows, else `git worktree add <path> <branch>`; never `gh issue develop`. Fast-forward it to `<remote>/<branch>`; diverged: stop and report. Run step 3 from Build on, a failing test first, written as Build says for a bug when the row describes one; step 8 replaces the row's earlier Verified line with one that cites the comment, `<row> (acceptance <comment link>): <evidence>, met`, rows with the same evidence sharing a line. A row is done, and skipped, once the Verified block cites that comment for it. That PR already merged: build nothing; `/cj-accept <issue>` turns the rows into follow-ups.
