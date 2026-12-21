---
type: SecurityPractice
title: "Require short-lived build credentials"
description: "Trace issuance and expiry for each job credential and verify the lease matches the job’s required access period."
tags: [cicd, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CI_CD_Security_Cheat_Sheet.md"
    title: "OWASP — CI/CD Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require short-lived build credentials

## When it applies

A leaked deployment key can remain usable long after a job completes.

## What to check

Trace issuance and expiry for each job credential and verify the lease matches the
job’s required access period.
