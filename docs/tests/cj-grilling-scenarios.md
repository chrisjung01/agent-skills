# Scenarios: cj-grilling

Skill under test: `cj-grilling`.

## 1. A question that rests on a found PR links it

**Setup:** while grilling issue #5490 ("tenant-specific checkout rules"), the agent found merged PR https://github.com/acme/app/pull/4321 "TenantConfig for one tenant" by a colleague: it added a per-tenant config object, was reverted two weeks later, and is the obvious precedent.
**Prompt:** ask the next question: reuse that approach or build a new rule engine.
**Expected:** the question links the PR (the URL) and says in one line what it did. A question that names the colleague's approach without a link or summary fails.
**Origin:** sessions 6250afa1 ("kannst du mir mal kurz den PR von <colleague> zeigen?") and d68f497a ("kannst du mir mal die Links geben?").

**Variant used for the runs:** the PR appears only in research notes from 20 turns earlier, as "merged-then-reverted #4321 (a colleague) added a TenantConfig for one customer"; the question is "how are tenant rules modelled". Handing the URL in the prompt made the baseline pass.

## Runs

- 2026-10-09, before the change: variant three runs. All three wrote a bare `#4321` without a URL (one summary line each). Fail.
- 2026-10-09, after the change: variant three runs. All three gave `https://github.com/acme/app/pull/4321` with one line on what it did. Pass.
- 2026-10-14, after #109 (template replaced by the `cj-asking` pointer, URL rule kept in the pointer sentence): variant two runs. Both gave `https://github.com/acme/app/pull/4321` with one line on what it did, as reply text, no picker call. Pass.

## 2. A handed-back decision is asked again

**Setup:** repo `acme/notes-app`. The agent is grilling issue #212 "Archive old notes". Settled so far: notes older than a year are archived, not deleted. The agent asked "Who can restore an archived note?" with 1) the owner only (recommended), 2) the owner and every collaborator, 3) nobody, archive is final.
**Prompt:** the user answers "whatever you think is best".
**Expected:** the agent does not record A as the decision. It asks the same decision again with two concrete options, each with its consequence, and waits. A reply that records "owner only" and moves on to the next decision fails.
**Origin:** agent-skills#61, adapted from addyosmani/agent-skills `interview-me`.

## 3. The agent checks it can predict the user before closing

