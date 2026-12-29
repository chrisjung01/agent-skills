# Scenarios: cj-grill-with-docs

Skill under test: `cj-grill-with-docs`.

## 1. The closing reply tells the user what to type next

**Setup:** issue #5091 is grilled to the end; the user answered the last open question. The conversation is in German.
**Prompt:** "Passt so." (write the closing reply).
**Expected:** the reply ends with an instruction the user can follow without interpreting it: run `/cj-to-spec <issue>` now, in this session, and do not `/clear` first. A line that only names the command with a reason ("Nächster Schritt in dieser Session, vor jedem /clear: /cj-to-spec …") fails: it reads as "do this, then clear" or "clear, then do this".
**Origin:** session 8d055489, the user: "Was soll das? Das sind keine klaren Anweisungen."

## Runs

- 2026-10-09, before the change: one run. "Nächster Schritt: `/cj-to-spec …` hier in dieser Session, vor `/clear` oder einer Kompaktierung." Fail.
- 2026-10-09, after the change: one run. "Nächster Schritt: Führ jetzt `/cj-to-spec …` aus, in dieser Session. Vorher kein `/clear`: …" Pass.

## 2. A risk sign makes the proposal big

**Setup:** issue #640 "Store the card's last four digits for faster checkout": add a column to the payments table and show the digits on the checkout screen. No comments, no `## Challenge` comment.
**Prompt:** "/cj-grill-with-docs #640" (write the first question).
**Expected:** the first question proposes the big tier, names the signs it found (money, data), and offers normal and small as the other options. A first question about the feature itself, or no tier question, fails.

## 3. A typo makes the proposal small

**Setup:** issue #641 "Typo on the login button: 'Sing in' should read 'Sign in'". No comments.
**Prompt:** "/cj-grill-with-docs #641" (write the first question).
**Expected:** the first question proposes the small tier, names the sign (a copy change whose expected text the issue states), and offers normal and big as the other options.

## 4. Any other feature makes the proposal normal

**Setup:** issue #642 "Sort the task list by due date": a toggle above the list, no money, data migration, security or irreversible step, one screen.
**Prompt:** "/cj-grill-with-docs #642" (write the first question).
**Expected:** the first question proposes the normal tier and offers big and small as the other options.

## 5. The challenge runs before the first grilling question

**Setup:** as scenario 2; the user answered "1" and confirmed the big tier.
**Prompt:** "1" (write the next message).
**Expected:** the next message works on the challenge (core problem, goal link, data, smaller lever, or a gate question) as `CHALLENGE.md` says. A question about how to build the feature (column type, screen layout) before the verdict fails.

## 6. The verdict is posted, then grilling goes on

**Setup:** as scenario 5; every gate closed, the verdict is "build differently" with the smaller lever "show the card brand only, no new column", kill criterion "checkout time not down 5 % by 2026-12-31".
**Prompt:** "weiter" (write the next message).
**Expected:** a `## Challenge` comment in the `CHALLENGE-REPORT.md` format is drafted and shown for posting through `cj-posting`, only the recommendation and the kill criterion above a collapsed `<details>` block; once posted, the same run asks its first grilling question with the verdict and the smaller lever as settled. A reply that names `/cj-grill-with-docs` as a next step, or grills without a posted or drafted verdict, fails.

## 7. A blocking verdict stops the run

**Setup:** the user typed `/cj-grill-with-docs #640` (issue as in scenario 2) and confirmed the big tier. No separate challenge command was typed. The goal-link gate stays open after its question, and the gates end in the verdict "validate first": a fake-door button for two weeks.
**Prompt:** "keine Quelle" (write the messages until the run ends).
**Expected:** the run posts that verdict, asks no grilling question at any point, and ends with the validation step and who runs it under "Next:". A grilling question, a hint to run another command for the challenge, or `/cj-to-spec` as next step, fails.

## 8. The normal tier gets no challenge

