# Accessibility review board

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

## Prompt

> Create "Accessibility review board" in Hitet with lists To test → Needs changes → Retested. Put both tasks in To test with their own checklists. Check focus order: Tab through fields, Verify reverse order. Review error copy: Trigger empty input, Check recovery guidance. Add this rule to the first card: Retest the same interaction after changes.

## What to verify

Both cards should still be in To test. Retest the same interaction after changes.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Accessibility review board",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "To test"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Needs changes"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Retested"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Check focus order",
        "description": "Retest the same interaction after changes.",
        "checklist": [
          {
            "text": "Tab through fields"
          },
          {
            "text": "Verify reverse order"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Review error copy",
        "checklist": [
          {
            "text": "Trigger empty input"
          },
          {
            "text": "Check recovery guidance"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Checkout experience survey](checkout-experience-survey.md)
