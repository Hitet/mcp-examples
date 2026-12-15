# Hybrid event readiness flow

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

A community group is hosting a hybrid workshop. Rehearse remote participation before opening the room.

## Prompt

> Draw "Hybrid event readiness flow" in Hitet. Start at "Run audio check" and ask "Remote audience can hear?". Yes leads to "Start session". No leads to "Switch audio source" and then back to the decision. Add this review reminder beside the flow: Repeat the check from a participant device.

## What to verify

Follow both exits from "Remote audience can hear?". Only "Switch audio source" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Hybrid event readiness flow",
  "flowchart": {
    "direction": "LR",
    "nodes": [
      {
        "id": "begin",
        "label": "Run audio check",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Remote audience can hear?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Start session",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Switch audio source",
        "shape": "process"
      }
    ],
    "edges": [
      {
        "from": "begin",
        "to": "gate"
      },
      {
        "from": "gate",
        "to": "pass",
        "label": "Yes"
      },
      {
        "from": "gate",
        "to": "retry",
        "label": "No"
      },
      {
        "from": "retry",
        "to": "gate"
      }
    ]
  }
}
```

### 2. [`add_to_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#add_to_board)

```json
{
  "board_id": "BOARD_ID",
  "stickies": [
    {
      "text": "Repeat the check from a participant device.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [Conference planning map](conference-planning-map.md)
