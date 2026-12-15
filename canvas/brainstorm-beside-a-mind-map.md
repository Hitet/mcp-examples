# Brainstorm beside a mind map

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Creates files**

## Prompt

> Draw a workshop map on a whiteboard with People and Process branches. Put two open questions beside it on sticky notes.

## What to verify

The map and notes belong to the same whiteboard. To use topic IDs later, create a standalone mind map instead.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Workshop prompts",
  "mindmap": "Launch review\n- People\n  - Facilitator\n- Process\n  - Handoff"
}
```

### 2. [`add_to_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#add_to_board)

```json
{
  "board_id": "BOARD_ID",
  "stickies": [
    {
      "color": "pink",
      "text": "Who covers absences?"
    },
    {
      "color": "green",
      "text": "Where does work wait?"
    }
  ]
}
```

**Next in this collection** · [SWOT analysis workshop](swot-analysis-workshop.md)
