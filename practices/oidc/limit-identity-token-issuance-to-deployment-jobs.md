---
type: SecurityPractice
title: "Limit identity token issuance to deployment jobs"
description: "Review job-level identity token permission and verify ordinary build jobs cannot request deployment tokens."
tags: [oidc, cloud, cicd, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit identity token issuance to deployment jobs

## When it applies

Other pipeline jobs can otherwise request federated credentials.

## What to check

Review job-level identity token permission and verify ordinary build jobs cannot
request deployment tokens.
