# Customer issue queue

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

## Prompt

> Create "Customer issue queue" in Hitet with lists New → Investigating → Resolved. Put both tasks in New with their own checklists. Reproduce empty CSV: Create sample rows, Apply date filter. Revise troubleshooting article: Add empty-state example, Verify instructions. Add this rule to the first card: Resolve the issue only after testing the original filter combination.

## What to verify

Both cards should still be in New. Resolve the issue only after testing the original filter combination.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Customer issue queue",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "New"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Investigating"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Resolved"
      },
      "key": "list2"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Reproduce empty CSV",
        "description": "Resolve the issue only after testing the original filter combination.",
        "checklist": [
          {
            "text": "Create sample rows"
          },
          {
            "text": "Apply date filter"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Revise troubleshooting article",
        "checklist": [
          {
            "text": "Add empty-state example"
          },
          {
            "text": "Verify instructions"
          }
        ]
      },
      "parent": "list0"
    }
  ]
}
```

Next → [Customer satisfaction survey](customer-satisfaction-survey.md)
