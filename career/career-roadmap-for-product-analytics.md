# Career roadmap for product analytics

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Career roadmap for product analytics". Use these branches: Core skills (SQL joins, Cohort analysis); Portfolio (Retention case study, Experiment review); Interviews (Explain assumptions, Present trade-offs). Add a separate Review branch with the question “Which portfolio artifact demonstrates both SQL and communication?”

## What to verify

Check for four first-level branches. "Experiment review" should belong under "Portfolio". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Career roadmap for product analytics",
  "content": "Career roadmap for product analytics\n- Core skills\n  - SQL joins\n  - Cohort analysis\n- Portfolio\n  - Retention case study\n  - Experiment review\n- Interviews\n  - Explain assumptions\n  - Present trade-offs",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "down"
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
        "text": "Review\n  Which portfolio artifact demonstrates both SQL and communication?"
      }
    }
  ]
}
```

Next → [Interview preparation worksheet](interview-preparation-worksheet.md)
