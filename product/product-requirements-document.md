# Product requirements document

[All examples](../README.md) / [Product management](README.md) · **Creates files**

A team is testing a shorter onboarding path. Decide whether a faster first session actually helps people return.

## Prompt

> Write a Hitet doc called "Product requirements document". Goal: Help new editors publish a first page without a tutorial. Context: A blank editor hides the first useful action. Approach: Offer an editable sample and a blank starting point. Out of scope: Changing the billing funnel. End with these two unchecked review items: A new account can publish and remove a sample without touching another project. Compare first publication and seven-day return rates separately.

## What to verify

Confirm the document treats “Changing the billing funnel” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Product requirements document",
  "markdown": "## Goal\nHelp new editors publish a first page without a tutorial.\n\n## Context\nA blank editor hides the first useful action.\n\n## Approach\nOffer an editable sample and a blank starting point.\n\n## Out of scope\nChanging the billing funnel"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] A new account can publish and remove a sample without touching another project.\n- [ ] Compare first publication and seven-day return rates separately."
}
```

**Next in this collection** · [Sprint planning board](sprint-planning-board.md)
