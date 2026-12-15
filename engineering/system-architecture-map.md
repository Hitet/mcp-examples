# System architecture map

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

A reporting service is switching to a new data store. Keep the release reversible until output matches.

## Prompt

> Create a standalone Hitet mind map titled "System architecture map". Use these branches: Query layer (Filters, Pagination); Storage (Current database, Shadow replica); Observability (Mismatch counts, Tail latency). Add a separate Review branch with the question “Which boundary owns normalization of dates?”

## What to verify

Check for four first-level branches. "Shadow replica" should belong under "Storage". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "System architecture map\n- Query layer\n  - Filters\n  - Pagination\n- Storage\n  - Current database\n  - Shadow replica\n- Observability\n  - Mismatch counts\n  - Tail latency",
  "layout": "map"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which boundary owns normalization of dates?"
}
```

**Next in this collection** · [Architecture decision record](architecture-decision-record.md)
