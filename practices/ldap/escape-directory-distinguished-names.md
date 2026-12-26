---
type: SecurityPractice
title: "Escape directory distinguished names"
description: "Apply distinguished-name escaping to individual attribute values before assembling a name."
tags: [ldap, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LDAP Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Escape directory distinguished names

## When it applies

Directory names and query filters follow different grammars.

## What to check

Apply distinguished-name escaping to individual attribute values before assembling a
name.
