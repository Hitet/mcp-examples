# Brainstorm beside a mind map

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Creates files**

## Prompt

> Draw a workshop map on a whiteboard with People and Process branches. Put two open questions beside it on sticky notes.

## What to verify

The map and notes belong to the same whiteboard. To use topic IDs later, create a standalone mind map instead.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Workshop prompts",
  "operations": [
    {
      "op": "add",
      "type": "outline",
      "props": {
        "text": "Launch review\n  People\n    Facilitator\n  Process\n    Handoff"
      }
    }
  ]
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "BOARD_ID",
  "operations": [
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Who covers absences?",
        "tone": "pink"
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Where does work wait?",
        "tone": "green"
      }
    }
  ]
}
```

Next → [SWOT analysis workshop](swot-analysis-workshop.md)
