---
type: SecurityPractice
title: "Rehearse document quarantine"
description: "Trace an affected document through chunks, embeddings and caches and verify responders can withdraw it from retrieval."
tags: [rag, ai, incident-response]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Rehearse document quarantine

## When it applies

An unsafe source can continue influencing answers through derived copies.

## What to check

Trace an affected document through chunks, embeddings and caches and verify
responders can withdraw it from retrieval.
