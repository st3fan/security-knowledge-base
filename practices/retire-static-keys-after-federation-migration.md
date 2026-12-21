---
type: SecurityPractice
title: "Retire static keys after federation migration"
description: "After verifying federated access, revoke replaced credentials at the provider and remove copies from pipeline storage."
tags: [oidc, cicd, cloud, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Retire static keys after federation migration

## When it applies

An old access key can bypass newly restricted identity trust.

## What to check

After verifying federated access, revoke replaced credentials at the provider and
remove copies from pipeline storage.
