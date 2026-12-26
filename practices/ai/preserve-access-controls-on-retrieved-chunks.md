---
type: SecurityPractice
title: "Preserve access controls on retrieved chunks"
description: "Propagate document permissions to every chunk and enforce them for the current caller before context assembly."
tags: [ai, rag, llm, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Preserve access controls on retrieved chunks

## When it applies

A private document can become public through its embeddings.

## What to check

Propagate document permissions to every chunk and enforce them for the current
caller before context assembly.
