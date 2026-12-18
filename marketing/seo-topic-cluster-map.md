# SEO topic cluster map

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "SEO topic cluster map". Use these branches: Buying guide (Evaluation criteria, Comparison table); Implementation (Setup checklist, Migration guide); Troubleshooting (Common mistakes, Support questions). Add a separate Review branch with the question “Which topic answers a distinct search intent?”

## What to verify

Check for four first-level branches. "Migration guide" should belong under "Implementation". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "SEO topic cluster map",
  "content": "SEO topic cluster map\n- Buying guide\n  - Evaluation criteria\n  - Comparison table\n- Implementation\n  - Setup checklist\n  - Migration guide\n- Troubleshooting\n  - Common mistakes\n  - Support questions",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "right"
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
        "text": "Review\n  Which topic answers a distinct search intent?"
      }
    }
  ]
}
```

Next → [Content brief for a comparison page](content-brief-for-a-comparison-page.md)
