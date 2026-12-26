---
type: SecurityPractice
title: "Bound issued cloud credential lifetime"
description: "Compare issued credential expiry with job duration and choose the shortest supported lifetime meeting operational needs."
tags: [oidc, cloud, cicd, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound issued cloud credential lifetime

## When it applies

Cloud access may continue after the job exits.

## What to check

Compare issued credential expiry with job duration and choose the shortest supported
lifetime meeting operational needs.
