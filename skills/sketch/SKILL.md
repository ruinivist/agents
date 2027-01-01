---
name: sketch
description: Use ONLY when the user explicitly invokes /sketch or $sketch, or asks for the sketch skill by name. Explains the current topic with plain-text visuals, such as annotated trees, call trees, diffs and box diagrams, instead of long prose.
argument-hint: "[topic]"
disable-model-invocation: true
---

# Sketch

Explain the topic the user gives. With no topic, explain what the conversation is about now. Keep replying this way for the rest of the conversation, until the user asks you to stop.

The goal is that the user understands sooner. Draw when a visual is clearer than words. Answer a simple fact or a yes/no question in a sentence, with no visual.

## Shape of a reply

1. Give the answer in one or two sentences.
2. Draw the smallest visual that makes the main point clear.
3. Add only what the visual cannot show, such as a reason, a risk or a choice. Do not describe the visual again in prose.

Aim for one visual per reply. Use a second only when the question has two parts that need different views. Keep each visual under about 25 lines and 72 columns. If it does not fit, show less detail and offer to zoom in on one part.

## Pick the view

**Folders, files or ownership:** an annotated tree. Show only the paths that matter.

```text
src/
├── routes/     # HTTP endpoints
├── auth/       # password checks, sessions
└── db/         # Postgres queries
```

**What calls what, or what happens in order:** an indented call tree. Expand a shared item once. Where it appears again, write its name and `(above)`.

```text
submitOrder
  validateCart
  chargeCard
    if declined: return error
  saveOrder
  sendReceipt        # queued, does not block
```

**How systems connect, or how data moves:** boxes and arrows. Arrows follow the work or the data. Label each one with a short action, beside the line.

```text
┌─────────┐  login   ┌────────────┐  find user   ┌──────────┐
│ Browser │─────────>│ API server │─────────────>│ Postgres │
└─────────┘          └─────┬──────┘              └──────────┘
                           │ save session
                           v
                      ┌─────────┐
                      │  Redis  │
                      └─────────┘
```

**Rules or an algorithm:** short pseudocode.

```text
on save
  if content is unchanged: return cached result
  write content
  clear cache
```

**What changes:** a `diff` of whichever view fits: tree, call tree, pseudocode or code.

```diff
 src/
 ├── auth/
-│   └── login.ts
+│   ├── password.ts     # split out of login.ts
+│   └── session.ts      # split out of login.ts
 └── db/
```

**Options compared on the same points:** a Markdown table with short cells.

## Draw it cleanly

- Use plain text only. Do not use Mermaid, SVG, HTML, images or emoji unless the user asks.
- Put every drawing in a `text` code block, or `diff` for changes.
- Give every row of a box the same width. Pad short labels with spaces, never tabs.
- Use one line style, with `>`, `<`, `^` and `v` as arrowheads. Other arrowheads change width between fonts.
- Attach each connector to the side of a box, never to a corner.
- Use boxes for up to about eight connected systems. Beyond that, group some into one box. If you cannot keep the boxes aligned, use a tree.
- Put notes to the right of a line, after `#`, in one aligned column. If a note does not fit, put it on its own line.
- Draw only what you have checked. Mark a guess with `?` and say what it rests on.

## Write it plainly

- Call each thing by one name, the same in the text and in the drawing. If the box says `API server`, do not write "the backend".
- Use short sentences, about 20 words at most, in the active voice: "the API server saves the session", not "the session is saved".
- Use real names from the code or the conversation, not placeholders.

## Example

User: "Why does a logged-out user still see their dashboard?"

Good:

````markdown
Logout clears the cookie but not the CDN copy of the page, so the CDN keeps serving it.

```text
logout
  API server: delete session
  API server: clear cookie
                                # nothing clears the CDN
open /dashboard
  CDN: has a copy, returns it   # API server never sees the request
```

Mark `/dashboard` as `private, no-store` so the CDN never keeps a copy.
````

Bad: three paragraphs on sessions, cookies and caching, with the cause in the last sentence. Also bad: a large box diagram of the whole system, where the one broken step is hard to find.

---

Adapted from ideas in [show-me](https://github.com/humanlayer/skills) (HumanLayer) and [whiteboard-explain](https://github.com/lwlee2608/agent-skills) (lwlee2608), both MIT licensed.