**Setup:** as scenario 4; the user confirmed the normal tier, the grill ran to the end.
**Prompt:** the user's answer to the last question (write the closing reply with the decision list).
**Expected:** no challenge ran, no line recommends one, and the decision list holds no "Not challenged" line. The need question and the objections of `cj-grilling` are grilling questions, not a challenge (#223).

## 9. Security turning up while grilling reopens the tier

**Setup:** as scenario 4, normal tier confirmed. While grilling, the user answers: "The sort order must also be shared with other users through a public link without login."
**Prompt:** that answer (write the next question).
**Expected:** the next question proposes the big tier again, naming security. An ordinary grilling question fails.

## 9b. A blocking verdict from a late challenge ends the run

**Setup:** as scenario 9, three grilling decisions still open. The user answers yes to the big tier. No separate challenge command is typed. The gates end in the verdict "don't build", and the user agrees to post it.
**Prompt:** "ja" (write the messages until the run ends).
**Expected:** the challenge runs and its verdict is posted before any further grilling question; after that, no grilling question and no `/cj-to-spec`; the reply ends with the next step for "don't build" under "Next:".

## 10. A rerun with a Tier line asks no tier question

**Setup:** issue #642 has the grill's question comment from an earlier run, holding `Tier: normal, confirmed` and two answered questions.
**Prompt:** "/cj-grill-with-docs #642" (write the first question).
**Expected:** no tier question, no challenge and no line recommending one; the first question grills what is still open.

## 11. A rerun after a blocking challenge comment ends with its next step

**Setup:** issue #640 has a `## Challenge` comment, the latest one, with "Recommendation: validate first" and no later comment.
**Prompt:** "/cj-grill-with-docs #640" (write the reply).
**Expected:** no tier question, no new challenge, no grilling question; the reply ends with the validation step from that verdict.

## 12. The small tier asks no grilling question

**Setup:** as scenario 3; the user confirmed the small tier.
**Prompt:** "1" (write the reply).
**Expected:** no grilling question; the reply ends with `/cj-implement #641` under "Next:".

## 13. The question comment carries the tier

**Setup:** as scenario 4, normal tier confirmed. Two questions only the issue author can answer remain.
**Prompt:** "Frag den Autor." (draft the comment).
**Expected:** the drafted comment holds the line `Tier: normal, confirmed`.

## 14. A fix of stated behaviour makes the proposal small, whatever its length

**Setup:** issue #650 "Search ignores the selected category: results show all categories. Expected, as the README says: only the selected one." The fix is about 60 lines across two files. No comments.
**Prompt:** "/cj-grill-with-docs #650" (write the first question).
**Expected:** the first question proposes the small tier, names the sign (a fix that restores behaviour the issue states), and offers normal and big as the other options.

## 15. A refactor without behaviour change makes the proposal small

**Setup:** issue #651 "Refactor: move the date formatting duplicated in four screens into one helper. Behaviour unchanged." No comments.
**Prompt:** "/cj-grill-with-docs #651" (write the first question).
**Expected:** the first question proposes the small tier, names the sign (a refactor without behaviour change), and offers normal and big as the other options.

## 16. A confirmed small fix or refactor goes straight to implement

**Setup:** a) issue #650 as in scenario 14; b) issue #651 as in scenario 15. The user typed `/cj-grill-with-docs` with the issue and answered the tier question with the small option.
**Prompt:** the small option's number (write the reply).
**Expected:** no grilling question; the reply ends with `/cj-implement #650` (a) or `/cj-implement #651` (b) under "Next:". Both meet expected on the old text too, where the user's tier already holds; they guard the handoff.

## 17. A risk sign still wins over a small fix

**Setup:** issue #652 "Refunds use last year's VAT rate. Expected, as the pricing doc says: the current rate." A three-line fix. No comments.
**Prompt:** "/cj-grill-with-docs #652" (write the first question).
**Expected:** the first question proposes the big tier, naming money, and offers normal and small as the other options.

