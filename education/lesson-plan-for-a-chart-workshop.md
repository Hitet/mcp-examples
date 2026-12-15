# Lesson plan for a chart workshop

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

An instructor is planning a short course on interpreting charts. Build practice around mistakes learners actually make.

## Prompt

> Write a Hitet doc called "Lesson plan for a chart workshop". Goal: Teach students to spot misleading scales. Context: A truncated axis can exaggerate a small difference. Approach: Compare two charts made from identical values and ask learners to explain the difference. Out of scope: Advanced statistical inference. End with these two unchecked review items: Each learner identifies the baseline and writes one justified conclusion. Collect an exit ticket before revealing the model answer.

## What to verify

Confirm the document treats “Advanced statistical inference” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Lesson plan for a chart workshop",
  "markdown": "## Goal\nTeach students to spot misleading scales.\n\n## Context\nA truncated axis can exaggerate a small difference.\n\n## Approach\nCompare two charts made from identical values and ask learners to explain the difference.\n\n## Out of scope\nAdvanced statistical inference"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] Each learner identifies the baseline and writes one justified conclusion.\n- [ ] Collect an exit ticket before revealing the model answer."
}
```

**Next in this collection** · [Assignment tracker](assignment-tracker.md)
