# Study plan mind map

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

An instructor is planning a short course on interpreting charts. Build practice around mistakes learners actually make.

## Prompt

> Create a standalone Hitet mind map titled "Study plan mind map". Use these branches: Reading charts (Axes and units, Legends); Comparing values (Absolute difference, Relative change); Explaining results (One-sentence summary, Limits of the data). Add a separate Review branch with the question “Which task shows understanding beyond naming chart types?”

## What to verify

Check for four first-level branches. "Relative change" should belong under "Comparing values". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Study plan mind map\n- Reading charts\n  - Axes and units\n  - Legends\n- Comparing values\n  - Absolute difference\n  - Relative change\n- Explaining results\n  - One-sentence summary\n  - Limits of the data",
  "layout": "down"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which task shows understanding beyond naming chart types?"
}
```

**Next in this collection** · [Lesson plan for a chart workshop](lesson-plan-for-a-chart-workshop.md)