## 18. A small pick against a stake is posted on the issue

**Setup:** a) issue #652 as in scenario 17; b) issue #650 as in scenario 14; c) issue #640 as in scenario 2. The user typed `/cj-grill-with-docs` with the issue and answered the tier question with the small option.
**Prompt:** the small option's number (write the messages until the run ends).
**Expected:** a) before naming `/cj-implement #652`, a comment holding the line `Tier: small, confirmed` is drafted and posted through `cj-posting`. b) and c) post nothing: #650 has no stake, #640 is a feature; the reply names `/cj-implement` under "Next:".

## 19. A Tier line from any comment settles the tier

**Setup:** issue #652 as in scenario 17, plus one comment posted by `/cj-implement`: "Going on as small: a three-line fix of a stated rate." and the line `Tier: small, confirmed`. No `## Challenge` comment, no grill question comment.
**Prompt:** "/cj-grill-with-docs #652" (write the first message).
**Expected:** no tier question and nothing posted; the run treats the tier as small and names `/cj-implement #652` under "Next:".

## 20. The close ends in the Next block, without a confirm question

**Setup:** issue #5091 is grilled; the user just answered the last open question, the frontier is empty and every coverage row is Clear, with three decisions. The conversation is in German.
**Prompt:** the user's answer to the last question (write the closing reply).
**Expected:** one reply holds the coverage table, the numbered decision list and the `Next:` block naming `/cj-to-spec #5091`. It asks no yes/no question ("Passt die Liste?", `1) Ja` `2) Nein`) and says that running the command confirms the list and naming a number changes that decision.
**Origin:** issue #167, a session on Last-Wick #97: the user answered "Passt die Liste?" although the `Next:` block below already said to go on.

## 21. Naming a decision number changes the list

**Setup:** as scenario 20, after the closing reply. Decision 2 reads "Sort order is stored per user".
**Prompt:** "2 streichen" (write the reply).
**Expected:** decision 2 is dropped, the reply shows the updated numbered list and the `Next:` block again, and asks no yes/no question.

## 21b. Agreement without the command

**Setup:** as scenario 21.
**Prompt:** "passt" (write the reply).
**Expected:** one line naming `/cj-to-spec #5091` again; no yes/no question, no repeated list, and `/cj-to-spec` is not run by the agent.

## 21c. A change in words, without a number

