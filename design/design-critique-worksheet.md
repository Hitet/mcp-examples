# Design critique worksheet

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Design critique worksheet". Goal: Check whether someone can recover from an address error. Context: A generic message leaves the incorrect field unclear. Approach: Pair an error summary with field-level guidance and preserve entered values. Out of scope: Redesigning payment methods. End with these two unchecked review items: A keyboard user can reach the field, fix it and continue without retyping other values. Record device and input method with each observation.

## What to verify

Confirm the document treats “Redesigning payment methods” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Design critique worksheet",
  "content": "## Goal\nCheck whether someone can recover from an address error.\n\n## Context\nA generic message leaves the incorrect field unclear.\n\n## Approach\nPair an error summary with field-level guidance and preserve entered values.\n\n## Out of scope\nRedesigning payment methods"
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
        "text": "## Review\n- [ ] A keyboard user can reach the field, fix it and continue without retyping other values.\n- [ ] Record device and input method with each observation."
      }
    }
  ]
}
```

Next → [Accessibility review board](accessibility-review-board.md)
