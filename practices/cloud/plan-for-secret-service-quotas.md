---
type: SecurityPractice
title: "Plan for secret service quotas"
description: "Compare peak retrieval demand with service quotas and exercise throttled startup behavior."
tags: [cloud, secrets, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cloud_Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Cloud Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Plan for secret service quotas

## When it applies

Startup bursts may exhaust the retrieval API.

## What to check

Compare peak retrieval demand with service quotas and exercise throttled startup
behavior.
