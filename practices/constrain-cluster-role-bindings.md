---
type: SecurityPractice
title: "Constrain cluster role bindings"
description: "Inspect effective verbs, namespaces and resource names for each service account."
tags: [kubernetes, infrastructure, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Constrain cluster role bindings

## When it applies

Wildcard privileges can extend to future resources.

## What to check

Inspect effective verbs, namespaces and resource names for each service account.
Remove unnecessary cluster-wide bindings.
