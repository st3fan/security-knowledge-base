---
type: SecurityPractice
title: "Restrict token forwarding to intended recipients"
description: "Verify the receiving service is an intended audience."
tags: [authentication, microservices, oauth]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Patterns_Cheat_Sheet.md"
    title: "OWASP — Authentication Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.md"
    title: "OWASP — Identity Propagation Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Microservices_Security_Cheat_Sheet.md"
    title: "OWASP — Microservices Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict token forwarding to intended recipients

## When it applies

A token accepted at ingress may grant inappropriate access downstream.

## What to check

Verify the receiving service is an intended audience. Exchange the token when the
next service needs different scope.
