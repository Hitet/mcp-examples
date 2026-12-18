# Sprint planning board

[All examples](../README.md) / [Product management](README.md) · **Creates files**

## Prompt

> Create "Sprint planning board" in Hitet with lists Ready → Building → Acceptance. Put both tasks in Ready with their own checklists. Add starter page: Create sample fixture, Test blank option. Measure first publish: Exclude staff events, Check repeated clicks. Add this rule to the first card: Move the sample only after the blank path still works.

## What to verify

Both cards should still be in Ready. Move the sample only after the blank path still works.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Sprint planning board",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Ready"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Building"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Acceptance"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Add starter page",
        "description": "Move the sample only after the blank path still works.",
        "checklist": [
          {
            "text": "Create sample fixture"
          },
          {
            "text": "Test blank option"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Measure first publish",
        "checklist": [
          {
            "text": "Exclude staff events"
          },
          {
            "text": "Check repeated clicks"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Beta feedback survey](beta-feedback-survey.md)
