---
type: SecurityPractice
title: "Verify remote host identity before login"
description: "Provision trusted host keys or authorities independently."
tags: [ssh, infrastructure, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SSH_Security_Cheat_Sheet.md"
    title: "OWASP — SSH Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify remote host identity before login

## When it applies

An unverified first connection may disclose access to an unintended host.

## What to check

Provision trusted host keys or authorities independently. Verify unknown or changed
host identities cause a controlled failure.
