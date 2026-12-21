---
type: SecurityPractice
title: "Validate federated issuer and audience"
description: "Check the provider trust rule matches the exact issuer and intended token audience alongside workload restrictions."
tags: [oidc, cloud, cicd, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate federated issuer and audience

## When it applies

Many external workloads may share a token issuer.

## What to check

Check the provider trust rule matches the exact issuer and intended token audience
alongside workload restrictions.
