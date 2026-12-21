---
type: SecurityPractice
title: "Automate certificate renewal"
description: "Check renewal schedules, deployment to all listeners and alerts for approaching expiration."
tags: [tls, transport-security]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Automate certificate renewal

## When it applies

Expired certificates disrupt clients and encourage manual overrides.

## What to check

Check renewal schedules, deployment to all listeners and alerts for approaching
expiration.
