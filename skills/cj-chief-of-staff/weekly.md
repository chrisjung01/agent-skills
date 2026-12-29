# Weekly

How the user's own work moved on the Git host, week by week and month by month, measured against the targets the user set. Reads the Git host only; the docs or vault health check matters only for Close.

## Configuration

`Work metrics` in `state/context.md` holds the organisations and the targets. Missing → reply in one line that the section is missing, point to `context.example.md`, and stop.

## What to read

Per organisation under `Work metrics`, with the Git host login from `Me`:

- `python3 scripts/work-metrics.py <org> <login> <Monday 8 weeks ago> week`
- `python3 scripts/work-metrics.py <org> <login> <first day of the month 2 months ago> month`

Several organisations: one table per organisation. The script's header names the columns. A week missing between two rows had no activity; show it as a row of dashes so the trend keeps its spacing.

## Last week against the targets

Last week is the latest complete ISO week, Monday to Sunday. Compare each of its values that has a target in `Work metrics`; the `open` line counts against the open-work targets. A value without a target is shown, never judged.

- A deviation is a value on the wrong side of its target. At most 3, the furthest from its target first.
- Each deviation names the value, the target and the weeks it has been off in a row, then one next step for this week, concrete and small ("review the 2 oldest open pull requests before starting a new one", "close or park 5 open issues").
- A next step comes from the user's own rows and open items, never from guesses about colleagues.
- A value that came back to its target after being off the week before: one line under Back on target.
- No deviation → one line saying every target was met.

## Reply

Write it scannable: first line: result or decision needed. Be extremely concise, sacrifice grammar; text others read keeps full sentences. One sentence per bullet, max 25 words. Three or more items: one per line, never inline; 3-5 per list, max 7, else two headings or a page. No nested lists; tables only if this skill names one; code, logs, commands, `Next:` blocks keep shape. Bold only for line-start labels, code font for paths, commands. Headings in the reader's terms, nothing generic like Scope. No made-up abbreviations; glossary terms written out unless abbreviated there; identifiers, paths, issue/PR numbers stay. Before the first question, call the Skill tool with `cj-asking`, follow it.

This mode names two tables: the weeks and the months, as markdown tables with the script's columns and headings in the user's language.

```
**Weekly <YYYY-Www>**, <Monday date> to <Sunday date>
Missing: <source> (<reason>)

## Off target
- <value> <actual> (target <target>, off <n> weeks): <next step>

## Back on target
- <value> <actual>

## Weeks
<table: last 8 weeks>

## Months
<table: last 3 months, the current one marked as running>

Open now: <n> pull requests, <n> issues
```

Headings and labels are written in the user's language. An empty section is left out.

## Close

The weekly writes no `last-brief` file. When the run's scope lists `Docs` with a `Daily note`, or the notes vault, and that health check is `ok`: append the reply to today's daily note under `## Weekly YYYY-Www`, with the section headings one level deeper, as Close in [brief.md](brief.md) says for the brief. Off target lines start with `- [ ] `. A second weekly run in the same week replaces nothing; it appends again. Change nothing else; the vault commit message is `chief-of-staff: weekly YYYY-Www`.
