---
type: SecurityPractice
title: "Review preload commitments before submission"
description: "Verify long-term HTTPS support across the domain and document removal implications before opting into preload."
tags: [tls, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.md"
    title: "OWASP — HTTP Strict Transport Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review preload commitments before submission

## When it applies

Preloaded transport policy can persist after server settings change.

## What to check

Verify long-term HTTPS support across the domain and document removal implications
before opting into preload.
