# Interview preparation worksheet

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Interview preparation worksheet". Goal: Prepare a concise story about improving a reporting workflow. Context: The interviewer needs evidence of individual contribution. Approach: Outline situation, task, action and result with a source for every number. Out of scope: Inventing metrics or employer details. End with these two unchecked review items: A two-minute answer distinguishes personal decisions from team outcomes. Flag unsupported claims for removal before rehearsal.

## What to verify

Confirm the document treats “Inventing metrics or employer details” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Interview preparation worksheet",
  "content": "## Goal\nPrepare a concise story about improving a reporting workflow.\n\n## Context\nThe interviewer needs evidence of individual contribution.\n\n## Approach\nOutline situation, task, action and result with a source for every number.\n\n## Out of scope\nInventing metrics or employer details"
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
        "text": "## Review\n- [ ] A two-minute answer distinguishes personal decisions from team outcomes.\n- [ ] Flag unsupported claims for removal before rehearsal."
      }
    }
  ]
}
```

Next → [Job application tracker](job-application-tracker.md)
