---
type: SecurityPractice
title: "Avoid fleet-wide shared secrets"
description: "Check enrollment issues independent credentials and permits revocation of one vehicle without affecting its peers."
tags: [automotive, embedded, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Avoid fleet-wide shared secrets

## When it applies

Compromise of one device can expose every vehicle using the same credential.

## What to check

Check enrollment issues independent credentials and permits revocation of one
vehicle without affecting its peers.
