# Inventory replenishment board

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

## Prompt

> Create "Inventory replenishment board" in Hitet with lists Requested → Ordered → Received. Put both tasks in Requested with their own checklists. Restock sample paper: Count remaining sheets, Confirm paper weight. Order shipping sleeves: Measure format, Check delivery date. Add this rule to the first card: Mark received only after comparing delivered quantities with the order.

## What to verify

Both cards should still be in Requested. Mark received only after comparing delivered quantities with the order.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Inventory replenishment board",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Requested"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Ordered"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Received"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Restock sample paper",
        "description": "Mark received only after comparing delivered quantities with the order.",
        "checklist": [
          {
            "text": "Count remaining sheets"
          },
          {
            "text": "Confirm paper weight"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Order shipping sleeves",
        "checklist": [
          {
            "text": "Measure format"
          },
          {
            "text": "Check delivery date"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Supplier performance scorecard](supplier-performance-scorecard.md)
