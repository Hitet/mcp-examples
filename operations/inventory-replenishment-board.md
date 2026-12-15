# Inventory replenishment board

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

A studio is choosing a print supplier for a small pilot. Keep evaluation criteria consistent between vendors.

## Prompt

> Create "Inventory replenishment board" in Hitet with lists Requested → Ordered → Received. Put both tasks in Requested with their own checklists. Restock sample paper: Count remaining sheets, Confirm paper weight. Order shipping sleeves: Measure format, Check delivery date. Add this rule to the first card: Mark received only after comparing delivered quantities with the order.

## What to verify

Both cards should still be in Requested. Mark received only after comparing delivered quantities with the order.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Inventory replenishment board",
  "lists": [
    {
      "title": "Requested"
    },
    {
      "title": "Ordered"
    },
    {
      "title": "Received"
    }
  ]
}
```

### 2. [`add_kanban_cards`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#add_kanban_cards)

```json
{
  "kanban_id": "KANBAN_ID",
  "cards": [
    {
      "title": "Restock sample paper",
      "list": "Requested",
      "checklist": [
        "Count remaining sheets",
        "Confirm paper weight"
      ],
      "description": "Mark received only after comparing delivered quantities with the order."
    },
    {
      "title": "Order shipping sleeves",
      "list": "Requested",
      "checklist": [
        "Measure format",
        "Check delivery date"
      ]
    }
  ]
}
```

**Next in this collection** · [Supplier performance scorecard](supplier-performance-scorecard.md)
