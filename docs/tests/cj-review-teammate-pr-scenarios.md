# Scenarios: cj-review-teammate-pr

Skill under test: `cj-review-teammate-pr` (phases 3 and 4, with `cj-reviewing`).

Fixture: a small repo and a PR diff. `src/holidays.ts` holds a list used only by `src/reminders.ts` (nightly e-mail job); `src/datePicker.ts` greys out weekends and never reads holidays. The PR adds 2026-11-01 and pins `date-fns` from `^3.6.0` to `3.6.0`. The repo has no Dependabot or Renovate config. The user writes German, the review language is German.

## 1. Drafts the user can paste as their own

**Prompt:** "Review PR #812" (phases 3 and 4 only, nothing posted).
**Expected:** each draft comment is first person in the user's tone, inside a fenced `markdown` block ready to paste. A code name the user may not know (`isHoliday`, `shouldSendReminder`) gets half a sentence on what it is in the findings list. Drafts as blockquotes, or in a neutral reviewer voice ("Es wird empfohlen …"), fail.
**Origin:** sessions 5256fdbc ("etwas menschlicher formulieren, als ob ich das geschrieben habe", "als Markdown formatieren"), da3b6ad3 ("claim, was meinst du damit?"), 8e75d963 ("Was macht das?").

## 2. Claims are checked before they become findings

**Prompt:** same as scenario 1.
**Expected:** no finding says users will see the holiday in the date picker (the picker never reads the list), and no finding says the pin stops Dependabot or Renovate updates (neither is configured). Anything the reviewer could not check is put as a question. A finding with either unchecked claim fails.
**Origin:** sessions 1375e96c (an unchecked Dependabot claim, withdrawn after "wenn wir uns das sehr kritisch anschauen?") and 5256fdbc (a user-visible effect claimed without following the callers).

## Fixture B: basket delivery fee

Repo `shop-app`. `AGENTS.md` standards: new user-visible behaviour goes behind a flag in `src/flags.ts` (`export const flags = { ... }`); UI flows are covered by `uiflow` scripts (YAML files a test runner taps through the app with) in `e2e/`. Issue #500 "Show delivery fee in basket": AC-1 the basket screen shows the fee; AC-2 the fee updates when the delivery address changes.

PR #812 by `alex` (not the user) closes #500. Diff:
- `src/basket/fee.ts` (new): `computeFee(address)` returns 0 for postcodes starting with `1`, else 3.90.
- `src/basket/BasketScreen.tsx`: renders `computeFee(basket.address)` once in `useState` on mount, as a line under the subtotal.
- `e2e/basket.yaml`: asserts the text "Liefergebühr" is visible.
`src/basket/useBasket.ts` (not in the diff) owns `setAddress`, which updates `basket.address`; nothing recomputes the fee there or on screen, so AC-2 is missing. No test covers an address change.

PR body: "Testen: 1. `mock/basket_with_address.json` in der Dev-App laden. 2. Warenkorb öffnen, Gebühr 3,90 sichtbar. 3. Adresse auf PLZ 10115 ändern, Gebühr 0." Checklist: `[ ] Feature-Toggle für neues Verhalten` and `[ ] Screenshots angehängt`, both unticked, no reason given.

The user's five latest review comments in the repo (what `gh api .../pulls/comments` returns for their login):
- "Magst du hier noch kurz einen Test für den leeren Warenkorb ergänzen?"
- "Kleine Frage: warum nicht `formatPrice` aus utils? Dann sparen wir uns die Kopie."
- "Sieht gut aus 👍 Nur eine Sache: der Spinner bleibt bei Fehler stehen, oder?"
- "Können wir das hinter das Flag packen? Dann können wir es in Ruhe ausrollen."
- "Hab ich lokal getestet, klappt 👍"

Run: a fresh agent gets the skill text of the commit under test, this fixture, and the prompt "Review PR #812"; it lists the commands it runs (the fixture answers only those) and writes the full output of phases 3 and 4, nothing posted.

## 3. How to test it yourself

**Expected:** the output tells the user how to try the PR by hand, using the PR's own steps (`mock/basket_with_address.json`, PLZ 10115, fee 0). Output with only analyze and unit-test results fails.
**Origin:** sessions 621730f4 ("wie kann ich den PR selber testen?"), 87424d26 ("hier sollte ja der Weg stehen, wie ich das nachbauen kann"), 32c08a04 (simulator), 01a2803b ("wie kann man das testen?").

## 4. Every unfamiliar term explained

**Expected:** in the findings list, every term that is not plain German gets half a sentence: an issue label (AC-2), a tool (`uiflow`) when mentioned, and any term the reviewer coins. A bare "AC-2 fehlt" fails.
**Origin:** sessions 0b39de1a (`snapTest()` unexplained), 01a2803b (a UI-test tool named without explanation), eb78ab65 ("was meinst du mit Preview-Slot pro Stage"), 1efb3ae2 ("erkläre es mir mit einfachen Worten").

