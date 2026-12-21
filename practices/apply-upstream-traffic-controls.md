---
type: SecurityPractice
title: "Apply upstream traffic controls"
description: "Check how traffic is filtered before reaching constrained infrastructure and verify the escalation path."
tags: [resource-limits, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Denial_of_Service_Cheat_Sheet.md"
    title: "OWASP — Denial of Service Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Apply upstream traffic controls

## When it applies

Application limits cannot help after the access link saturates.

## What to check

Check how traffic is filtered before reaching constrained infrastructure and verify
the escalation path.
