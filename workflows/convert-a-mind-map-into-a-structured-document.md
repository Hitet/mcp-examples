# Convert a mind map into a structured document

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read my course map and turn first-level topics into Markdown headings with child topics as bullets. Create a separate doc and keep the source intact.

## What to verify

Compare heading and branch counts. In this sample, the map has Reading and Practice branches.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "MINDMAP_ID"
}
```

### 2. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Course outline",
  "markdown": "## Reading\n- Units\n- Legends\n\n## Practice\n- Compare two charts\n- Explain the difference"
}
```

**Next in this collection** · [Summarize a Kanban board for a weekly update](summarize-a-kanban-board-for-a-weekly-update.md)
