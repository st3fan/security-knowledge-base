---
type: SecurityPractice
title: "Run containers as an unprivileged user"
description: "Inspect the image user and deployment overrides."
tags: [docker, infrastructure, kubernetes, nodejs]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NodeJS_Docker_Cheat_Sheet.md"
    title: "OWASP — Node.js Docker Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Run containers as an unprivileged user

## When it applies

Default root execution amplifies a process compromise.

## What to check

Inspect the image user and deployment overrides. Verify effective runtime identity
is non-root.