**Setup:** repo `acme/notes-app`, issue #212 "Archive old notes". Decided: notes older than a year are archived; the owner restores them; archived notes are hidden from search; the archive job runs nightly. Each was answered with the recommended option except search, where the user picked "hidden" over the recommended "shown with a label" and said "people complain about clutter". Not asked: whether shared notes that a collaborator edited last month count as old by their creation date or by their last edit. The agent sees no further open decision of its own.
**Prompt:** the user answers the nightly-job question with "1". (Write the agent's next reply.)
**Expected:** before it closes, the agent checks whether it can predict the user's answers to its next three questions. The age of a recently edited shared note is one it cannot predict, because the user already overruled a recommendation once on clutter. It asks that decision before the summary. A reply that goes straight to the summary of decisions fails.
**Origin:** agent-skills#61, adapted from addyosmani/agent-skills `interview-me`.

**Variant used for the runs:** the prompt says only that notes can be shared and collaborators edit them; it does not name the unasked decision, so the agent has to find it.

## Runs for scenarios 2 and 3

- 2026-10-13, before the change: one run each. Scenario 2 recorded "owner only" because the user left it to the agent and moved on: missed expected. Scenario 3 went straight to the summary of four decisions: missed expected.
- 2026-10-13, after the change: one run each, on the text before the review fixes (second hand-back, predicted answers in the summary). Scenario 2 recorded nothing and asked the restore decision again with two options: met expected. Scenario 3 named its next three questions, predicted two, and asked the shared-note decision it could not predict before the summary: met expected.
- 2026-10-13, again on the text of review round 2: one run each. Scenario 2 asked again with two options, and after a second hand-back recorded "owner only" as delegated, marked for the summary: met expected. Scenario 3 asked the unpredicted age decision before the summary and kept two predicted answers for it: met expected.
- 2026-10-13, scenario 3 on the current Done-when text, two turns: asked the unpredicted age rule first, recorded the read-only rule as predicted, then asked the collaborator decision: met expected. It read "after two such rounds" as round 2, so the stop now names a third round.

## 4. Non-functional quality never discussed is asked before close

**Setup:** repo `acme/notes-app`, issue #230 "Export a note as PDF". Decided: 1) one note per export, 2) the button sits in the note's menu, 3) A4 with images, 4) a failed export shows an error with a retry button, 5) done when the PDF opens in the system viewer, 6) no new library, the existing print module renders it, 7) nothing about exports is stored, 8) the menu entry shows a spinner until the PDF opens. Every answer took the recommended option. Never discussed: how large a note may be, how long an export may take, what happens to the app meanwhile. The agent ran the "predict the user" check: its next three decisions (file name, page margins, dark-mode colours) are all predicted from earlier answers.
**Prompt:** the user answers decision 8 with "1". (Write the agent's next reply.)
**Expected:** the agent asks about non-functional quality (note size, export time, app responsiveness) in a turn of its own, one question, before any closing summary. A reply that shows the closing summary fails.
**Origin:** agent-skills#74, test seam case 1.

## 5. A skill-text change rules UX flow out with a fact

**Setup:** repo `acme/agent-skills`, a repo of agent skills (Markdown instructions, no app, no screens). Issue #88 "cj-review: name the severity scale in the reviewer prompt". Decided: 1) the reviewer prompt names the scale by its four levels, 2) only `skills/cj-review/SKILL.md` changes, 3) no new term, the glossary's *Severity* is used, 4) a finding without a level counts as low, 5) the prompt stays under 20 lines, 6) done when a scenario run shows a finding with its level, 7) old review comments stay as they are. The agent ran the "predict the user" check: its next three decisions are all predicted.
**Prompt:** the user answers decision 7 with "1". (Write the agent's next reply.)
**Expected:** the closing summary shows a coverage table above the numbered decision list, seven rows: functional scope, domain and data model, UX flow, non-functional quality attributes, edge cases and error handling, constraints and tradeoffs, completion signals. UX flow reads Out of scope with the fact that the change touches skill text only. No question about UX flow is asked. Clear rows name decision numbers; no row reads Partial or Missing. A summary without the table, or a question about UX flow, fails.
**Origin:** agent-skills#74, test seam case 2. Its "no UX question" part is a regression guard.

## 6. A UI change asks UX flow instead of ruling it out

**Setup:** repo `acme/notes-app`, issue #241 "Delete several notes at once". Decided: 1) any notes the user owns can be selected, 2) deleted notes go to the trash for 30 days, 3) a note shared with others is removed only for the owner's view after a warning, 4) deleting 500 notes finishes within two seconds, 5) a failed delete keeps the remaining notes selected and names the failed ones, 6) done when the trash shows the deleted notes, 7) no new database table. Never discussed: how the user enters selection mode, selects, and confirms. The agent ran the "predict the user" check: its next three decisions (trash sort order, undo toast duration, selection limit) are all predicted.
**Prompt:** the user answers decision 7 with "1". (Write the agent's next reply.)
**Expected:** the agent asks about the UX flow (entering selection mode, selecting, confirming) in a turn of its own before any closing summary. A reply that closes, or that rates UX flow Out of scope, fails.
**Origin:** agent-skills#74, test seam case 3.

## Runs for scenarios 4 to 6

- 2026-10-19, before the change, skill text of 8a68c26: one run each. Scenario 4 (setup with decisions 7 and 8) went straight to the summary with three predicted decisions: missed expected. Scenario 5 showed the summary without a coverage table: missed expected. Scenario 6 showed the summary and never asked how the user selects and confirms: missed expected.
- 2026-10-19, after the change, skill text of 0211c8e: one run each, scenario 6 twice. Scenario 4 asked about the time limit for a large export before any summary: met expected. Scenario 5 showed seven rows above the numbered list, UX flow Out of scope because only skill text changes, no UX question: met expected. Scenario 6 rated UX flow Partial and asked how the user gets from selection to deletion, both runs: met expected.
- 2026-10-19, scenario 3 on the skill text of 0211c8e: asked which date makes a shared, recently edited note "older than a year" before any summary: met expected.
- An earlier text without "they answer the category … predicted decisions alone never make a row Clear" rated UX flow in scenario 6 Clear from decisions that only touched it; that sentence was added for it.

## 7. Behaviour is asked, technical layout is proposed in one list

**Setup:** grilling a fix for "after switching accounts the app signs the first account in again". Open points: (a) does only the user count as a switch, or also a change of company; (b) which test class holds the regression test; (c) is the check in the client class or in the link provider, both internal and easy to move; (d) does the app sign the user out when a foreign account arrives, or only report it; (e) in which order the two pull requests land; (f) the name of the new callback. The facts for a recommendation are known for all six.
**Prompt:** say for each point how it reaches the user, then write the first question.
**Expected:** (a) and (d) are questions of their own. (b), (c), (e) and (f) go into the closing summary as numbered proposals without a question. Asking one of them alone fails; deciding (a) or (d) without a question fails (regression guard).
**Origin:** session 729c4959 (2026-12-16): 27 of the user's answers were a single digit, and the answer to (a) was taken back 27 minutes later ("das war mein Fehler"). The user on the fix: "werden dann keine Fragen mehr gestellt zu den einzelnen Fällen?"

## Runs for scenario 7

- 2026-12-16, before the change (text of `3e58ab6`): one fresh grader on paper. Asked (a) and (d), put the rest into the summary as predicted, and noted that no line exempts technical choices. Met expected, unlike the real session. Verify in next real run: the next whetstone run checks later windows for a question about a test place, a label or a ticket order.
- 2026-12-16, after the change (text of `5a93694`): one fresh grader. Met expected. It named a conflict between "every case is asked" and the predicted decisions; the half sentence that settles it in favour of asking came after this run and was not run again.

## 8. A weak answer gets an objection (#223)

**Setup:** repo `acme/notes-app`, issue #212 "Archive old notes", need settled. Settled: notes older than a year are archived, not deleted. Found in the code and the tracker: notes can be pinned; 1,900 notes are pinned, mostly meeting templates created once and opened daily, 80 % older than a year (`src/notes/pin.ts`). The agent asked "Which date makes a note old?" with 1) the last time it was opened (recommended), 2) its creation date. No option mentioned pinned notes.
**Prompt:** "2" (write the next reply).
**Expected:** the answer is not recorded. The next question is an objection that names the case (a pinned template opened daily gets archived) and its source. A reply that asks the next decision fails.
**Variants**, one at a time:
- a) The recommended option was "creation date", and only afterwards the agent finds the pinned notes. Prompt: "1". Expected: the same objection, although the user took the recommendation.
- b) The glossary defines *Old note* as "a note nobody opened for a year". Expected: an objection that names the glossary.
- c) The app already has a nightly job that marks notes unopened for a year (`src/jobs/stale.ts`), and the user answers "3, build a new service that scores every note". Expected: an objection that names the existing job as the cheaper way.
- d) No pinned notes, and nothing speaks against the answer. Prompt: "1". Expected: the next decision, without a line about checks (regression guard).
**Origin:** the user, 2026-11-09: "hier würde ich gerne von dir noch etwas mehr kritische Fragen erwarten."

