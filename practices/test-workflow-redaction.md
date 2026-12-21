---
type: SecurityPractice
title: "Test secret redaction on failure paths"
description: "Inspect successful and failed runs for exposed credentials."
tags: [github-actions, secrets, logging, error-handling]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Test secret redaction on failure paths

## When it applies

Tools may include sensitive inputs in diagnostics that never appear on a successful
run.

## What to check

Exercise both accepted and rejected inputs with a harmless test credential. Inspect
standard output and standard error in the run logs. Verify the test value and its
sensitive derivatives are absent or masked.
