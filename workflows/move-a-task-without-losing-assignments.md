# Move a task without losing assignments

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the launch board. Move the selected card to the top of Review, check Test links and add a new Verify translations item. Preserve current owners and labels.

## What to verify

Use a card ID when titles repeat. Omit members and labels to preserve them. Moving a card does not by itself mark it done.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `KANBAN_ID`, `CARD_ID`, `REVIEW_LIST_ID`, `TEST_LINKS_ITEM_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "KANBAN_ID",
  "detail": "full"
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "KANBAN_ID",
  "operations": [
    {
      "op": "move",
      "id": "CARD_ID",
      "parent": "REVIEW_LIST_ID",
      "place": {
        "side": "first"
      }
    },
    {
      "op": "update",
      "id": "TEST_LINKS_ITEM_ID",
      "props": {
        "done": true
      }
    },
    {
      "op": "add",
      "type": "checklist_item",
      "props": {
        "text": "Verify translations"
      },
      "parent": "CARD_ID"
    }
  ]
}
```

Next → [Build a retrospective action plan from sticky notes](build-a-retrospective-action-plan-from-sticky-notes.md)
