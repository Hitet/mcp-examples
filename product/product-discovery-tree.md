# Product discovery tree

[All examples](../README.md) / [Product management](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Product discovery tree". Use these branches: First session (Connect a data source, Invite a teammate); Return visit (Reopen last project, Complete a second task); Friction (Expired invite, Missing sample data). Add a separate Review branch with the question “Which obstacle prevents a second visit?”

## What to verify

Check for four first-level branches. "Complete a second task" should belong under "Return visit". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Product discovery tree",
  "content": "Product discovery tree\n- First session\n  - Connect a data source\n  - Invite a teammate\n- Return visit\n  - Reopen last project\n  - Complete a second task\n- Friction\n  - Expired invite\n  - Missing sample data",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "right"
      }
    }
  ]
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "MINDMAP_ID",
  "operations": [
    {
      "op": "add",
      "type": "outline",
      "props": {
        "text": "Review\n  Which obstacle prevents a second visit?"
      }
    }
  ]
}
```

Next → [Product requirements document](product-requirements-document.md)
