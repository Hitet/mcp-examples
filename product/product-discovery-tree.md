# Product discovery tree

[All examples](../README.md) / [Product management](README.md) · **Creates files**

A team is testing a shorter onboarding path. Decide whether a faster first session actually helps people return.

## Prompt

> Create a standalone Hitet mind map titled "Product discovery tree". Use these branches: First session (Connect a data source, Invite a teammate); Return visit (Reopen last project, Complete a second task); Friction (Expired invite, Missing sample data). Add a separate Review branch with the question “Which obstacle prevents a second visit?”

## What to verify

Check for four first-level branches. "Complete a second task" should belong under "Return visit". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Product discovery tree\n- First session\n  - Connect a data source\n  - Invite a teammate\n- Return visit\n  - Reopen last project\n  - Complete a second task\n- Friction\n  - Expired invite\n  - Missing sample data",
  "layout": "right"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which obstacle prevents a second visit?"
}
```

**Next in this collection** · [Product requirements document](product-requirements-document.md)
