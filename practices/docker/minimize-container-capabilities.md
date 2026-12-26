---
type: SecurityPractice
title: "Minimize container capabilities"
description: "Drop capabilities by default and justify each capability restored for the workload."
tags: [docker, infrastructure, kubernetes]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize container capabilities

## When it applies

A service may inherit unnecessary kernel privileges.

## What to check

Drop capabilities by default and justify each capability restored for the workload.
