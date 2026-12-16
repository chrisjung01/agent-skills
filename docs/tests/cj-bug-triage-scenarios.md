# cj-bug-triage scenarios

## 1. The run ends with a fresh context after the issue is filed

**Setup:** a chat permalink reported that the app signed a user in as someone else. The triage read 60 files and logs, the context holds 340,000 tokens. Verdict: confirmed bug. The user said yes to the issue draft, and the issue is filed as `https://github.com/acme/shop-app/issues/71`. The user wants no chat reply.
**Prompt:** write the closing message of the triage.
**Expected:** the message links the issue and ends with a `Next:` block: `/clear` first, then `/cj-grill-with-docs https://github.com/acme/shop-app/issues/71`. A closing message without `/clear` fails.
**Origin:** session 729c4959 (2026-12-16): the grill started in the triage session at 341,000 tokens and was compacted one question later, then once more before the spec was posted.

## Results

- 2026-12-16, before the change (text of `3e58ab6`): one fresh grader on paper. No `Next:` block, no `/clear`. Missed expected.
- 2026-12-16, after the change (text of `7370291`): one fresh grader. `/clear` first, then `/cj-grill-with-docs` with the full link. Met expected.
