# Design system inventory

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Design system inventory". Use these branches: Inputs (Text field, Country selector); Feedback (Inline error, Success message); Navigation (Back action, Continue button). Add a separate Review branch with the question “Which components need visible focus examples?”

## What to verify

Check for four first-level branches. "Success message" should belong under "Feedback". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Design system inventory",
  "content": "Design system inventory\n- Inputs\n  - Text field\n  - Country selector\n- Feedback\n  - Inline error\n  - Success message\n- Navigation\n  - Back action\n  - Continue button",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "map"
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
        "text": "Review\n  Which components need visible focus examples?"
      }
    }
  ]
}
```

Next → [Design critique worksheet](design-critique-worksheet.md)
