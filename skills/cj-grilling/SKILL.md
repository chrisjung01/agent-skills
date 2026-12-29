---
name: cj-grilling
description: Use when a plan, decision, design or picked candidate has open questions that need the user's decisions before anyone builds, when the project's domain terms are fuzzy, questioned or used inconsistently, when a glossary or an ADR is written, or when the user says "grill me", "stress-test this", "frag mich aus" or "lass uns das durchdenken".
user-invocable: false
---

# Grilling

Interview the user until every decision the plan hangs on is made. Each decision opens the ones that depend on it. Be very critical; name a source or a concrete case every time, never a generic risk.

## Is it needed?

The first question asks whether the change is needed: who has the problem, what doing nothing costs, and the smallest alternative (something that exists, or a smaller change) or, when there is none, where you looked. A smaller change the user picks becomes the plan; picking what exists means "not needed". Skip the question when a challenge verdict or an earlier answer settled it, or when the call covers less than a plan: one decision, a force, a term, the formats.

"Not needed" ends the grilling and the calling skill at once, without a spec. An issue exists: draft a comment with the reason, in words a reader without technical knowledge understands, no code names, no technical terms. Call the Skill tool with "cj-posting"; one question, not one per action, covers posting it and closing the issue; neither happens before the yes. No issue: post nothing.

## One question at a time

The **frontier** is every open decision that gets a question of its own ("Facts are your job" below) and whose prerequisites are settled. Ask the one that unblocks the most others, exactly one per turn, in the shape `cj-asking` gives: the decision and why now, the facts it rests on with their sources (a PR, issue or doc as its full URL with one line on what it did), a list the question refers to in full above it, then numbered options for real alternatives or yes/no for a confirm. With real alternatives, the recommendation also names one concrete case in which that option loses to another. Write it scannable: first line: result or decision needed. Be extremely concise, sacrifice grammar; text others read keeps full sentences. One sentence per bullet, max 25 words. Three or more items: one per line, never inline; 3-5 per list, max 7, else two headings or a page. No nested lists; tables only if this skill names one; code, logs, commands, `Next:` blocks keep shape. Bold only for line-start labels, code font for paths, commands. Headings in the reader's terms, nothing generic like Scope. No made-up abbreviations; glossary terms written out unless abbreviated there; identifiers, paths, issue/PR numbers stay. Before the first question, call the Skill tool with `cj-asking`, follow it.

Then wait. Pick the next question from the updated frontier. Never put a second question in the same turn.

An answer that hands the decision back ("you decide") settles nothing: ask the same decision again with two concrete options, the recommended one first, each with its consequence. Handed back a second time: record your recommendation as delegated, with its reason, and mark it so in the summary.

## Test every answer

Before recording an answer, also one that takes your recommendation, check it yourself:

- **Source:** code, glossary, ADR, agreement, doc or a number contradicts it.
- **Case:** a concrete input, state or user breaks it.
- **Cheaper way:** something smaller reaches the same result.

All pass: record it without comment. One fails: record nothing; the next question is an **objection** naming that source, case or way. The case in which a recommendation merely loses, named in its question, is a known cost, not an objection.

An objection is settled when the user refutes it, changes the answer (test the new one too) or keeps it ("trotzdem"). After any other reply the next question offers two options, change or keep; handed back twice, it counts as delegated. A settled objection never returns; a different weakness brings a new one.

## Facts are your job, decisions are the user's

- **A question of its own:** it changes what a person using the product sees or can do, data, money, security, the scope, or who does what by hand, or it is hard to reverse. Ask every single case, also when an earlier answer seems to predict it.
- **A numbered proposal in the closing summary:** everything else, such as where a test sits, which class holds a check, names, labels, the order of tickets. Decide it yourself, mark it `proposed`, also when it could be predicted, and ask no question; the user's confirmation covers it.

Look up yourself whatever the code, the docs or a tool can answer; for a longer search dispatch a subagent with a fresh context window, never a fork of this conversation, and keep asking what does not depend on it.

## Done when

The frontier is empty and the user confirms the shared understanding. Before calling it empty:

