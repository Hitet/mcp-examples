# Customer journey map

[All examples](../README.md) / [User research](README.md) · **Creates files**

Investigate why readers abandon a newsletter signup. Keep participant identities out of shared notes.

## Prompt

> Create a standalone Hitet mind map titled "Customer journey map". Use these branches: Discovery (Article footer, Referral page); Signup (Email field, Confirmation step); First issue (Inbox placement, Reading on mobile). Add a separate Review branch with the question “Where do participants expect confirmation?”

## What to verify

Check for four first-level branches. "Confirmation step" should belong under "Signup". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Customer journey map\n- Discovery\n  - Article footer\n  - Referral page\n- Signup\n  - Email field\n  - Confirmation step\n- First issue\n  - Inbox placement\n  - Reading on mobile",
  "layout": "left"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Where do participants expect confirmation?"
}
```

**Next in this collection** · [Research interview guide](research-interview-guide.md)
