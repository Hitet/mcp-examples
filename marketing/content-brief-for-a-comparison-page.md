# Content brief for a comparison page

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

A small editorial team is preparing a comparison guide. Review claims before scheduling distribution.

## Prompt

> Write a Hitet doc called "Content brief for a comparison page". Goal: Help small teams choose a planning tool. Context: Readers need to compare setup time and collaboration options. Approach: Use one identical sample project for every product and record the test date. Out of scope: Unverified ranking claims. End with these two unchecked review items: Every comparison row links to a dated primary source or a documented test. Recheck pricing before publication.

## What to verify

Confirm the document treats “Unverified ranking claims” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Content brief for a comparison page",
  "markdown": "## Goal\nHelp small teams choose a planning tool.\n\n## Context\nReaders need to compare setup time and collaboration options.\n\n## Approach\nUse one identical sample project for every product and record the test date.\n\n## Out of scope\nUnverified ranking claims"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] Every comparison row links to a dated primary source or a documented test.\n- [ ] Recheck pricing before publication."
}
```

**Next in this collection** · [Editorial calendar Kanban](editorial-calendar-kanban.md)
