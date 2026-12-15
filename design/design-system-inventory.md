# Design system inventory

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

A design team is revising a checkout form. Test comprehension with a keyboard and a small screen.

## Prompt

> Create a standalone Hitet mind map titled "Design system inventory". Use these branches: Inputs (Text field, Country selector); Feedback (Inline error, Success message); Navigation (Back action, Continue button). Add a separate Review branch with the question “Which components need visible focus examples?”

## What to verify

Check for four first-level branches. "Success message" should belong under "Feedback". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Design system inventory\n- Inputs\n  - Text field\n  - Country selector\n- Feedback\n  - Inline error\n  - Success message\n- Navigation\n  - Back action\n  - Continue button",
  "layout": "map"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which components need visible focus examples?"
}
```

**Next in this collection** · [Design critique worksheet](design-critique-worksheet.md)
