# Release checklist board

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

A reporting service is switching to a new data store. Keep the release reversible until output matches.

## Prompt

> Create "Release checklist board" in Hitet with lists Queued → Implementing → Verified. Put both tasks in Queued with their own checklists. Build parity fixtures: Include leap day, Include empty date range. Document rollback: Identify read switch, Rehearse in staging. Add this rule to the first card: Keep rollback open until someone other than the author can follow it.

## What to verify

Both cards should still be in Queued. Keep rollback open until someone other than the author can follow it.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Release checklist board",
  "lists": [
    {
      "title": "Queued"
    },
    {
      "title": "Implementing"
    },
    {
      "title": "Verified"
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
      "title": "Build parity fixtures",
      "list": "Queued",
      "checklist": [
        "Include leap day",
        "Include empty date range"
      ],
      "description": "Keep rollback open until someone other than the author can follow it."
    },
    {
      "title": "Document rollback",
      "list": "Queued",
      "checklist": [
        "Identify read switch",
        "Rehearse in staging"
      ]
    }
  ]
}
```

**Next in this collection** · [Developer experience survey](developer-experience-survey.md)
