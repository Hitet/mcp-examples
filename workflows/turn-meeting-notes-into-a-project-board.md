# Turn meeting notes into a project board

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read my meeting doc. Extract only explicit commitments. Show the proposed cards and wait for approval before creating a board. Leave uncertain owners blank.

## What to verify

For “We will test signup and review copy. Maybe redesign later”, create two cards. Keep the speculative redesign out of the queue.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "DOC_ID",
  "detail": "full"
}
```

### 2. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Meeting actions",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Agreed"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Test signup"
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Review copy"
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Done"
      },
      "key": "list1"
    }
  ]
}
```

Next → [Convert a mind map into a structured document](convert-a-mind-map-into-a-structured-document.md)
