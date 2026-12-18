# Content brief for a comparison page

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Content brief for a comparison page". Goal: Help small teams choose a planning tool. Context: Readers need to compare setup time and collaboration options. Approach: Use one identical sample project for every product and record the test date. Out of scope: Unverified ranking claims. End with these two unchecked review items: Every comparison row links to a dated primary source or a documented test. Recheck pricing before publication.

## What to verify

Confirm the document treats “Unverified ranking claims” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Content brief for a comparison page",
  "content": "## Goal\nHelp small teams choose a planning tool.\n\n## Context\nReaders need to compare setup time and collaboration options.\n\n## Approach\nUse one identical sample project for every product and record the test date.\n\n## Out of scope\nUnverified ranking claims"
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
        "text": "## Review\n- [ ] Every comparison row links to a dated primary source or a documented test.\n- [ ] Recheck pricing before publication."
      }
    }
  ]
}
```

Next → [Editorial calendar Kanban](editorial-calendar-kanban.md)
