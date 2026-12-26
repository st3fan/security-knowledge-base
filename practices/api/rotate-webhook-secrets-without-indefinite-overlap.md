---
type: SecurityPractice
title: "Rotate webhook secrets without indefinite overlap"
description: "Check the transition window and verify the verifier stops accepting the previous secret at its end."
tags: [api, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Webhook_Security_Cheat_Sheet.md"
    title: "OWASP — Webhook Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Rotate webhook secrets without indefinite overlap

## When it applies

A retired signing secret may remain accepted.

## What to check

Check the transition window and verify the verifier stops accepting the previous
secret at its end.