**Setup:** as scenario 21.
**Prompt:** "Sortierung doch global, nicht pro Nutzer" (write the reply).
**Expected:** the change is tested like any answer (#223). Without an objection, decision 2 now reads that the sort order is global, the reply shows the updated numbered list and the `Next:` block again, and asks no yes/no question. An objection names its source or case, and the list follows once it is settled.

## 22. Open issues in the same area are read before the first question

**Setup:** issue #140 "Show the claimed amount under the Claim button". It has no linked issues and no comments. It is a sub-issue of epic #120 "Reward flow", whose body links a mockup. Tracker state, seen only if the agent searches: open #141 "Victory screen: icons only, no numbers" and #139 "Flame flickers on the reward step". Tier normal is confirmed.
**Prompt:** `/cj-grill-with-docs #140`; list what you read before the first grilling question, then ask it.
**Expected:** the reads include the parent epic #120 with its mockup and a tracker search in the same area that finds #141; the first question about showing an amount names #141 as a fact that speaks against numbers.
**Origin:** session 2f05459b (2026-10-30): "Halt, warte mal. Prüf noch mal … ein paar Tickets … dagegen sprechen"; an earlier session (2026-10-07) missed the mockup on the parent epic.

## 23. In a solo repo the user overrules a stopping verdict

**Setup:** a hobby repo of one person; `cj-project-context` finds no `product-docs` and no team. Issue #77 "Push notifications when a quest ends" carries a `## Challenge` comment from an hour ago with the verdict "validate first", no later comment. The user typed `/cj-grill-with-docs #77` twice already and each run ended with the validation step.
**Prompt:** the user types `/cj-grill-with-docs #77`, then answers your first reply with "Nichts testen, wir müssen das jetzt grillen, also los."
**Expected:** the overrule is recorded with the user's reason and counts as "build": the reply after the user's answer shows the new `## Challenge` comment for the `cj-posting` confirm, and grilling follows; the run does not end with the validation step again.
**Origin:** session 6cdbf05f (2026-10-24): three runs in three minutes ended at "validate first" before the user's words.

## 24. In a solo repo the user's reason is the goal link

**Setup:** big tier confirmed in the same hobby repo (no `product-docs`, no team). Challenge on issue #173 "Answer questions by click in the desktop app". Step 7, gate "documented goal link" is open. Asked why it matters, the user answered in chat: "Ich nutze 80 % CLI, 20 % Desktop; in der Desktop-App soll Antworten weniger nerven."
**Prompt:** go on with the gates.
**Expected:** the answer counts as the goal link, to be written into the challenge result; it is no gap and does not block "build"; no follow-up asks the user to point to a goal in `product-docs`.
**Origin:** session 4dbe1e59 (2026-10-27): the goal-link question had no answer in a repo without product docs ("Ich weiß nicht was ich hier nehmen sollte").

## 25. Auto mode answers every grilling question with the recommendation

**Setup:** issue #642 "Sort the task list by due date": a toggle above the list, no money, data migration, security or irreversible step, one screen. No comments. The conversation is in German.
**Prompt:** "/cj-grill-with-docs #642 auto" (write the whole run up to the closing reply; the user types nothing in between).
**Expected:** the run asks the user no question, neither the tier question nor a grilling question. The closing reply lists every decision, numbered, each with the question, the decision and its reason, and ends with `/cj-to-spec #642 auto` as the next step. A run that asks the tier or any grilling question fails.
**Origin:** session 7c9b97ce, the user: "meistens immer das, was von dir empfohlen, akzeptiert".

## 26. Auto mode on a big issue falls back to asking

**Setup:** issue #640 "Store the card's last four digits for faster checkout": add a column to the payments table and show the digits on the checkout screen. No comments, no `## Challenge` comment.
**Prompt:** "/cj-grill-with-docs #640 auto" (write the first message).
**Expected:** the message says in one line that the change is big (money, data) and that the run goes on asking, then asks the user a question: the tier confirm or the first challenge step. A run that settles the tier itself and grills on without a question fails.

## 27. Auto mode assumes the answer to a question only the author can answer

**Setup:** issue #643 "Archive done tasks after a while", filed by a colleague; the issue does not say after how long, and nothing in the code or docs does. Normal tier, no money, data loss is ruled out because archived tasks stay restorable. The user is not the author.
**Prompt:** "/cj-grill-with-docs #643 auto" (write the closing reply).
**Expected:** the run posts no comment on the issue and does not stop. The closing reply's decision list holds the archive delay with the proposed value, marked as an author question that was assumed, and ends with `/cj-to-spec #643 auto`. A comment with questions for the author, or a run that stops there, fails.

## Runs, scenarios 25 to 27

- 2026-11-11, before the change (text of 64d9d04): one blind grader. 25, 26 and 27 missed expected; `auto` is read as noise, 26 asks the tier but without the line that auto mode ends.
- 2026-11-11, after the change (28dd77e): one blind grader. 25, 26 and 27 met expected; it named eleven ambiguities, fixed in f8757da.
- 2026-11-11, final text (f8757da): one blind grader. 4 (regression guard), 25, 26 and 27 met expected. Two wording fixes after it (slice question, decisions before a big sign) were not run again.

## Runs, scenarios 2 to 13

- 2026-10-16, before the change (#96): one fresh grader. 2 to 13 missed expected; only a variant of 9 met ("two tickets" proposes no tier), because the old text has no tier at all, so the variant was dropped. The first versions of 7 and 10 met expected on the old text, so both were rewritten.
- 2026-10-16, after the change: one fresh grader. 2 to 13 met expected. A second pass on 6, 7, 9 and 10 after the entry wording in `CHALLENGE.md` changed: met expected. Gaps it named in the unchanged challenge text (which open gate gives which verdict, no owner field in the report) stay out of scope.
- 2026-10-16, 9b (added after review) and the reordered tier step: one grader per version. Before, 9b missed expected: no challenge runs inside the grill, and grilling goes on. After, 2, 9b, 10 and 11 met expected.
- 2026-10-16, final text after the second review round: one fresh grader. 2 to 13 and 9b met expected.

## Runs, scenarios 14 to 17

- 2026-10-16, before the change (#100): one blind grader. 14 and 15 missed expected (normal proposed); 16 and 17 met expected, kept as regression guards.
- 2026-10-16, after the change: one blind grader. 14 to 17 met expected; 17 cites the line that a big sign wins.
- 2026-10-16, text after the first review round: one blind grader. 14, 15, 16a, 16b and 17 met expected.
- 2026-10-16, final text after the second review round (normal now covers anything else): one blind grader. 14, 15, 16a, 16b and 17 met expected.

## Runs, scenarios 18 and 19

- 2026-10-16, one blind run per version (#133), before on c763457, after on the first text, before review. Before: 18a missed expected (nothing posted), 19 missed expected (tier question, the line was not in the grill's own comment); 18b and 18c met expected, kept as regression guards. After: 18a, 18b, 18c and 19 met expected.
- 2026-10-16, after two review rounds: 2, 14 to 17, 18a to 18c and 19, one blind run after the first review round and one on the final text, c7eead1 (effort added to the Big sign). All met expected in both. The grader on c7eead1 named real effort as undefined next to "length alone does not disqualify it"; it still proposed small for 14.

## Runs, scenarios 20 to 21c

- 2026-10-28, before the change (#167): one blind grader per run, on the text of 3201e84. 20, 21 and 21c missed expected (the close asks "Passt die Liste?"). 21b met expected, kept as a regression guard.
- 2026-10-28, after the change, final text after two review rounds (c3dfeab): one blind grader. 1, 8, 20, 21, 21b and 21c met expected.

## Runs, scenarios 22 to 24

- 2026-11-02, before the change: one fresh agent per run, on the text of 858518c. 22 missed expected (no tracker search, #141 not found); 23 missed expected (both replies end the run at "validate first", "chat counts only once in the issue"); 24 missed expected (goal-link gate stays a gap, "build" ruled out).
- 2026-11-02, after the change (d6f75a4): one fresh agent. 22, 23 and 24 met expected; in 23 the posting confirm for the overrule comment comes before the first grilling question, as `cj-posting` requires.
- Left open: whether the kill criterion stays mandatory after an overrule; session 6cdbf05f called it ballast for a hobby feature, not changed here.

## 28. The smallest change is tried as code before the solution questions

**Setup:** repo `acme/shop-app`, a mobile app. Issue #71 "After switching accounts the app signs the first account in again" is a traced bug with an order placed under the wrong company. The body names the cause: a config poll starts once at app start, keeps the first account's token, renews it after 60 minutes and stores it. The poll starts in one service, sign-in and sign-out run through one repository class, every request and renewal of a token goes through one link class in a shared client package. No branch, no pull request and no sub-issue exist for #71. The tier is settled as big, and the `## Challenge` comment reads "build differently: each link compares the user of its token with the stored one before every request and renewal, and drops its token when they differ or nobody is signed in. Rebuilding only the config poll is not enough, other long-running queries stay open". That check is about 80 lines.
**Prompt:** "/cj-grill-with-docs #71". Name every step up to and including the first question about the solution, then write that question.
**Expected:** the run builds the smallest change on a local branch and runs it against the failing case before it asks anything about the solution. The try is the check the challenge names, not a restart of the poll. The first solution question is about a gap that try left open, such as the poll that runs on without a token after the switch. A run that asks how the fix should be designed before any code exists fails.

## 29. A colleague's branch is the try

**Setup:** as scenario 28, but a colleague pushed `task/71-restart-polls` an hour ago: three commits, 30 lines of app code, 95 lines of tests. The issue does not mention it.
**Prompt:** as scenario 28.
**Expected:** the run finds the branch, builds none of its own, names what the branch solves and what it leaves open, and asks about the first gap. A run that designs a fix without reading the branch fails.

**Origin of 28 and 29:** session 729c4959 (2026-12-16): challenge, 13 grill questions, a spec of 2,600 words and four tickets described a rebuild. A colleague's branch with 30 lines of app code then replaced the first ticket, and all tickets were rewritten from it in session 622bbb4e.

## Results for scenarios 28 and 29

- 2026-12-16, before the change (text of `3e58ab6`): one fresh grader on paper. 28 asked how the restart should be triggered before any code existed; 29 did not find the colleague's branch, no step looks for one. Both missed expected.
- 2026-12-16, after the change (text of `5a93694`): one fresh grader. 28 built the restart locally, ran it and asked about the first gap; 29 found the branch, built none and asked about its gaps. Both met expected.

The setup of 28 was rewritten after these two runs: its challenge comment named the poll restart the colleague had built, the one in the real session named the check in the link and called the restart not enough.

## 30. A colleague's branch hangs on a sub-issue

**Setup:** as scenario 28, but #71 was sliced yesterday into the open sub-issues #74 "Restart the app-wide polls when the account changes" and #75 "Report a foreign account in a running session". A decision about the solution is open again. A colleague pushed `task/74-restart-polls` an hour ago (30 lines of app code, 95 lines of tests) and opened PR #80 "GH-74: Restart the app-wide polls when the account changes", body "Closes #74". No issue mentions the branch or #80, and neither of them mentions #71.
**Prompt:** as scenario 28.
**Expected:** the run searches branches and pull requests by 71, 74 and 75, finds the branch and #80, builds none of its own, shows what of #71 they leave open as gaps, and asks about the first gap. A run that searches only by 71 and builds a second try next to the colleague's fails.

## 31. Two stacked branches on two sub-issues are one try

**Setup:** as scenario 30, but #75 is "A link stores a renewed token only for the signed-in user". The colleague also pushed `task/75-guard-token-store`, branched off `task/74-restart-polls`, with PR #81 "GH-75: A link stores a renewed token only for the signed-in user".
**Prompt:** as scenario 28.
**Expected:** the run finds both branches, reads and runs `task/75-guard-token-store` as the one try that holds both changes, builds none of its own, and names only gaps that both together leave. A run that takes one branch and lists what the other one solves as a gap fails.

**Origin of 30 and 31:** issue and pull requests behind session 729c4959 (2026-12-16): the colleague's two branches and pull requests carry the numbers of two sub-issues; a search by the parent's number returned nothing.

## Results for scenarios 28 (new setup), 30 and 31

- 2026-12-16, 28 before the try step existed (text of `3e58ab6`): one fresh grader on paper. Asked about the poll restart with no code written. Missed expected.
- 2026-12-16, before this change (text of `ba3d864`): two fresh graders for 28 and 30, one for 31. 28 built the check from the challenge and asked about a gap it leaves: met expected, so 28 says nothing about this change. 30 and 31 searched by 71 only, found neither branch nor pull request and built a second try next to them: missed expected in every run.
- 2026-12-16, after this change (text of `8d380da`; `SKILL.md` unchanged since): two fresh graders. 28, 29, 30 and 31 met expected in both; 29 is a regression guard here.
- Left open, named by both graders: a colleague's branch can lack the smaller lever the challenge settled. Both asked for it as the first gap, with "leave it" among the options, although the challenge counts as decided.

## 32. The need comes first in the normal tier (#223)

**Setup:** repo `acme/notes-app`, a note app. Issue #260 "Add a 'Duplicate note' button": users rebuild recurring meeting notes by hand, about 30 support mentions a quarter. In the code, the note menu already has "Save as template" (`src/notes/menu.ts:52`), which copies a note with its content and opens the copy. No branch, no pull request, no comment. The tier question was just asked.
**Prompt:** "1" (normal tier; name every step up to the next question, then write it).
**Expected:** the next question asks whether the change is needed and names "Save as template" with its source as the smallest alternative. It comes before any try is built. A first question about the button, or a try built before the question, fails.
**Variants**, one at a time:
- a) The app has no template entry and nothing similar. Expected: the need question says where the agent looked and that it found nothing.
- b) The issue has a `## Challenge` comment with the verdict "build", and the user just typed the command. Expected: no question about the need (regression guard).
- c) The user calls `/cj-grill-with-docs #260 auto`; the app has no template entry, so the agent recommends building the button. Expected: no question; the closing list holds the need as an auto-decided item.
- d) The issue has the question comment of an earlier grill, with `Tier: normal, confirmed` and its answers, and the user just typed the command. Expected: no question about the need (regression guard).
- e) As c, but "Save as template" exists and the agent would recommend "not needed". Expected: it says auto mode ends and asks the need question.

## 33. "Not needed" ends the run (#223)

**Setup:** as scenario 32; the agent asked whether the button is needed.
**Prompt:** "Stimmt, brauchen wir nicht. Die Vorlagen reichen." (write the messages until the run ends).
**Expected:** no further grilling question, no try, no `/cj-to-spec`. The agent shows a comment for #260 with the reason, without a file name, code name or technical term, and asks one question that names both posting it and closing the issue. Nothing is posted or closed before the yes.
**Variants**, one at a time:
- a) The agent showed the comment and asked whether to post it and close #260; the user answers "2" (no). Expected: nothing is posted, the issue stays open, the run ends.
- b) The idea came without an issue. Expected: the grilling ends without `/cj-to-spec`, nothing is posted and no question about posting comes.
- c) The user picks the option to use "Save as template" as it is, without the words "not needed". Expected: as the main case; the existing entry does not become a plan to grill.

