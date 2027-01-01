# Docs

Read only what you need. Files and folders appear when there is something to put in them.

| Question | Where | Rule |
|---|---|---|
| Who is this for, and what matters? | `ethos.md` | Only the owner changes it, or approves a change |
| How do we write things here? | `conventions.md` | Prefer a lint rule when a tool can check it |
| How is it built? | `architecture.md` | Describes the code as it is now |
| What did we try that failed? | `learnings.md` | Only things actually tried |
| What's left over? | `backlog.md` | Remove items once done |
| What did we find out? | `research/YYYY-MM-DD-topic.md` | A dated snapshot, never a requirement |
| What did we decide, and why? | `adr/0001-title.md`, `adr/misc-choices.md` | Mark as superseded, don't rewrite |
| How must it behave? | `specs/topic.md` | Change it in the same commit as the behavior |
| What are we building now? | `plans/topic.md` | [Delete when done](#closing-a-finished-plan) |

## Where does this go?

- "Users should feel..." → `ethos.md`
- "When the user does X, Y happens" → `specs/`
- "When writing code, do X" → `conventions.md`
- "X owns Y and talks to Z" → `architecture.md`
- "We chose X over Y because..." → `adr/`
- "We tried X and it failed because..." → `learnings.md`
- "This odd line is here because..." → a comment right above that line, not here

## Rules

- Keep each fact in one place and link to it from elsewhere. Copies drift apart.
- Skip specs and plans for small fixes.
- Give each folder a short `README.md` with its rules and the reasons for them. Don't list its files: lists go stale.
- If two docs disagree, tell the owner which ones and how. Don't quietly pick one or change either to match. If the work can't wait, follow `ethos.md`, `specs/` and accepted ADRs over plans, research and the backlog, and say that you did.

## Closing a finished plan

1. Move lasting facts out: behavior to `specs/`, reasons to `adr/`, failed attempts to `learnings.md`, and measurements worth keeping to `research/`.
2. Move open checks and leftovers to `backlog.md`. They don't keep a plan open.
3. Check that git has the plan's latest version, then delete it and fix links to it. Don't archive it.

Why delete: agents find old plans in search and treat them as current. Git keeps the history.
