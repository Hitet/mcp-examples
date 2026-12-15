# Job application tracker

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

A job seeker is moving into product analytics. Keep employer requirements separate from personal preferences.

## Prompt

> Create "Job application tracker" in Hitet with lists Saved → Applied → Interview. Put both tasks in Saved with their own checklists. Product analyst at Example Studio: Check time-zone overlap, Tailor portfolio link. Growth analyst at Sample Labs: Review role scope, Prepare cohort example. Add this rule to the first card: Move a role to Applied only after receiving submission confirmation.

## What to verify

Both cards should still be in Saved. Move a role to Applied only after receiving submission confirmation.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Job application tracker",
  "lists": [
    {
      "title": "Saved"
    },
    {
      "title": "Applied"
    },
    {
      "title": "Interview"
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
      "title": "Product analyst at Example Studio",
      "list": "Saved",
      "checklist": [
        "Check time-zone overlap",
        "Tailor portfolio link"
      ],
      "description": "Move a role to Applied only after receiving submission confirmation."
    },
    {
      "title": "Growth analyst at Sample Labs",
      "list": "Saved",
      "checklist": [
        "Review role scope",
        "Prepare cohort example"
      ]
    }
  ]
}
```

**Next in this collection** · [Mock interview feedback form](mock-interview-feedback-form.md)
