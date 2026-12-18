# Move a background behind a diagram

[All examples](../README.md) / [Editor and prototypes](README.md) · **Writes to Hitet**

## Prompt

> Inspect the board and put the selected enclosure behind the diagram. Check for clipped labels.

## What to verify

Replace BACKGROUND_ID with the enclosure ID. Inspect the preview after the change. Intentional containment can appear as overlap.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID`, `BACKGROUND_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "BOARD_ID",
  "detail": "full"
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "BOARD_ID",
  "operations": [
    {
      "op": "order",
      "how": "back",
      "id": "BACKGROUND_ID"
    }
  ]
}
```

### 3. [`preview`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#preview)

```json
{
  "id": "BOARD_ID",
  "max_size": 1400
}
```

Next → [Inspect an earlier revision](history.md)
