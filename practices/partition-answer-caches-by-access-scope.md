---
type: SecurityPractice
title: "Partition answer caches by access scope"
description: "Check cache keys reflect tenant and permission scope and invalidate entries when rights change."
tags: [ai, rag, llm, multi-tenancy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Partition answer caches by access scope

## When it applies

Similar questions from different users may have different authorized answers.

## What to check

Check cache keys reflect tenant and permission scope and invalidate entries when
rights change.
