---
type: SecurityPractice
title: "Mask sensitive values created during a job"
description: "Register each sensitive representation before any step can log it."
tags: [github-actions, secrets, logging]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Mask sensitive values created during a job

## When it applies

A newly issued token, signed JWT or encoded credential can escape the mask for the
original secret.

## What to check

Trace each sensitive value from creation to first use. Check for `::add-mask::` or
equivalent secret registration before output, including for Base64 and URL-encoded
forms.
