---
type: SecurityPractice
title: "Encrypt cluster secrets at rest"
description: "Inspect encryption configuration and verify stored records were rewritten under the active provider."
tags: [kubernetes, infrastructure, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Encrypt cluster secrets at rest

## When it applies

Encoded secret objects remain readable in datastore backups.

## What to check

Inspect encryption configuration and verify stored records were rewritten under the
active provider.
