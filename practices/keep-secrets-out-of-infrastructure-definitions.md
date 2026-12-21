---
type: SecurityPractice
title: "Keep secrets out of infrastructure definitions"
description: "Inspect source and state storage for sensitive values and restrict access to any necessary secret-bearing state."
tags: [infrastructure, cloud, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.md"
    title: "OWASP — Infrastructure as Code Security Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep secrets out of infrastructure definitions

## When it applies

Templates and generated state can disclose credentials.

## What to check

Inspect source and state storage for sensitive values and restrict access to any
necessary secret-bearing state.
