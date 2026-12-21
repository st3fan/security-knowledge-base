---
type: SecurityPractice
title: "Verify document provenance before indexing"
description: "Check ingestion authenticates the source and verifies integrity before accepting updated documents."
tags: [ai, rag, llm, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify document provenance before indexing

## When it applies

A poisoned source can influence future answers.

## What to check

Check ingestion authenticates the source and verifies integrity before accepting
updated documents.
