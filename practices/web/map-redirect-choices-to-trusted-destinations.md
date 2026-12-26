---
type: SecurityPractice
title: "Map redirect choices to trusted destinations"
description: "Prefer server-side destination identifiers."
tags: [web, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md"
    title: "OWASP — Unvalidated Redirects and Forwards Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Map redirect choices to trusted destinations

## When it applies

An arbitrary destination can use a trusted application as a misleading redirect.

## What to check

Prefer server-side destination identifiers. Where URLs are necessary parse and
allowlist exact supported destinations.
