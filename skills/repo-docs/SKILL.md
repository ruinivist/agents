---
name: repo-docs
description: Use ONLY when the user explicitly invokes /repo-docs or $repo-docs, or asks for the repo-docs skill by name. Sets up or tidies a repo's docs/ folder and AGENTS.md in one standard layout, so the user and coding agents can find decisions, specs, plans and intent.
argument-hint: "[part to focus on]"
disable-model-invocation: true
---

# Repo docs

Give the repo one predictable docs layout and an `AGENTS.md` that points into it. If the user names a part, such as "plans", do only that part.

The rules have to work when this skill is not running, so they are written into the repo: `AGENTS.md` points to `docs/README.md`, which holds the shared rules, and each folder's `README.md` holds that folder's rules and the reasons for them.

## Layout

```text
AGENTS.md                  # commands, boundaries, pointers into docs/
docs/
├── README.md              # which folder answers which question
├── ethos.md               # who is this for, and what matters?
├── conventions.md         # how do we write things here?
├── architecture.md        # how is it built?
├── learnings.md           # what did we try that failed?
├── backlog.md             # what's left over?
├── research/              # what did we find out?       YYYY-MM-DD-topic.md
├── adr/                   # what did we decide, why?    0001-title.md
│   └── misc-choices.md    # small choices, 1-2 lines each
├── specs/                 # how must it behave?         topic.md
└── plans/                 # what are we building now?   topic.md
```

- This is the default, not a strict schema. If the repo has a good reason to differ, or the user prefers another name or folder, keep theirs and make `docs/README.md` match.
- Create a file or folder only when it has real content. A new repo needs only `AGENTS.md`, `docs/README.md` and `docs/ethos.md`. Empty folders and placeholder headings look like finished docs and hide what is missing.
- Add a folder's `README.md` with its first document.
- Split `conventions.md`, `architecture.md` or `learnings.md` into a folder of the same name when it gets long.
- Add `playbooks/` only for repeatable tasks, such as a deploy, that are too long for `AGENTS.md`.

Templates are in `assets/`. `assets/docs/` mirrors the layout, and `assets/agents-template.md` holds the `AGENTS.md` sections. Copy the ones you need. Where there is no template, such as a README for `playbooks/`, write three to five lines in the same style. When the repo already has a file, keep its wording and add only the rules it lacks.

## 1. Look first

- List the docs, including files git does not track: `git ls-files -co --exclude-standard`. Look for `docs/` and `AGENTS.md` at any level, and design notes at the root.
- Save the output of `git status --short`. Files that are untracked or have uncommitted changes cannot be restored from git, and staged work that is already there is not yours to disturb.
- Run `python3 <this skill's folder>/scripts/check_links.py <repo>` and keep the output. It tells you later which broken links are yours.
- Check whether `docs/` is the source of a published site or manual, for example if it holds `book.toml`, `conf.py`, `hugo.toml` or a user guide, or a site config elsewhere points at it. Internal notes there could be published. Stop and ask where these docs should live.

If the repo has no docs beyond a README or an `AGENTS.md`, do steps 2 and 4. Otherwise do steps 2 to 4. Always finish with step 5.

## 2. Ethos

First collect what the user has already said about intent, in this conversation, `AGENTS.md`, the README and the specs. Move or quote their words instead of rewriting them. Then ask for what is missing, in one message, as short questions they can answer in a few words:

- **Audience:** who uses it, and on what?
- **Stage:** experiment, personal tool or production?
- **UX preferences:** what should using it feel like?
- **Must be right:** what can never break?
- **Fine to ignore:** what should nobody spend time on?
- **When in doubt:** which side wins, such as simple over flexible?

In the same message, ask what agents should never touch, or ask about first. That answer goes in the **Boundaries** section of `AGENTS.md`, not in the ethos.

Never fill a gap with a guess: agents will treat it as the user's intent. Leave out the line for anything unanswered, and say so in the report. In a repo that already has docs, ask these with your other questions at the end.

## 3. Tidy existing docs

Do everything that is clear, then ask all remaining questions together at the end. Do not ask for approval of the whole plan: the user reviews the diff.

### Sort by question

Sort each document by the question it answers, not by its current folder or title. The sentence test in `assets/docs/README.md` settles most cases. Common moves:

