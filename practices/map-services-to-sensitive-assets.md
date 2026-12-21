---
type: SecurityPractice
title: "Map services to sensitive assets"
description: "Inventory application and infrastructure services, stores and queues with the data handled by each."
tags: [microservices, threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Microservices_based_Security_Arch_Doc_Cheat_Sheet.md"
    title: "OWASP — Microservices based Security Arch Doc Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Map services to sensitive assets

## When it applies

An architecture diagram may omit where confidential data resides.

## What to check

Inventory application and infrastructure services, stores and queues with the data
handled by each.
