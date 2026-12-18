# Connect a new step to an existing diagram

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Writes to Hitet**

## Prompt

> Read my order flow. After I confirm the existing dispatch object, connect it to a new Delivery receipt node with an arrow labeled Delivered.

## What to verify

Replace the source with the stored object ID from the read. The destination key is local to the addition. Verify the arrow direction.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID`, `DISPATCH_OBJECT_ID` with values from the selected file or prior results.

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
      "op": "add",
      "type": "rounded",
      "props": {
        "text": "Delivery receipt"
      },
      "key": "receipt"
    },
    {
      "op": "add",
      "type": "connector",
      "props": {
        "from": "DISPATCH_OBJECT_ID",
        "to": "receipt",
        "text": "Delivered"
      }
    }
  ]
}
```

Next → [Wireframe a newsletter signup page](wireframe-a-newsletter-signup-page.md)
