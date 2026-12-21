---
type: SecurityPractice
title: "Restrict cluster state store access"
description: "Check network restrictions and authenticated connections limit datastore access to approved control plane clients."
tags: [kubernetes, infrastructure, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict cluster state store access

## When it applies

Direct access to cluster state bypasses API policy.

## What to check

Check network restrictions and authenticated connections limit datastore access to
approved control plane clients.
