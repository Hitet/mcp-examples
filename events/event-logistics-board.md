# Event logistics board

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

A community group is hosting a hybrid workshop. Rehearse remote participation before opening the room.

## Prompt

> Create "Event logistics board" in Hitet with lists Proposed → Confirmed → Rehearsed. Put both tasks in Proposed with their own checklists. Prepare remote room: Enable captions, Check guest access. Brief presenters: Confirm slot length, Collect backup slides. Add this rule to the first card: Only move a task to Rehearsed after a live walkthrough.

## What to verify

Both cards should still be in Proposed. Only move a task to Rehearsed after a live walkthrough.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Event logistics board",
  "lists": [
    {
      "title": "Proposed"
    },
    {
      "title": "Confirmed"
    },
    {
      "title": "Rehearsed"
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
      "title": "Prepare remote room",
      "list": "Proposed",
      "checklist": [
        "Enable captions",
        "Check guest access"
      ],
      "description": "Only move a task to Rehearsed after a live walkthrough."
    },
    {
      "title": "Brief presenters",
      "list": "Proposed",
      "checklist": [
        "Confirm slot length",
        "Collect backup slides"
      ]
    }
  ]
}
```

**Next in this collection** · [Event evaluation form](event-evaluation-form.md)
