# Research interview guide

[All examples](../README.md) / [User research](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Research interview guide". Goal: Understand how readers decide whether to subscribe. Context: Signup starts exceed confirmed subscriptions. Approach: Ask participants to narrate their last attempt before showing the current design. Out of scope: Collecting personal email addresses. End with these two unchecked review items: Each note separates observed behavior from the moderator’s interpretation. Record contradictory evidence alongside recurring themes.

## What to verify

Confirm the document treats “Collecting personal email addresses” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Research interview guide",
  "content": "## Goal\nUnderstand how readers decide whether to subscribe.\n\n## Context\nSignup starts exceed confirmed subscriptions.\n\n## Approach\nAsk participants to narrate their last attempt before showing the current design.\n\n## Out of scope\nCollecting personal email addresses"
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "DOC_ID",
  "operations": [
    {
      "op": "add",
      "type": "markdown",
      "props": {
        "text": "## Review\n- [ ] Each note separates observed behavior from the moderator’s interpretation.\n- [ ] Record contradictory evidence alongside recurring themes."
      }
    }
  ]
}
```

Next → [Research synthesis board](research-synthesis-board.md)
