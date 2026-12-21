---
type: SecurityPractice
title: "Restrict federation return destinations"
description: "Validate return targets against trusted destinations before redirecting the authenticated browser."
tags: [saml, authentication, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SAML_Security_Cheat_Sheet.md"
    title: "OWASP — SAML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict federation return destinations

## When it applies

Relay state can carry an unintended external redirect.

## What to check

Validate return targets against trusted destinations before redirecting the
authenticated browser.
