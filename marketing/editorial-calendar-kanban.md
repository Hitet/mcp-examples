# Editorial calendar Kanban

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

A small editorial team is preparing a comparison guide. Review claims before scheduling distribution.

## Prompt

> Create "Editorial calendar Kanban" in Hitet with lists Pitched → Editing → Scheduled. Put both tasks in Pitched with their own checklists. Write setup comparison: Capture setup steps, Verify terminology. Prepare launch email: Add article link, Preview mobile layout. Add this rule to the first card: Do not schedule the email until the final URL works.

## What to verify

Both cards should still be in Pitched. Do not schedule the email until the final URL works.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Editorial calendar Kanban",
  "lists": [
    {
      "title": "Pitched"
    },
    {
      "title": "Editing"
    },
    {
      "title": "Scheduled"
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
      "title": "Write setup comparison",
      "list": "Pitched",
      "checklist": [
        "Capture setup steps",
        "Verify terminology"
      ],
      "description": "Do not schedule the email until the final URL works."
    },
    {
      "title": "Prepare launch email",
      "list": "Pitched",
      "checklist": [
        "Add article link",
        "Preview mobile layout"
      ]
    }
  ]
}
```

**Next in this collection** · [Newsletter reader poll](newsletter-reader-poll.md)
