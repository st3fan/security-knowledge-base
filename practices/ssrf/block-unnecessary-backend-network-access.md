---
type: SecurityPractice
title: "Block unnecessary backend network access"
description: "Test egress rules prevent fetch workers from reaching internal management and instance metadata services."
tags: [ssrf, networking, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Server-Side Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Block unnecessary backend network access

## When it applies

Application URL checks alone cannot enforce network isolation.

## What to check

Test egress rules prevent fetch workers from reaching internal management and
instance metadata services.
