# Move a task without losing assignments

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the launch board. Move the selected card to the top of Review, check Test links and add a new Verify translations item. Preserve current owners and labels.

## What to verify

Use a card ID when titles repeat. Omit members and labels to preserve them. Moving a card does not by itself mark it done.

## MCP arguments

Replace `KANBAN_ID`, `CARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "KANBAN_ID"
}
```

### 2. [`update_kanban_card`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#update_kanban_card)

```json
{
  "kanban_id": "KANBAN_ID",
  "card": "CARD_ID",
  "list": "Review",
  "position": "top",
  "check": [
    "Test links"
  ],
  "add_checklist": [
    "Verify translations"
  ]
}
```

**Next in this collection** · [Build a retrospective action plan from sticky notes](build-a-retrospective-action-plan-from-sticky-notes.md)
