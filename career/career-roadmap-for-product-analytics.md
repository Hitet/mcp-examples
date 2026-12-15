# Career roadmap for product analytics

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

A job seeker is moving into product analytics. Keep employer requirements separate from personal preferences.

## Prompt

> Create a standalone Hitet mind map titled "Career roadmap for product analytics". Use these branches: Core skills (SQL joins, Cohort analysis); Portfolio (Retention case study, Experiment review); Interviews (Explain assumptions, Present trade-offs). Add a separate Review branch with the question “Which portfolio artifact demonstrates both SQL and communication?”

## What to verify

Check for four first-level branches. "Experiment review" should belong under "Portfolio". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Career roadmap for product analytics\n- Core skills\n  - SQL joins\n  - Cohort analysis\n- Portfolio\n  - Retention case study\n  - Experiment review\n- Interviews\n  - Explain assumptions\n  - Present trade-offs",
  "layout": "down"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which portfolio artifact demonstrates both SQL and communication?"
}
```

**Next in this collection** · [Interview preparation worksheet](interview-preparation-worksheet.md)
