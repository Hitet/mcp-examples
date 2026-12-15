# SWOT analysis workshop

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Creates files**

## Prompt

> Create a Hitet SWOT canvas with four colored quadrants. Use an in-house editor, limited translation time, a partner newsletter and a competing launch as sample entries.

## What to verify

Strengths and weaknesses describe internal factors. Opportunities and threats describe the environment. Replace the four samples during the workshop.

## MCP arguments

Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "SWOT workshop",
  "objects": [
    {
      "type": "sticky",
      "text": "Strengths\nIn-house editor",
      "x": 0,
      "y": 0,
      "width": 260,
      "height": 180,
      "fill": "#bbf7d0"
    },
    {
      "type": "sticky",
      "text": "Weaknesses\nLimited translation time",
      "x": 300,
      "y": 0,
      "width": 260,
      "height": 180,
      "fill": "#fecaca"
    },
    {
      "type": "sticky",
      "text": "Opportunities\nPartner newsletter",
      "x": 0,
      "y": 220,
      "width": 260,
      "height": 180,
      "fill": "#bfdbfe"
    },
    {
      "type": "sticky",
      "text": "Threats\nCompeting launch",
      "x": 300,
      "y": 220,
      "width": 260,
      "height": 180,
      "fill": "#fde68a"
    }
  ]
}
```

**Next in this collection** · [Start stop continue retrospective](start-stop-continue-retrospective.md)
