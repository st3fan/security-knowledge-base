---
type: SecurityPractice
title: "Isolate user-authored templates"
description: "Where custom templates are required use a restricted engine in an isolated environment with minimal resource access."
tags: [injection, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Template_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — Server-Side Template Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate user-authored templates

## When it applies

Template authors may obtain the renderer’s underlying privileges.

## What to check

Where custom templates are required use a restricted engine in an isolated
environment with minimal resource access.
