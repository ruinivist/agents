# <Project name>

<What it is, in one or two lines.> Who it is for and what matters: [docs/ethos.md](docs/ethos.md).

## Commands

- Install: `<command>`
- Run: `<command>`
- Check before finishing: `<test, lint and type check commands>`
- Run one test: `<command with an example path>`

## Docs

- Read [docs/ethos.md](docs/ethos.md) before making product, UX or scope choices.
- Start at [docs/README.md](docs/README.md) to find other docs, or to decide where a new one goes.
- Read a docs folder's `README.md` before adding, changing or removing files in it.
- Read the spec and any related decision before changing behavior, and update the spec in the same commit.
- When a plan is finished, close it as `docs/README.md` describes.
- Before deleting a doc, check that git has its latest version. If it is untracked or has uncommitted changes, ask first.

## Conventions

- <Short rules that apply to most tasks. Longer ones go in docs/conventions.md, linked here.>

## Code comments

- If it isn't obvious why some handling exists, add a short comment right above it: what broke, or would break, and why it's done this way. For example: `// Retry once: the first request after login can return 401.`
- Don't remove that handling unless the reason no longer applies.
- Don't comment code that already explains itself.

## Boundaries

- Never: <for example, commit credentials or edit generated files>
- Ask first: <for example, adding a dependency or changing stored data>

## Gotchas

- <Misleading code, setup traps, and anything that had to be corrected twice.>
