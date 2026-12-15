# Customer issue queue

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

A support team is reducing repeat contacts about missing exports. Separate reproduction work from customer communication.

## Prompt

> Create "Customer issue queue" in Hitet with lists New → Investigating → Resolved. Put both tasks in New with their own checklists. Reproduce empty CSV: Create sample rows, Apply date filter. Revise troubleshooting article: Add empty-state example, Verify instructions. Add this rule to the first card: Resolve the issue only after testing the original filter combination.

## What to verify

Both cards should still be in New. Resolve the issue only after testing the original filter combination.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Customer issue queue",
  "lists": [
    {
      "title": "New"
    },
    {
      "title": "Investigating"
    },
    {
      "title": "Resolved"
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
      "title": "Reproduce empty CSV",
      "list": "New",
      "checklist": [
        "Create sample rows",
        "Apply date filter"
      ],
      "description": "Resolve the issue only after testing the original filter combination."
    },
    {
      "title": "Revise troubleshooting article",
      "list": "New",
      "checklist": [
        "Add empty-state example",
        "Verify instructions"
      ]
    }
  ]
}
```

**Next in this collection** · [Customer satisfaction survey](customer-satisfaction-survey.md)
