# Place a product screenshot

[All examples](../README.md) / [Editor and prototypes](README.md) · **Writes to Hitet**

## Prompt

> Use my approved public screenshot on the board.

## What to verify

Replace IMAGE_URL with an authorized public HTTPS image. Use the returned media_id in the second call. Check the aspect ratio.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID`, `IMAGE_URL`, `MEDIA_ID` with values from the selected file or prior results.

### 1. [`add_image`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#add_image)

```json
{
  "id": "BOARD_ID",
  "url": "IMAGE_URL"
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "BOARD_ID",
  "operations": [
    {
      "op": "add",
      "type": "image",
      "props": {
        "mediaId": "MEDIA_ID"
      }
    }
  ],
  "preview": true
}
```

Next → [Interactive prototypes across devices](prototype.md)
