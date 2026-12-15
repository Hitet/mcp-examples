# Start stop continue retrospective

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Creates files**

## Prompt

> Create a retrospective board with three labeled columns and one sample behavior each. Keep the notes anonymous.

## What to verify

Ask the group to choose one behavior to test next week. A note describes an action, not a person.

## MCP arguments

Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Sprint retrospective",
  "objects": [
    {
      "type": "text",
      "text": "Start",
      "x": 0,
      "y": 0
    },
    {
      "type": "sticky",
      "x": 0,
      "y": 90,
      "text": "Pair on tricky reviews"
    },
    {
      "type": "text",
      "text": "Stop",
      "x": 300,
      "y": 0
    },
    {
      "type": "sticky",
      "x": 300,
      "y": 90,
      "text": "Schedule status-only meetings"
    },
    {
      "type": "text",
      "text": "Continue",
      "x": 600,
      "y": 0
    },
    {
      "type": "sticky",
      "x": 600,
      "y": 90,
      "text": "Demo unfinished work"
    }
  ]
}
```

**Next in this collection** · [Connect a new step to an existing diagram](connect-a-new-step-to-an-existing-diagram.md)
