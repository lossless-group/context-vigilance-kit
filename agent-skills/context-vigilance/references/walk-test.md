# The walk test

Can someone with no memory of this work pick it up from the files alone? The walk test finds out by having them try.

You just did the work, so you can't judge this by rereading. You fill every gap from memory without noticing. Send a reader who has none.

## When to run it

- **Closing out** a cycle, after the handoff is written and before the commit (`reflect` does this).
- **Handing work** to another person, team, or agent.
- **After moving things around** in `context-v/`: folders renamed, docs split or merged.

Skip it for a typo, a one-doc change, or a session that left nothing half-done.

## How to run it

**With subagents:** start one fresh. Give it the path and the questions below, nothing else. No summary, no hints about where to look: a hint hides the gap you're looking for. Don't use a fork that carries this conversation. Some tools pass a subagent part of the session anyway, which is why the prompt asks it to say so.

**Without subagents:** open a new session and paste the same thing. If you can't do that either, walk it yourself, answer only with text you can point to, and say in your report that it wasn't a cold read.

Paste this, with the path filled in:

> Start at `<repo path>`. Read only files in this repo, and change nothing. If you were given any other context, say what it was and don't use it. Open the files you need, up to about ten; whatever is still unanswered then is "not found". Answer each question with the file and line that told you. If the files don't say, answer "not found". Don't guess, and don't fill in from the code what the docs should have told you; say that's where you got it.
>
> 1. **Where am I?** What is this project, and what is `context-v/` for?
> 2. **What's going on?** What landed last, and what is half-done?
> 3. **What do I do next?** Name the first step, and the docs to read before taking it.
> 4. **How will I know it worked?** What check says that step is done, and who or what runs it?
> 5. **What would trip me up?** Decisions already made, dead ends, things not to touch.
> 6. **What did I have to open?** List every file, in order. Mark any that were a wrong turn, any link that didn't resolve, and any two files that disagreed.

## Reading the result

You know the right answers, so compare.

| What came back | What to fix |
|---|---|
| "Not found" | Write it down, in the doc where they looked first |
| A confident wrong answer | The worst result. Find the stale line that misled them and correct it |
| Right, but only from the code or `git log` | Put it in the handoff, or link to it |
| Right, after wrong turns | An `index.md` line or a *Load first* link is missing or vague |
| Two files disagree | Keep the fact in one, link to it from the other |
| Several "next steps", none ranked first | Pick one with the user and name it in the handoff |
| No check for the next step | Add one to the plan: a command to run, or a named person who looks |

**Aim:** questions 1 to 3 answered within about five files. That's a guide, not a limit.

**Fix the files, not the reader.** Don't answer its questions in chat and call it a pass. Change the doc, then ask a *new* reader only the questions that failed. One retry is usually enough. If it still fails, tell the user what's unclear, and write it in the handoff as an open question.

Fix only docs from this cycle. If the walk turns up older problems, list them for the user (the drift policy).

## What it doesn't tell you

It shows whether the docs can be followed. It doesn't show that the plan is good or the code works.

---

*Adapted from the walk test in [ICM Architect](https://github.com/RinDig/icm-architect) (MIT), the agent skill for the Interpretable Context Methodology by Van Clief and McDermott.*
