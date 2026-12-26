---
type: SecurityPractice
title: "Limit directory bind privileges"
description: "Check the application binds under a dedicated identity with access only to required entries and attributes."
tags: [ldap, injection, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LDAP Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit directory bind privileges

## When it applies

Broad directory credentials amplify a faulty query.

## What to check

Check the application binds under a dedicated identity with access only to required
entries and attributes.
