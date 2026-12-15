# Design critique worksheet

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

A design team is revising a checkout form. Test comprehension with a keyboard and a small screen.

## Prompt

> Write a Hitet doc called "Design critique worksheet". Goal: Check whether someone can recover from an address error. Context: A generic message leaves the incorrect field unclear. Approach: Pair an error summary with field-level guidance and preserve entered values. Out of scope: Redesigning payment methods. End with these two unchecked review items: A keyboard user can reach the field, fix it and continue without retyping other values. Record device and input method with each observation.

## What to verify

Confirm the document treats “Redesigning payment methods” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Design critique worksheet",
  "markdown": "## Goal\nCheck whether someone can recover from an address error.\n\n## Context\nA generic message leaves the incorrect field unclear.\n\n## Approach\nPair an error summary with field-level guidance and preserve entered values.\n\n## Out of scope\nRedesigning payment methods"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] A keyboard user can reach the field, fix it and continue without retyping other values.\n- [ ] Record device and input method with each observation."
}
```

**Next in this collection** · [Accessibility review board](accessibility-review-board.md)
