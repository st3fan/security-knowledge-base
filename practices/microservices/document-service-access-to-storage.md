---
type: SecurityPractice
title: "Document service access to storage"
description: "Record which service reads or changes each store and compare declared access with effective grants."
tags: [microservices, threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Microservices_based_Security_Arch_Doc_Cheat_Sheet.md"
    title: "OWASP — Microservices based Security Arch Doc Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Document service access to storage

## When it applies

Broad data permissions can go unnoticed on service diagrams.

## What to check

Record which service reads or changes each store and compare declared access with
effective grants.
