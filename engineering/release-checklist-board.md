# Release checklist board

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

## Prompt

> Create "Release checklist board" in Hitet with lists Queued → Implementing → Verified. Put both tasks in Queued with their own checklists. Build parity fixtures: Include leap day, Include empty date range. Document rollback: Identify read switch, Rehearse in staging. Add this rule to the first card: Keep rollback open until someone other than the author can follow it.

## What to verify

Both cards should still be in Queued. Keep rollback open until someone other than the author can follow it.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Release checklist board",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Queued"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Implementing"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Verified"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Build parity fixtures",
        "description": "Keep rollback open until someone other than the author can follow it.",
        "checklist": [
          {
            "text": "Include leap day"
          },
          {
            "text": "Include empty date range"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Document rollback",
        "checklist": [
          {
            "text": "Identify read switch"
          },
          {
            "text": "Rehearse in staging"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Developer experience survey](developer-experience-survey.md)
