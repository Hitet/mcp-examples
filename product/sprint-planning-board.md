# Sprint planning board

[All examples](../README.md) / [Product management](README.md) · **Creates files**

A team is testing a shorter onboarding path. Decide whether a faster first session actually helps people return.

## Prompt

> Create "Sprint planning board" in Hitet with lists Ready → Building → Acceptance. Put both tasks in Ready with their own checklists. Add starter page: Create sample fixture, Test blank option. Measure first publish: Exclude staff events, Check repeated clicks. Add this rule to the first card: Move the sample only after the blank path still works.

## What to verify

Both cards should still be in Ready. Move the sample only after the blank path still works.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Sprint planning board",
  "lists": [
    {
      "title": "Ready"
    },
    {
      "title": "Building"
    },
    {
      "title": "Acceptance"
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
      "title": "Add starter page",
      "list": "Ready",
      "checklist": [
        "Create sample fixture",
        "Test blank option"
      ],
      "description": "Move the sample only after the blank path still works."
    },
    {
      "title": "Measure first publish",
      "list": "Ready",
      "checklist": [
        "Exclude staff events",
        "Check repeated clicks"
      ]
    }
  ]
}
```

**Next in this collection** · [Beta feedback survey](beta-feedback-survey.md)
