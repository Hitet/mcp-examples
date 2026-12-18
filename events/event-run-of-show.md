# Event run of show

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Event run of show". Goal: Coordinate the first 15 minutes of a hybrid session. Context: People joining online need the same instructions as people in the room. Approach: Open captions at minute zero, introduce the host at minute two and start the exercise at minute five. Out of scope: Recording attendee discussions. End with these two unchecked review items: A remote participant can hear the host and locate the exercise link. Keep an offline copy of the agenda with the host.

## What to verify

Confirm the document treats “Recording attendee discussions” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Event run of show",
  "content": "## Goal\nCoordinate the first 15 minutes of a hybrid session.\n\n## Context\nPeople joining online need the same instructions as people in the room.\n\n## Approach\nOpen captions at minute zero, introduce the host at minute two and start the exercise at minute five.\n\n## Out of scope\nRecording attendee discussions"
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "DOC_ID",
  "operations": [
    {
      "op": "add",
      "type": "markdown",
      "props": {
        "text": "## Review\n- [ ] A remote participant can hear the host and locate the exercise link.\n- [ ] Keep an offline copy of the agenda with the host."
      }
    }
  ]
}
```

Next → [Event logistics board](event-logistics-board.md)
