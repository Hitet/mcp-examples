# Research interview guide

[All examples](../README.md) / [User research](README.md) · **Creates files**

Investigate why readers abandon a newsletter signup. Keep participant identities out of shared notes.

## Prompt

> Write a Hitet doc called "Research interview guide". Goal: Understand how readers decide whether to subscribe. Context: Signup starts exceed confirmed subscriptions. Approach: Ask participants to narrate their last attempt before showing the current design. Out of scope: Collecting personal email addresses. End with these two unchecked review items: Each note separates observed behavior from the moderator’s interpretation. Record contradictory evidence alongside recurring themes.

## What to verify

Confirm the document treats “Collecting personal email addresses” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Research interview guide",
  "markdown": "## Goal\nUnderstand how readers decide whether to subscribe.\n\n## Context\nSignup starts exceed confirmed subscriptions.\n\n## Approach\nAsk participants to narrate their last attempt before showing the current design.\n\n## Out of scope\nCollecting personal email addresses"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] Each note separates observed behavior from the moderator’s interpretation.\n- [ ] Record contradictory evidence alongside recurring themes."
}
```

**Next in this collection** · [Research synthesis board](research-synthesis-board.md)
