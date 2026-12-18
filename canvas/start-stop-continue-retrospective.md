# Start stop continue retrospective

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Creates files**

## Prompt

> Create a retrospective board with three labeled columns and one sample behavior each. Keep the notes anonymous.

## What to verify

Ask the group to choose one behavior to test next week. A note describes an action, not a person.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Sprint retrospective",
  "operations": [
    {
      "op": "add",
      "type": "text",
      "props": {
        "text": "Start",
        "x": 0,
        "y": 0
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "x": 0,
        "y": 90,
        "text": "Pair on tricky reviews"
      }
    },
    {
      "op": "add",
      "type": "text",
      "props": {
        "text": "Stop",
        "x": 300,
        "y": 0
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "x": 300,
        "y": 90,
        "text": "Schedule status-only meetings"
      }
    },
    {
      "op": "add",
      "type": "text",
      "props": {
        "text": "Continue",
        "x": 600,
        "y": 0
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "x": 600,
        "y": 90,
        "text": "Demo unfinished work"
      }
    }
  ]
}
```

Next → [Connect a new step to an existing diagram](connect-a-new-step-to-an-existing-diagram.md)
