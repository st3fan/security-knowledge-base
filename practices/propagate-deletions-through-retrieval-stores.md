---
type: SecurityPractice
title: "Propagate deletions through retrieval stores"
description: "Delete a test document and verify related chunks, embeddings and cached answers cease to be retrievable."
tags: [ai, rag, llm, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Propagate deletions through retrieval stores

## When it applies

Deleted content can persist in indexes and caches.

## What to check

Delete a test document and verify related chunks, embeddings and cached answers
cease to be retrievable.
