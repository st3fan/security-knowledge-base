---
type: SecurityPractice
title: "Restrict AI assistants in build jobs"
description: "Check who may invoke the assistant and ensure untrusted content cannot trigger privileged tool use."
tags: [github-actions, cicd, agents]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict AI assistants in build jobs

## When it applies

Untrusted pull request text can steer an assistant with build credentials.

## What to check

Check who may invoke the assistant and ensure untrusted content cannot trigger
privileged tool use.
