# Help center structure

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

A support team is reducing repeat contacts about missing exports. Separate reproduction work from customer communication.

## Prompt

> Create a standalone Hitet mind map titled "Help center structure". Use these branches: Getting started (First export, Supported formats); Troubleshooting (Blank rows, Wrong date range); Escalation (Sample file, Expected output). Add a separate Review branch with the question “Can a reader distinguish missing data from a filter error?”

## What to verify

Check for four first-level branches. "Wrong date range" should belong under "Troubleshooting". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Help center structure\n- Getting started\n  - First export\n  - Supported formats\n- Troubleshooting\n  - Blank rows\n  - Wrong date range\n- Escalation\n  - Sample file\n  - Expected output",
  "layout": "map"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Can a reader distinguish missing data from a filter error?"
}
```

**Next in this collection** · [Support handoff template](support-handoff-template.md)
