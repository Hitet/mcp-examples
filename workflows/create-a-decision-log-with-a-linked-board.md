# Create a decision log with a linked board

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Creates files**

## Prompt

> Create a whiteboard with two alternative release strategies. Create a separate decision doc linking back to the returned board URL. Leave the decision open.

## What to verify

Replace BOARD_URL with the link from the first result. Check that readers can open both files. A link alone does not grant permission.

## MCP arguments

Replace `BOARD_URL` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Release alternatives",
  "stickies": [
    {
      "text": "Small pilot",
      "color": "green"
    },
    {
      "text": "Single release",
      "color": "blue"
    }
  ]
}
```

### 2. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Release decision",
  "markdown": "[Review the alternatives](BOARD_URL)\n\n## Decision\nPending\n\n## Criteria\n- Reversibility\n- Support capacity"
}
```

**Next in this collection** · [Turn meeting notes into a project board](turn-meeting-notes-into-a-project-board.md)
