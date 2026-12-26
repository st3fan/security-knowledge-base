---
type: SecurityPractice
title: "Disable unnecessary SSH tunnels"
description: "Review port and display forwarding settings for each access class and test disallowed forwarding is denied."
tags: [ssh, infrastructure, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SSH_Security_Cheat_Sheet.md"
    title: "OWASP — SSH Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Disable unnecessary SSH tunnels

## When it applies

Forwarding can bridge networks beyond a user’s shell permissions.

## What to check

Review port and display forwarding settings for each access class and test
disallowed forwarding is denied.
