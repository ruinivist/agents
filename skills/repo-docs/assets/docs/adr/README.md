# Decisions

What did we decide, and why? Record only what the owner has agreed to.

**Full ADR, `0001-title.md`:** for a real trade-off that is costly to reverse. Give the status, date, context, decision, alternatives and consequences, in about a page.

**`misc-choices.md`:** for everything smaller. One or two dated lines each:

> **YYYY-MM-DD: What we chose.** Why.

Ideas we turned down go there too, in a table of `Idea | Why not | Reconsider if`, so nobody proposes them again without a new argument.

- To change an ADR, add a new one and mark the old one `superseded by` it. Don't rewrite it: the old reasoning explains code that still exists.
- Never reuse or change a number. Code and commits refer to them.
- If a request goes against a decision, say so before acting on it.
