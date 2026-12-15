# Interview preparation worksheet

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

A job seeker is moving into product analytics. Keep employer requirements separate from personal preferences.

## Prompt

> Write a Hitet doc called "Interview preparation worksheet". Goal: Prepare a concise story about improving a reporting workflow. Context: The interviewer needs evidence of individual contribution. Approach: Outline situation, task, action and result with a source for every number. Out of scope: Inventing metrics or employer details. End with these two unchecked review items: A two-minute answer distinguishes personal decisions from team outcomes. Flag unsupported claims for removal before rehearsal.

## What to verify

Confirm the document treats “Inventing metrics or employer details” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Interview preparation worksheet",
  "markdown": "## Goal\nPrepare a concise story about improving a reporting workflow.\n\n## Context\nThe interviewer needs evidence of individual contribution.\n\n## Approach\nOutline situation, task, action and result with a source for every number.\n\n## Out of scope\nInventing metrics or employer details"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] A two-minute answer distinguishes personal decisions from team outcomes.\n- [ ] Flag unsupported claims for removal before rehearsal."
}
```

**Next in this collection** · [Job application tracker](job-application-tracker.md)
