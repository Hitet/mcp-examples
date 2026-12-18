# Create a decision log with a linked board

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Creates files**

## Prompt

> Create a whiteboard with two alternative release strategies. Create a separate decision doc linking back to the returned board URL. Leave the decision open.

## What to verify

Replace BOARD_URL with the link from the first result. Check that readers can open both files. A link alone does not grant permission.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_URL` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Release alternatives",
  "operations": [
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Small pilot",
        "tone": "green"
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Single release",
        "tone": "blue"
      }
    }
  ]
}
```

### 2. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Release decision",
  "content": "[Review the alternatives](BOARD_URL)\n\n## Decision\nPending\n\n## Criteria\n- Reversibility\n- Support capacity"
}
```

Next → [Turn meeting notes into a project board](turn-meeting-notes-into-a-project-board.md)
