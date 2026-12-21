---
type: SecurityPractice
title: "Correlate cloud role use with build runs"
description: "Match provider exchange and access logs to a specific workflow run and check alerts for unexpected principals."
tags: [oidc, cicd, cloud, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Correlate cloud role use with build runs

## When it applies

Token exchanges can obscure which pipeline received a role.

## What to check

Match provider exchange and access logs to a specific workflow run and check alerts
for unexpected principals.
