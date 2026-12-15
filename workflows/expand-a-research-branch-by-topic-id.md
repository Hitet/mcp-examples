# Expand a research branch by topic ID

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the research map. Locate Mobile under Signup, then add Keyboard and Autofill beneath that exact topic.

## What to verify

When Mobile occurs twice, verify the parent in the outline. Replace TOPIC_ID with the selected node ID.

## MCP arguments

Replace `MINDMAP_ID`, `TOPIC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "MINDMAP_ID"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "under": "TOPIC_ID",
  "outline": "- Keyboard\n- Autofill"
}
```

**Next in this collection** · [Move a task without losing assignments](move-a-task-without-losing-assignments.md)
