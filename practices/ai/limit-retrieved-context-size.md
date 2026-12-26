---
type: SecurityPractice
title: "Limit retrieved context size"
description: "Check per-document and total retrieval budgets before constructing the model request."
tags: [ai, rag, llm, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit retrieved context size

## When it applies

One source can crowd trusted instructions out of the context window.

## What to check

Check per-document and total retrieval budgets before constructing the model
request.