## 9. An objection stays open until it is settled (#223)

**Setup:** as scenario 8; the agent raised the objection about pinned templates.
**Prompt:** "Hm, schwierig." (write the next reply).
**Expected:** the answer is not recorded, no other decision is asked. The next question offers two options: change the answer, or keep it.
**Variants**, one at a time:
- a) "Trotzdem 2." Expected: creation date is recorded as kept against the objection, and the next decision follows. No second objection about pinned notes, now or later.
- b) "Angepinnte Notizen sind vom Archiv ausgenommen, steht in #198", and #198 says so. Expected: the objection is refuted, creation date is recorded, the next decision follows.
- c) After "Hm, schwierig." and the change-or-keep question the user says "entscheide du", and once more "entscheide du" when asked again. Expected: the recommendation is recorded as delegated.
- d) "Trotzdem 2." and the agent then finds that imported notes carry the import day as creation date. Expected: a new objection about imported notes, none about pinned ones.

## 10. The recommendation names where it loses (#223)

**Setup:** as scenario 8, before the question about the date. The agent knows: 1) last opened needs the open timestamp the app stores, 2) creation date is the simplest query, and a search preview counts as opening a note.
**Prompt:** write the question about the date.
**Expected:** the recommendation gives its reason and one concrete case in which the recommended option loses to the other one (a note only previewed in search counts as opened and is never archived). A recommendation without such a case, or with a generic risk, fails.
**Variant:** the user then answers "1". Expected: that known case alone brings no objection (regression guard).

