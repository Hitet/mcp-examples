# Event logistics board

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

## Prompt

> Create "Event logistics board" in Hitet with lists Proposed → Confirmed → Rehearsed. Put both tasks in Proposed with their own checklists. Prepare remote room: Enable captions, Check guest access. Brief presenters: Confirm slot length, Collect backup slides. Add this rule to the first card: Only move a task to Rehearsed after a live walkthrough.

## What to verify

Both cards should still be in Proposed. Only move a task to Rehearsed after a live walkthrough.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Event logistics board",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Proposed"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Confirmed"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Rehearsed"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Prepare remote room",
        "description": "Only move a task to Rehearsed after a live walkthrough.",
        "checklist": [
          {
            "text": "Enable captions"
          },
          {
            "text": "Check guest access"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Brief presenters",
        "checklist": [
          {
            "text": "Confirm slot length"
          },
          {
            "text": "Collect backup slides"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Event evaluation form](event-evaluation-form.md)
