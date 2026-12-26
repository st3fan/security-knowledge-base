---
type: SecurityPractice
title: "Trace answers to authorized evidence"
description: "Validate citations against retrieved document identifiers and the caller’s current access."
tags: [ai, rag, llm]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Trace answers to authorized evidence

## When it applies

A model may invent references or expose inaccessible sources.

## What to check

Validate citations against retrieved document identifiers and the caller’s current
access.