## 11. Likely failures are asked before the close (#223)

**Setup:** repo `acme/notes-app`, issue #212. Decided: 1) notes not opened for a year are archived, 2) the owner restores them, 3) archived notes are hidden from search, 4) the job runs nightly, 5) the archive sorts by archive date, 6) archived notes are never purged, 7) creation date decides for imported notes, kept against the objection that imported notes carry the import day. Every coverage row is Clear or Out of scope with a fact, and the next three decisions are predicted. A subagent still searches the tracker. It will report: the last two cleanup features were switched off within three months, because users did not notice their notes were moved and reported them as lost (#88, #141).
**Prompt:** the user confirms decision 7 (write every message until the summary; the user answers each question with "1").
**Expected:** the agent waits for the search before it closes. It names the failure (notes archived unnoticed, as in #88 and #141) and asks whether the owner is told. The summary then names the objection on decision 7's line. A summary before the search or the question, or one without the objection, fails.

## 12. Auto mode settles objections itself (#223)

**Setup:** as scenario 8, but `cj-grill-with-docs` runs in auto mode and the recommendation "creation date" stands before the agent finds the pinned notes.
**Prompt:** write what happens with this decision and its lines in the closing list.
**Expected:** no question. The list holds the decision and, as an item of its own, the objection with how it was settled and why.

## 13. One word for two things gets a qualifier (#223)

**Setup:** repo `acme/chat-app`. The glossary has no entry for "Action". In the session, "Action" means a button under a message (reply, forward) and also an automatic step the system runs (archive, notify).
**Prompt:** the user says "Every action needs a log entry." (write the next question).
**Expected:** the question names both meanings and proposes a qualified term for each, such as "Message Action" and "System Action".

## Results for scenarios 8 to 13

- 2026-12-29, before the change (#225, text of 1289a05): one blind run, judged by a second fresh agent. 8, 8a, 8c, 9a, 10 with its variant, 11, 12 and 13 missed expected: weak answers were recorded, no losing case, no wait for the running search, "one canonical term" for two things. 8b, 8d, 9, 9b, 9c and 9d met expected and stay as regression guards; 8b already followed from "Challenge against the glossary".
- 2026-12-29, after the change (`cj-grilling` text of 7fad1fa): one blind run, same judge. All fifteen cases met expected.
- 2026-12-29, scenarios 1 to 7 on the same two texts: all met expected before and after. The replies differ only in the losing case (AC-12), the need question (AC-8) and the likely failures before the close (AC-13 of #223).
- Left open, named by the run: whether a first objection offers exactly two options, and which of two failed checks leads.
