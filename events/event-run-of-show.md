# Event run of show

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

A community group is hosting a hybrid workshop. Rehearse remote participation before opening the room.

## Prompt

> Write a Hitet doc called "Event run of show". Goal: Coordinate the first 15 minutes of a hybrid session. Context: People joining online need the same instructions as people in the room. Approach: Open captions at minute zero, introduce the host at minute two and start the exercise at minute five. Out of scope: Recording attendee discussions. End with these two unchecked review items: A remote participant can hear the host and locate the exercise link. Keep an offline copy of the agenda with the host.

## What to verify

Confirm the document treats “Recording attendee discussions” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Event run of show",
  "markdown": "## Goal\nCoordinate the first 15 minutes of a hybrid session.\n\n## Context\nPeople joining online need the same instructions as people in the room.\n\n## Approach\nOpen captions at minute zero, introduce the host at minute two and start the exercise at minute five.\n\n## Out of scope\nRecording attendee discussions"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] A remote participant can hear the host and locate the exercise link.\n- [ ] Keep an offline copy of the agenda with the host."
}
```

**Next in this collection** · [Event logistics board](event-logistics-board.md)