1. Finish every lookup, subagents included.
2. Work out the next three decisions the plan hangs on and whether earlier answers predict each one. Ask each one you cannot predict; the predictable ones go into the summary, marked as predicted. A third round that still finds one: ask whether a premise of the plan is missing.
3. Picture the plan six months on, failed. Name the likeliest reasons, each tied to something found in this session. Ask about each one that no decision answers; the others stand in the summary with the number of the decision that answers them.

Then rate the **coverage table**, one row per category in this order: functional scope; domain and data model; UX flow; non-functional quality attributes; edge cases and error handling; constraints and tradeoffs; completion signals. Terminology has no row. Each row reads Clear, Partial, Missing or Out of scope. Clear names the numbers of the user's decisions that answer the category for this change, not only touch it (UX flow: how the user gets through each step on screen); predicted decisions alone never make a row Clear. Out of scope names a looked-up fact that the change cannot touch the category (a change to skill text only has no UX flow), or the user's reason; without one, ask. Ask every Partial or Missing row, one question per turn; decisions it opens join the frontier, and the table is rated again once the frontier is empty.

Give a numbered summary of the decisions before anything acts on them as scannable reply text. An answer kept against an objection names that objection on its line. The coverage table stands above the list and nowhere else, one line per row, category names and ratings in the user's language; no row reads Partial or Missing there.

## Auto mode

When the calling skill runs in auto mode, this skill asks the user nothing:

- Every question it would ask (need, frontier decisions, objections, failure reasons, coverage rows, terms, a missing premise, a glossary context) is settled with the recommended option and recorded as auto-decided; all steps above still run. Exception: you recommend "not needed". Then auto mode ends and you ask that question.
- A settled term goes into the glossary right away; an ADR the rules below would offer is written without the yes. The summary lists both.
- Every subagent gets the session's model and effort when the system or harness context states them; pass whichever the harness takes.
- The summary lists every auto-decided item, numbered, one line each: `<question> → <decision>: <reason>`; an objection is an item of its own. A marker (predicted, or one the calling skill names) follows the decision in parentheses, in the reply's language.
- The user's confirmation is the one the calling skill names.

## Domain language

Call the Skill tool with "cj-project-context" for: glossary.

### Where things live

- An existing glossary wins, whatever its name (`GLOSSARY.md`, `CONTEXT.md`, a section in the domain docs). No glossary: create `GLOSSARY.md` at the repo root when the first term is resolved. Point the project's agent docs at it: replace a dead glossary pointer, else add one line to their sources.
- A `GLOSSARY-MAP.md` means several contexts; pick the one the topic belongs to, ask when unclear.
- Existing ADRs set the folder, numbering and format. None yet: `docs/adr/` with its index, as [ADR-FORMAT.md](ADR-FORMAT.md) says.
- A term the session relies on that the project's authoritative spec defines is resolved: it goes into the glossary before the first question.

### During the session

- **Challenge against the glossary.** The user's or the issue's wording conflicts with the glossary, spec or an ADR: say so with the source. "The glossary defines *Order* as what the customer submits. Do you mean the *Shipment*?"
- **Sharpen fuzzy words.** Two words for one thing: propose one canonical term, the others go under *Avoid*. One word for two things: each meaning gets a qualifier ("Message Action").
- **Probe with scenarios.** Ask a concrete edge case that forces the boundary between two concepts.
- **Cross-check the code.** The user states a rule the code does not follow: name `file:line`. Code identifiers that differ from the term are recorded on the term (`_Code_:`), not renamed. Code that seems to mix two terms goes under *Open* with `file:line`.
- **Write inline.** A term is resolved when the user confirms it or an authoritative document defines it. Add it to the glossary right then, in [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md); never collect them for later. Definitions only: no implementation notes, no plans.
- **ADRs sparingly.** Offer one only when the decision is hard to reverse, surprising without context, and the result of a real trade-off. Show the text; write it after a yes.

Term questions are ordinary questions: one at a time, the recommended term first.

### Done when

Every term the session's decisions rely on is in the glossary or listed as open, and no synonym is left unflagged.
