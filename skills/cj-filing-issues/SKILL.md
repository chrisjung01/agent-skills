---
name: cj-filing-issues
description: Use when a GitHub issue is about to be created or a report needs its duplicates, related issues and dependencies found first, whether a bug, a follow-up, a flaky test, a task or an epic with sub-issues, from any skill or a direct request ("mach ein Issue", "leg ein Ticket an", "gibt es dazu schon ein Issue?").
---

# Filing issues

Two entry points. **Find** answers "is this already tracked, and what does it touch?" before anyone decides. **File** creates issues and wires their relations so the tracker shows the real dependency graph. The calling skill passes its **presets** (kind, title convention, template, body shape, labels, parent, parent body untouched, blockers, project fields); everything it leaves open comes from the repo.

Call the Skill tool with "cj-project-context" for: repos, conventions, issue-tracker, releases, glossary.

Commands for both entry points: [COMMANDS.md](COMMANDS.md).

## Find

Input: what the issue is about (screen or module, symptom or goal, in glossary terms), and code paths when known.

1. Search issues in every repo from `repos`, all states, with at least two keyword sets: one in the issue language, one in English. Search by module and file name too.
2. Search open PRs that touch the same files or module.
3. Class every match:

| Class | Meaning |
|---|---|
| duplicate | open, same trigger or same goal |
| fixed | closed, same trigger. Compare the fix's first release tag with the reporter's or affected version (unknown: ask). Released: a new occurrence is a regression, linked to it. Not released: duplicate, "fixed in <version>, pending release". No release tags in the repo: related, and say the release state is unknown |
| blocked by | open work that changes the same code or behaviour and should land first; the new issue builds on it or its fix would be overwritten by it |
| blocks | open work that needs this one first |
| parent | an open epic whose scope contains this one |
| related | same area, different trigger; linked in the body only |

Direction rule: the issue that needs the other's change is blocked by it. When unsure which lands first, class it related and say why.

Matches that fit no class stay out of the table; say how many were dropped. Done when every kept match has a class with a one-line reason, and the caller has the table.

## File

Input from the caller: one or more drafts (kind, title, body sections) and its presets.

1. **Body.** A request that cites a source ("as the spec says") gets the source checked first; a mismatch goes to the user before drafting. Draft each issue by its kind and the writing rules in [BODY.md](BODY.md); every check at its end passes before step 6.
2. **Template.** The matching file in `.github/ISSUE_TEMPLATE/` for the kind. `gh` cannot fill YAML forms: use the form's sections as headings in a Markdown body. Language from `conventions`.
3. **Labels.** Only labels that exist (`gh label list`), as the presets and `issue-tracker` say. A needed label that does not exist: ask; labels are never created silently. A label that is a judgement call (who implements it, a priority) is proposed with its reason in the question.
4. **Relations.** From Find, or the caller's plan for a batch: parent, blocked by, blocks; related goes into the body as a list of links. Several issues with edges between them: show the graph (Mermaid in chat; a page through `cj-html-report` when the caller asks for one).
5. **Target repo.** Before the first create of a run, check each target: `gh repo view <owner/repo> --json nameWithOwner,isFork,parent,viewerPermission`. `gh` without `--repo` can resolve a fork to its parent, and agents in a clone of someone else's repo have filed their tickets there. The target is the parent of the checkout's fork, or `viewerPermission` is `READ` or `NONE`: name it as not the user's repo in the step-6 question, also when the caller carries the yes, and create nothing there without that yes.
6. **Show and ask.** Call the Skill tool with "cj-posting": per issue its title, repo, labels, relations and body. A caller that states it carries the yes for this batch skips the question.
7. **Create** in dependency order (blockers and parents first, so edges can name real numbers), then **link** (sub-issues, blocked-by), edit a parent's body to link its children once they exist (unless the presets keep the parent body untouched), and set the **issue type** and **project fields** (`issue-tracker`; the scripts in `scripts/` for a batch). No board configured: skip it and say so. A field `gh` cannot set: one-line instruction for the user.
8. **Read back** every parent and blocked-by edge from GitHub and compare it with the plan. A wrong direction blocks the team: fix it before reporting.

Done when every issue exists with its labels, every edge reads back as planned, and the report lists each issue with its link and relations. Write it scannable: first line: result or decision needed. Be extremely concise, sacrifice grammar; text others read keeps full sentences. One sentence per bullet, max 25 words. Three or more items: one per line, never inline; 3-5 per list, max 7, else two headings or a page. No nested lists; tables only if this skill names one; code, logs, commands, `Next:` blocks keep shape. Bold only for line-start labels, code font for paths, commands. Headings in the reader's terms, nothing generic like Scope. No made-up abbreviations; glossary terms written out unless abbreviated there; identifiers, paths, issue/PR numbers stay. Before the first question, call the Skill tool with `cj-asking`, follow it.
