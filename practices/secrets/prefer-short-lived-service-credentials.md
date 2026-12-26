---
type: SecurityPractice
title: "Prefer short-lived service credentials"
description: "Check whether credentials are issued on demand with a lifetime matched to the task."
tags: [secrets, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md"
    title: "OWASP — Serverless / FaaS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prefer short-lived service credentials

## When it applies

Persistent credentials remain usable after a workload exits.

## What to check

Check whether credentials are issued on demand with a lifetime matched to the task.
