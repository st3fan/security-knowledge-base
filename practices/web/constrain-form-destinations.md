---
type: SecurityPractice
title: "Constrain form destinations"
description: "Check `form-action` explicitly restricts submissions to approved destinations."
tags: [web, csp]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Content_Security_Policy_Cheat_Sheet.md"
    title: "OWASP — Content Security Policy Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Constrain form destinations

## When it applies

Injected form targets can redirect sensitive submissions.

## What to check

Check `form-action` explicitly restricts submissions to approved destinations.
