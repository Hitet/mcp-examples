# Support handoff template

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

A support team is reducing repeat contacts about missing exports. Separate reproduction work from customer communication.

## Prompt

> Write a Hitet doc called "Support handoff template". Goal: Help the next shift continue an export investigation. Context: An empty export can be a valid result for the selected filters. Approach: Record the filter range, sample row count and observed file contents. Out of scope: Including a real customer file. End with these two unchecked review items: A teammate can reproduce the behavior using synthetic rows. State who owns the next update and when it is due.

## What to verify

Confirm the document treats “Including a real customer file” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Support handoff template",
  "markdown": "## Goal\nHelp the next shift continue an export investigation.\n\n## Context\nAn empty export can be a valid result for the selected filters.\n\n## Approach\nRecord the filter range, sample row count and observed file contents.\n\n## Out of scope\nIncluding a real customer file"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] A teammate can reproduce the behavior using synthetic rows.\n- [ ] State who owns the next update and when it is due."
}
```

**Next in this collection** · [Customer issue queue](customer-issue-queue.md)
