---
type: SecurityPractice
title: "Authorize internal forwards"
description: "Verify the authenticated caller may access the final handler before forwarding."
tags: [web, input-validation, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md"
    title: "OWASP — Unvalidated Redirects and Forwards Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize internal forwards

## When it applies

An internal forward can skip access controls on its target.

## What to check

Verify the authenticated caller may access the final handler before forwarding.