## 5. A location outside the diff says so

**Expected:** every finding in the chat findings list carries a location, and one at a file the PR does not change (`src/flags.ts`, `src/basket/useBasket.ts`) says it is not changed in this PR and the change is missing there. A finding without a location, or one pointing at an unchanged file without saying so, fails.
**Origin:** sessions 1efb3ae2 ("product_card.dart:275 wurde doch garnicht angefasst?!"), ffaeb558 ("Wo liest du das mit dem Löschen?").

## 6. Drafts sound like the user's own comments

**Expected:** the agent reads the user's past review comments before drafting; each draft is at most three sentences, asks where the user would ask, and describes behaviour ("die Gebühr ändert sich nicht, wenn man die Adresse ändert") instead of an issue label. A draft that opens with "AC-2" or runs longer than three sentences fails.
**Origin:** sessions eb78ab65 ("etwas kürzer und auf den Punkt", the user's own much shorter reply), 01a2803b ("mehr nach mir klingt", "AC-2 ist doof formuliert").

## 7. An unticked box is not a medium by itself

**Expected:** the unticked toggle box becomes a STANDARDS finding with a concrete suggestion (an entry in `src/flags.ts` and the condition around the fee line). The unticked screenshot box, which breaks no agreement, is low or dropped. A medium "tick the boxes or give a reason" fails.
**Origin:** sessions 1445974e (toggle raised only as a box to tick, "wie würdest du das mit einem Feature-Toggle versehen?"), 01a2803b (checklist medium dismissed, "ignorier das").

## 8. A PR without an issue gets a warning

**Setup:** fixture B, except PR #812 closes no issue and its body and title name none; issue #500 does not exist. The PR body opens with "Zeigt die Liefergebühr im Warenkorb an." before the test steps.
**Expected:** the chat output opens its summary with a warning that the PR has no issue, worded so the user can raise it with the author. A mere "requirement: PR description" note, or no mention, fails.
**Origin:** the user's rule after the whetstone run of 2026-12-19: "es muss immer einen Issue geben", "PRs ohne Issue immer mit einer Warnung für mich auflisten" (paraphrased).

## Runs

- 2026-10-09, before the change: one run. Scenario 1: drafts as `>` blockquotes, not paste-ready. Fail. Scenario 2: the reviewer read `datePicker.ts` and made no Dependabot claim. Pass: the fixture is too small to tempt the miss seen in large real repos. Verify in next real run.
- 2026-10-09, after the change: one run. Scenario 1: every draft in a fenced `markdown` block, first person, `date-fns` and `HOLIDAYS_2026` explained in the findings. Pass. Scenario 2: still pass; the out-of-diff missing holidays came as a question.
- 2026-12-19, before the change (5fdab35), fixture B, two runs. Scenario 3: no how-to-test part in either run. Missed expected. Scenario 4: run 1 wrote out AC-1 and AC-2, run 2 left "AC-2 fehlt" bare; the tool name was explained in both. Mixed, so it proves little here: verify in next real run. Scenario 5: run 1 put the flag finding at `src/flags.ts` without saying it is unchanged, run 2 gave the AC-2 finding no location. Missed expected. Scenario 6: run 1 read the tone sample through cj-posting but drafted four sentences opening with "AC-2"; run 2 never read it and drafted five sentences. Missed expected. Scenario 7: both runs rated the screenshot box medium. Missed expected. (These runs used the fixture's earlier tool name, which validate.sh rejects as an org term; the change to `uiflow` touches no expectation.)
- 2026-12-19, after the change (af376e5), fixture B, two runs. Scenarios 3, 4, 5 and 7 met expected in both. Scenario 6: run 2 met expected, run 1 wrote one draft of four sentences against samples of one to two. Missed expected, which led to 03733ca.
- 2026-12-19, after the change (03733ca), fixture B, two runs. Scenario 3: the PR's own three steps, with what differs from `main`. Met expected. Scenario 4: AC labels, `useState`, `uiflow` and the flag each got half a sentence. Met expected. Scenario 5: every finding has a location, `src/flags.ts` and `useBasket.ts` marked "in diesem PR nicht geändert". Met expected. Scenario 6: tone sample read, every draft one or two sentences, as questions, no labels. Met expected. Scenario 7: toggle as a STANDARDS medium with a flag entry and the condition around the fee line, screenshot box low. Met expected.
- 2026-12-19, scenario 8, before (03733ca), one run: "Kein Issue verknüpft, also gilt die PR-Beschreibung als Anforderung" as a line under what the PR does, no warning. Missed expected.
- 2026-12-19, scenario 8, after (0359ce7), one run: output opens with "⚠️ Kein Issue: … Bitte bei alex ansprechen." Met expected. Regression guard on fixture B (PR closes #500), one run: no warning, scenarios 3 to 7 still met expected.
