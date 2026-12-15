# Turn meeting notes into a project board

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read my meeting doc. Extract only explicit commitments. Show the proposed cards and wait for approval before creating a board. Leave uncertain owners blank.

## What to verify

For “We will test signup and review copy. Maybe redesign later”, create two cards. Keep the speculative redesign out of the queue.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "DOC_ID"
}
```

### 2. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Meeting actions",
  "lists": [
    {
      "title": "Agreed",
      "cards": [
        {
          "title": "Test signup"
        },
        {
          "title": "Review copy"
        }
      ]
    },
    {
      "title": "Done"
    }
  ]
}
```

**Next in this collection** · [Convert a mind map into a structured document](convert-a-mind-map-into-a-structured-document.md)
