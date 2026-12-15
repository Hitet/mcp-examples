# Architecture decision record

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

A reporting service is switching to a new data store. Keep the release reversible until output matches.

## Prompt

> Write a Hitet doc called "Architecture decision record". Goal: Choose how to validate a replacement reporting database. Context: Time-zone differences can change daily totals. Approach: Run both readers against a fixed historical interval and compare normalized output. Out of scope: Moving production writes. End with these two unchecked review items: Rows, totals and date boundaries match for the agreed fixtures. Record latency separately so one fast result cannot hide a count mismatch.

## What to verify

Confirm the document treats “Moving production writes” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Architecture decision record",
  "markdown": "## Goal\nChoose how to validate a replacement reporting database.\n\n## Context\nTime-zone differences can change daily totals.\n\n## Approach\nRun both readers against a fixed historical interval and compare normalized output.\n\n## Out of scope\nMoving production writes"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] Rows, totals and date boundaries match for the agreed fixtures.\n- [ ] Record latency separately so one fast result cannot hide a count mismatch."
}
```

**Next in this collection** · [Release checklist board](release-checklist-board.md)
