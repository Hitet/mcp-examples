# Customer journey map

[All examples](../README.md) / [User research](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Customer journey map". Use these branches: Discovery (Article footer, Referral page); Signup (Email field, Confirmation step); First issue (Inbox placement, Reading on mobile). Add a separate Review branch with the question “Where do participants expect confirmation?”

## What to verify

Check for four first-level branches. "Confirmation step" should belong under "Signup". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Customer journey map",
  "content": "Customer journey map\n- Discovery\n  - Article footer\n  - Referral page\n- Signup\n  - Email field\n  - Confirmation step\n- First issue\n  - Inbox placement\n  - Reading on mobile",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "left"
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
        "text": "Review\n  Where do participants expect confirmation?"
      }
    }
  ]
}
```

Next → [Research interview guide](research-interview-guide.md)
