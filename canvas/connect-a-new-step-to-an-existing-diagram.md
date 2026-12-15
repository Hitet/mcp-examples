# Connect a new step to an existing diagram

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Writes to Hitet**

## Prompt

> Read my order flow. After I confirm the existing dispatch object, connect it to a new Delivery receipt node with an arrow labeled Delivered.

## What to verify

Replace the source with the stored object ID from the read. The destination key is local to the addition. Verify the arrow direction.

## MCP arguments

Replace `BOARD_ID`, `DISPATCH_OBJECT_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "BOARD_ID"
}
```

### 2. [`add_to_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#add_to_board)

```json
{
  "board_id": "BOARD_ID",
  "objects": [
    {
      "type": "rounded",
      "id": "receipt",
      "text": "Delivery receipt"
    }
  ],
  "connectors": [
    {
      "from": "DISPATCH_OBJECT_ID",
      "to": "receipt",
      "label": "Delivered"
    }
  ]
}
```

**Next in this collection** · [Wireframe a newsletter signup page](wireframe-a-newsletter-signup-page.md)
