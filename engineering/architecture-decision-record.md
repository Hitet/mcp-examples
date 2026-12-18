# Architecture decision record

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Architecture decision record". Goal: Choose how to validate a replacement reporting database. Context: Time-zone differences can change daily totals. Approach: Run both readers against a fixed historical interval and compare normalized output. Out of scope: Moving production writes. End with these two unchecked review items: Rows, totals and date boundaries match for the agreed fixtures. Record latency separately so one fast result cannot hide a count mismatch.

## What to verify

Confirm the document treats “Moving production writes” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Architecture decision record",
  "content": "## Goal\nChoose how to validate a replacement reporting database.\n\n## Context\nTime-zone differences can change daily totals.\n\n## Approach\nRun both readers against a fixed historical interval and compare normalized output.\n\n## Out of scope\nMoving production writes"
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
        "text": "## Review\n- [ ] Rows, totals and date boundaries match for the agreed fixtures.\n- [ ] Record latency separately so one fast result cannot hide a count mismatch."
      }
    }
  ]
}
```

Next → [Release checklist board](release-checklist-board.md)
