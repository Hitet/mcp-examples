# SEO topic cluster map

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

A small editorial team is preparing a comparison guide. Review claims before scheduling distribution.

## Prompt

> Create a standalone Hitet mind map titled "SEO topic cluster map". Use these branches: Buying guide (Evaluation criteria, Comparison table); Implementation (Setup checklist, Migration guide); Troubleshooting (Common mistakes, Support questions). Add a separate Review branch with the question “Which topic answers a distinct search intent?”

## What to verify

Check for four first-level branches. "Migration guide" should belong under "Implementation". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "SEO topic cluster map\n- Buying guide\n  - Evaluation criteria\n  - Comparison table\n- Implementation\n  - Setup checklist\n  - Migration guide\n- Troubleshooting\n  - Common mistakes\n  - Support questions",
  "layout": "right"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which topic answers a distinct search intent?"
}
```

**Next in this collection** · [Content brief for a comparison page](content-brief-for-a-comparison-page.md)
