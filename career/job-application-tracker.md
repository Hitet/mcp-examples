# Job application tracker

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

## Prompt

> Create "Job application tracker" in Hitet with lists Saved → Applied → Interview. Put both tasks in Saved with their own checklists. Product analyst at Example Studio: Check time-zone overlap, Tailor portfolio link. Growth analyst at Sample Labs: Review role scope, Prepare cohort example. Add this rule to the first card: Move a role to Applied only after receiving submission confirmation.

## What to verify

Both cards should still be in Saved. Move a role to Applied only after receiving submission confirmation.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Job application tracker",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Saved"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Applied"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Interview"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Product analyst at Example Studio",
        "description": "Move a role to Applied only after receiving submission confirmation.",
        "checklist": [
          {
            "text": "Check time-zone overlap"
          },
          {
            "text": "Tailor portfolio link"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Growth analyst at Sample Labs",
        "checklist": [
          {
            "text": "Review role scope"
          },
          {
            "text": "Prepare cohort example"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Mock interview feedback form](mock-interview-feedback-form.md)
