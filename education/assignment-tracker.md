# Assignment tracker

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

An instructor is planning a short course on interpreting charts. Build practice around mistakes learners actually make.

## Prompt

> Create "Assignment tracker" in Hitet with lists Assigned → In review → Complete. Put both tasks in Assigned with their own checklists. Annotate two graphs: Label units, Identify baselines. Write interpretation: Cite two values, State one limitation. Add this rule to the first card: Complete work only when another reader can verify the claim.

## What to verify

Both cards should still be in Assigned. Complete work only when another reader can verify the claim.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Assignment tracker",
  "lists": [
    {
      "title": "Assigned"
    },
    {
      "title": "In review"
    },
    {
      "title": "Complete"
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
      "title": "Annotate two graphs",
      "list": "Assigned",
      "checklist": [
        "Label units",
        "Identify baselines"
      ],
      "description": "Complete work only when another reader can verify the claim."
    },
    {
      "title": "Write interpretation",
      "list": "Assigned",
      "checklist": [
        "Cite two values",
        "State one limitation"
      ]
    }
  ]
}
```

**Next in this collection** · [Workshop exit ticket](workshop-exit-ticket.md)
