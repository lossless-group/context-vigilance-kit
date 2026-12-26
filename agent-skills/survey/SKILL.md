---
name: survey
description: Shows the state of every context-v/ folder in scope (one repo, a tree of repos, or a chosen few) as a board, a ledger, and a map, then names the few things that most need attention. Use when the user asks what's open, in flight, stuck, stale, or finished but never closed, asks "what should I work on", wants a dashboard or overview of their context-v docs, feels they've piled up too much, or says "survey". Reads only; it never edits a doc.
argument-hint: "[path or repo names]"
---

# survey: see what's in flight, stuck, or done

Scans `context-v/` folders and turns them into three linked web pages for the user and one report for you. The scripts count. You judge.

## Checklist

Copy this into your reply and tick as you go:

- [ ] **Scope picked.** Use what the user said. Otherwise run it where you are: a repo with child repos surveys the whole tree, and any other repo surveys itself
- [ ] **Ran it** (`<this skill's folder>` is where this `SKILL.md` lives):

      python3 <this skill's folder>/scripts/survey.py [PATH]

- [ ] **Read `SURVEY.md`**, at the path it printed. Don't read the HTML or `survey.json`: they're large
- [ ] **Checked before calling anything finished, stale, or dead.** Open the doc and look for evidence: its changelog entry, the code, recent commits. Often the work shipped and only the status is behind
- [ ] **Replied** with the path to `survey-board.html`, then the three to five things that most need attention, one line each: what it is, why it stands out, and what you'd do (close, finish, decide, or drop)
- [ ] **Asked before changing any doc.** If the user picks some to close, change only those, by hand

## Scopes

| The user wants | Add |
|---|---|
| Just this repo | `--scope repo` |
| This repo and every repo under it | `--scope tree` |
| This repo and the parents above it | `--scope lineage` |
| A few named repos | `--repos path/a,path/b` |

Other flags: `--stale-days N` (default 90), `--no-git` (faster, but no activity), `--include-studies`, `--out DIR`. Folders listed in a `.surveyignore` at the root are skipped.

## The three pages

- **Board:** cards by status. *What should I work on?* Start here.
- **Ledger:** every repo against every status. *Where is it piling up?*
- **Map:** the tree of repos. *Where does the thinking live?*

They link to each other, work offline, and have light, dark, and vibrant modes. **Copy path** on a doc gives you something to paste to an agent.

## Notes

- **exact:** counts, dates, and which status goes in which column. Take them from the report; don't recount.
- **open:** what matters most. Rank by what the user is working on, not by the biggest number.
- **It's only as true as the statuses.** A plan nobody marked `Shipped` shows as unfinished. Say so when you see it; that's often the most useful finding.
- **It covers the repos on this machine.** Child repos that aren't checked out don't appear.
- **Results are private.** They land in `context-v/extra/survey/`, which git ignores, and hold titles and paths from every repo in scope. For a page to publish, run it with `--public --out DIR`, and look through it before it goes anywhere.
- Needs Python 3 and nothing else.
