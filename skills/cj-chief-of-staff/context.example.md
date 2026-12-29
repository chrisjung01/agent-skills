# Chief of staff context

Copy to `state/context.md` and fill in. `state/` is gitignored; this file is the only one committed.

## Scopes

- <name> (default): <sections read in this scope, e.g. Goals, Chat, Git host, PR radar, External tracker, Error tracker, Docs>
- <name>: <sections, e.g. Notes vault, Side projects>

## Day plan

Time per day for plannable work, without meetings and breaks; a duration in the call overrides it for one run.

- <scope>: <e.g. 6h>
- <scope>: <e.g. 2h>

## Learning

Open list: <path to the Markdown file of open learning recommendations, one per line: `- [ ] YYYY-MM-DD · /cj-teach <call> · <reason>`>

## Goals

Goals checked: <YYYY-MM-DD>
Goals page: <link to the page that holds the current goals>

- <short name>: <goal this period, one or two sentences>
- <short name>: <goal>

## People

- Drivers (always on top): <name>, <name>
- Team: <name>, <name>
- Me: chat user id <id>, Git host login <login>, docs user id <id>

## Chat

Tool: <e.g. Slack>
Chat channels: <#channel>, <#channel>

## Git host

Source of truth for work items: <e.g. GitHub>
Organisations: <org>
Board: <project board link or number>
PR radar: <owner/repo>, <owner/repo>
Stale after: <2> days

## Work metrics

Read by `weekly`. Organisations: <org>, <org>
Targets for one week; leave a line out to show its value without judging it:

- Median changed lines per pull request: <= <200>
- Median hours to merge: <= <24>
- Merged within 24 h: >= <50> %
- Stacked pull requests: <= <30> %
- Issues closed: >= issues opened
- Own open pull requests now: <= <2>
- Own open issues now: <= <40>

## External tracker

Tool and site: <e.g. Jira at example.atlassian.net>
Meaning: <what the user waits for there, e.g. requests to the parent company>

## Error tracker

Organisation: <org>
Projects: <project>

## Docs

- Personal to-dos: <database id>; statuses <in progress, planned this week>; skip <someday, done, archive>
- Team tasks: <database id>; assignee field <name>; due field <name>
- Project papers: <database id>; team filter <value>; statuses <draft, in progress, ...>
- Decision log: <database id>; open statuses <open, in clarification>
- Projects (optional): <database id>; fields: status <field> (active value <value>), next step <field>, repo <field>
- Inbox (optional): <page link>; its child pages are the inbox notes
- Daily note (optional): <database id>; one entry per day, title YYYY-MM-DD, date field <name>

## Notes vault

Path: <absolute path to the Markdown vault>
Projects: <folder with one folder per project, e.g. 01 Projects>
Overview note: <per project, e.g. <project>/<project>.md>; fields: status <field> (active value <value>), next step <field>, repo <field>
Daily note: <folder and file name, e.g. Journal/YYYY-MM-DD.md>
Inbox: <folder>
Tasks: <open task format, e.g. `- [ ] <task> 📅 YYYY-MM-DD`>; skip <folders, e.g. archive>
Git: <yes or no: commit after writing; never push>

## Side projects

- <owner/repo>
