# Research synthesis board

[All examples](../README.md) / [User research](README.md) · **Creates files**

## Prompt

> Create "Research synthesis board" in Hitet with lists Observations → Clustering → Validated. Put both tasks in Observations with their own checklists. Group missed confirmation prompts: Remove identifiers, Count distinct sessions. Review mobile failures: Compare screen sizes, Look for counterexamples. Add this rule to the first card: Promote a theme only when its evidence links are recorded.

## What to verify

Both cards should still be in Observations. Promote a theme only when its evidence links are recorded.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Research synthesis board",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Observations"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Clustering"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Validated"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Group missed confirmation prompts",
        "description": "Promote a theme only when its evidence links are recorded.",
        "checklist": [
          {
            "text": "Remove identifiers"
          },
          {
            "text": "Count distinct sessions"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Review mobile failures",
        "checklist": [
          {
            "text": "Compare screen sizes"
          },
          {
            "text": "Look for counterexamples"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Usability testing questionnaire](usability-testing-questionnaire.md)
