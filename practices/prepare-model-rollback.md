---
type: SecurityPractice
title: "Prepare model rollback"
description: "Test that operators can withdraw an affected version and restore a known trusted artifact."
tags: [ai, machine-learning, incident-response]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prepare model rollback

## When it applies

A compromised model may remain active during investigation.

## What to check

Test that operators can withdraw an affected version and restore a known trusted
artifact.
