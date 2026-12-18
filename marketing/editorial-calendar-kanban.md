# Editorial calendar Kanban

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

## Prompt

> Create "Editorial calendar Kanban" in Hitet with lists Pitched → Editing → Scheduled. Put both tasks in Pitched with their own checklists. Write setup comparison: Capture setup steps, Verify terminology. Prepare launch email: Add article link, Preview mobile layout. Add this rule to the first card: Do not schedule the email until the final URL works.

## What to verify

Both cards should still be in Pitched. Do not schedule the email until the final URL works.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Editorial calendar Kanban",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Pitched"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Editing"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Scheduled"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Write setup comparison",
        "description": "Do not schedule the email until the final URL works.",
        "checklist": [
          {
            "text": "Capture setup steps"
          },
          {
            "text": "Verify terminology"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Prepare launch email",
        "checklist": [
          {
            "text": "Add article link"
          },
          {
            "text": "Preview mobile layout"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Newsletter reader poll](newsletter-reader-poll.md)
