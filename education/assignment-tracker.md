# Assignment tracker

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

## Prompt

> Create "Assignment tracker" in Hitet with lists Assigned → In review → Complete. Put both tasks in Assigned with their own checklists. Annotate two graphs: Label units, Identify baselines. Write interpretation: Cite two values, State one limitation. Add this rule to the first card: Complete work only when another reader can verify the claim.

## What to verify

Both cards should still be in Assigned. Complete work only when another reader can verify the claim.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Assignment tracker",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Assigned"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "In review"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Complete"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Annotate two graphs",
        "description": "Complete work only when another reader can verify the claim.",
        "checklist": [
          {
            "text": "Label units"
          },
          {
            "text": "Identify baselines"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Write interpretation",
        "checklist": [
          {
            "text": "Cite two values"
          },
          {
            "text": "State one limitation"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Workshop exit ticket](workshop-exit-ticket.md)
