# Support handoff template

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Support handoff template". Goal: Help the next shift continue an export investigation. Context: An empty export can be a valid result for the selected filters. Approach: Record the filter range, sample row count and observed file contents. Out of scope: Including a real customer file. End with these two unchecked review items: A teammate can reproduce the behavior using synthetic rows. State who owns the next update and when it is due.

## What to verify

Confirm the document treats “Including a real customer file” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Support handoff template",
  "content": "## Goal\nHelp the next shift continue an export investigation.\n\n## Context\nAn empty export can be a valid result for the selected filters.\n\n## Approach\nRecord the filter range, sample row count and observed file contents.\n\n## Out of scope\nIncluding a real customer file"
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
        "text": "## Review\n- [ ] A teammate can reproduce the behavior using synthetic rows.\n- [ ] State who owns the next update and when it is due."
      }
    }
  ]
}
```

Next → [Customer issue queue](customer-issue-queue.md)
