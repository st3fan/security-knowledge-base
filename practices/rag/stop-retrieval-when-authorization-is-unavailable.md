---
type: SecurityPractice
title: "Stop retrieval when authorization is unavailable"
description: "Simulate missing policy data and verify unauthorized retrieval stops before any document reaches the prompt."
tags: [rag, ai, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Stop retrieval when authorization is unavailable

## When it applies

An access service outage may leave restricted chunks in model input.

## What to check

Simulate missing policy data and verify unauthorized retrieval stops before any
document reaches the prompt.