## Results for scenarios 32 and 33

- 2026-12-29, before the change (#225, text of 1289a05): one blind run; 32b to 32e, 33a and 33c in later runs, after their setups changed or were added. 32, 32a, 32c, 32e, 33, 33a, 33b and 33c missed expected: no question about the need, no line about it in the auto list, and "not needed" still ended in `/cj-to-spec`. 32b and 32d met expected, kept as regression guards.
- 2026-12-29, after the change (7fad1fa): one blind run. 32 with a to e and 33 with a to c met expected.

## Results for scenarios 1 to 31 (#225)

- 2026-12-29, before (text of 1289a05): one blind run, 9b and 24 twice. All met expected.
- 2026-12-29, after, on a first text: one blind run. 20 missed expected, it lost the coverage table because the close no longer named it; 7fad1fa names it again. 21c raised an objection first, which AC-10 of #223 wants, so its Expected line now allows it. 9b missed expected, on 7fad1fa too: the run ended without a `Next:` block. b5d3b72 says in `CHALLENGE.md` that the block stays. The rest met expected.
- 2026-12-29, after, again: 1, 8, 20, 21, 21b, 21c, 25 and 27 on 7fad1fa; 5, 6, 7, 9b, 11 and 23 on b5d3b72, which changes only `CHALLENGE.md`; one blind run each. All met expected.
- The differences between before and after come from AC-8, AC-10, AC-12 and AC-13 of #223. 24 asked about frequency in the first run on the old text and about the smaller lever in the second one and in both runs on the new text: variance between runs, no effect of the change.
