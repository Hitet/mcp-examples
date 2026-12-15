# Research synthesis board

[All examples](../README.md) / [User research](README.md) · **Creates files**

Investigate why readers abandon a newsletter signup. Keep participant identities out of shared notes.

## Prompt

> Create "Research synthesis board" in Hitet with lists Observations → Clustering → Validated. Put both tasks in Observations with their own checklists. Group missed confirmation prompts: Remove identifiers, Count distinct sessions. Review mobile failures: Compare screen sizes, Look for counterexamples. Add this rule to the first card: Promote a theme only when its evidence links are recorded.

## What to verify

Both cards should still be in Observations. Promote a theme only when its evidence links are recorded.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Research synthesis board",
  "lists": [
    {
      "title": "Observations"
    },
    {
      "title": "Clustering"
    },
    {
      "title": "Validated"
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
      "title": "Group missed confirmation prompts",
      "list": "Observations",
      "checklist": [
        "Remove identifiers",
        "Count distinct sessions"
      ],
      "description": "Promote a theme only when its evidence links are recorded."
    },
    {
      "title": "Review mobile failures",
      "list": "Observations",
      "checklist": [
        "Compare screen sizes",
        "Look for counterexamples"
      ]
    }
  ]
}
```

**Next in this collection** · [Usability testing questionnaire](usability-testing-questionnaire.md)
