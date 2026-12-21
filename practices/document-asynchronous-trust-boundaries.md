---
type: SecurityPractice
title: "Document asynchronous trust boundaries"
description: "Record each producer, broker and consumer with authentication and data flows."
tags: [microservices, threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Microservices_based_Security_Arch_Doc_Cheat_Sheet.md"
    title: "OWASP — Microservices based Security Arch Doc Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Document asynchronous trust boundaries

## When it applies

A queued message may cross principals without a visible API call.

## What to check

Record each producer, broker and consumer with authentication and data flows.
Compare with deployed permissions.
