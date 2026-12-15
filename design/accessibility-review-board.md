# Accessibility review board

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

A design team is revising a checkout form. Test comprehension with a keyboard and a small screen.

## Prompt

> Create "Accessibility review board" in Hitet with lists To test → Needs changes → Retested. Put both tasks in To test with their own checklists. Check focus order: Tab through fields, Verify reverse order. Review error copy: Trigger empty input, Check recovery guidance. Add this rule to the first card: Retest the same interaction after changes.

## What to verify

Both cards should still be in To test. Retest the same interaction after changes.

## MCP arguments

Replace `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Accessibility review board",
  "lists": [
    {
      "title": "To test"
    },
    {
      "title": "Needs changes"
    },
    {
      "title": "Retested"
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
      "title": "Check focus order",
      "list": "To test",
      "checklist": [
        "Tab through fields",
        "Verify reverse order"
      ],
      "description": "Retest the same interaction after changes."
    },
    {
      "title": "Review error copy",
      "list": "To test",
      "checklist": [
        "Trigger empty input",
        "Check recovery guidance"
      ]
    }
  ]
}
```

**Next in this collection** · [Checkout experience survey](checkout-experience-survey.md)
