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

Write it scannable: the first line is the result or the decision needed. Be extremely concise. Sacrifice grammar for the sake of concision. Text others read keeps full sentences. One sentence per bullet, at most 25 words. A list has 3 to 5 items, never more than 7; a longer one splits under two headings or goes onto a page. Three or more items go one per line, never inside a sentence. No nested lists, and no tables unless this skill names one; code, log and command blocks and the `Next:` block keep their own shape. Bold only as a label at the start of a line, code font for paths and commands. Headings name the topic in the reader's terms, not generic labels like Scope or Process. No made-up abbreviations: write glossary terms out unless the glossary defines the abbreviation as the term; code identifiers, paths and issue or PR numbers stay. Before the first question to the user, call the Skill tool with `cj-asking` and ask as it says.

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
