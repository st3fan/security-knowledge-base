---
type: SecurityPractice
title: "Validate assertion structure before processing"
description: "Use trusted local schemas and reject malformed or ambiguous assertions before reading identity fields."
tags: [saml, authentication, xml]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SAML_Security_Cheat_Sheet.md"
    title: "OWASP — SAML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate assertion structure before processing

## When it applies

Unexpected XML structure can change which identity assertion is selected.

## What to check

Use trusted local schemas and reject malformed or ambiguous assertions before
reading identity fields.