| Found | Goes to |
|---|---|
| `adrs/`, `decisions/`, `decision-records/` | `adr/`, keeping each number |
| `spec/`, `plan/` | `specs/`, `plans/` |
| `arch/` | `architecture.md`, or `architecture/` if it has several files |
| A style, theme or naming guide | `conventions.md` or `conventions/` |
| A list of small decisions, or "decided against" | `adr/misc-choices.md`, linked from where it was |
| Product-wide principles inside a spec | `ethos.md`. Principles about one feature stay in its spec |
| Undated research | Add the date the document gives, or else of its first commit |
| `archive/`, `completed/` | Read each file. Close finished plans, and sort the rest by what they hold. If a record fits nowhere, leave it and ask |
| `TODO.md`, known bugs | `backlog.md` |

If something fits nowhere, such as images, examples or the user's own notes, leave it where it is and mention it. Do not invent a folder for it. Leave nested `AGENTS.md` files in place too: they apply to the code beside them.

### Move safely

- Before moving a file, search the whole repo for its path, code and config included. Look for full web addresses as well. If something outside the repo may link to it, such as a published page or a shared link, leave it and ask.
- Move tracked files with `git mv`, and never renumber ADRs, because code and commits refer to the numbers.
- If the destination already exists, keep both documents until you know how they fit together. Two documents on one topic can have different authority, such as a contract the code must follow and a description of how it is now. Keep that difference clear.
- Move text as it is. This is a tidy, not a rewrite. If two documents contradict each other, leave both statements and report them.

### Close finished plans

Old plans are the main thing that misleads agents, so give this the most care. Judge each plan by the code, tests and git history, not by its status line, which is often out of date. Start with its status, unticked boxes, and anything marked decided or not verified. Read the rest closely when those disagree with the code.

- **Built, with only manual checks or small leftovers open:** this is finished. Close it.
- **Partly built:** keep it, and correct its status if that is wrong.
- **Draft or deferred:** keep it, and list it for the user to keep or drop.
- **Cannot tell:** keep it and ask.

To close a plan, follow "Closing a finished plan" in `assets/docs/README.md`. Check the specs and ADRs first, because they often hold its lasting facts already.

An ADR or spec can also still say "proposed" or "draft" after the work is built. Record that it is built, but leave "accepted" to the user.

If a file you would delete is untracked or has uncommitted changes, leave it whole and ask first. Moving its contents out before the answer would leave two copies.

### Shrink the docs index

`docs/README.md` maps folders, not files, because a list of files goes stale. It can still link the few documents that are required reading. Add a row for any extra folder the repo keeps, such as `playbooks/`. If an index entry holds a fact found nowhere else, move that fact to its document before you remove the entry.

## 4. AGENTS.md

Use the sections in `assets/agents-template.md`. Leave out any section or line that would be empty, or that the file already covers.

- **Commands:** list only what you have checked. Run the quick local ones, such as tests and lint, and make sure they really did something: a test command can pass by finding no tests. For anything slow, or that installs, deploys or publishes, only confirm that it is defined. Include how to run a single test. If a command in the repo's own docs is wrong, list the working one here and report the wrong one.
- **Docs** and **Code comments:** copy these as they are, changing only the comment marker in the example to suit the repo's main language. They may mention folders that do not exist yet.
- **Purpose**, **Conventions** and **Boundaries:** use the user's answers or existing docs, never a guess.
- **Gotchas:** only traps you have seen, here or in the docs.

Aim for under 100 lines. It is loaded into every session, so leave out folder tours, architecture, generic advice and anything the user's global instructions already say.

If the file exists, add what is missing and keep the user's text, even if that goes over 100 lines. Change their lines only where the tidy made them untrue, such as a path that moved. List duplicates, conflicts and parts that belong in `docs/` so they can decide.

## 5. Check and report

- Run `check_links.py` again and fix every broken link that was not there before. It cannot tell when a link now reaches the wrong file, so check the links inside each document you moved.
- If the repo has a formatter that covers Markdown, run it on the files you changed.
- Search the whole repo again for the old paths of everything you moved or deleted.
- Compare `git status --short` with the one you saved. Read `git diff HEAD`, which includes staged moves, and every new file. Make sure nothing was lost that exists nowhere else.

Do not commit unless the user asks. Report briefly, leaving out any part that does not apply:

1. What changed, in a few lines.
2. Each plan you deleted, and where its lasting facts and open checks went.
3. What needs the user: open questions, missing ethos answers, draft plans, docs that contradict each other, and `AGENTS.md` duplicates or conflicts.
4. Problems you noticed in the code. Report these instead of fixing them or adding them to the docs.
