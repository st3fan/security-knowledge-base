---
type: SecurityPractice
title: "Restrict SSH agent forwarding"
description: "Check forwarding is off unless explicitly required for a trusted destination and scope exceptions narrowly."
tags: [ssh, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SSH_Security_Cheat_Sheet.md"
    title: "OWASP — SSH Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict SSH agent forwarding

## When it applies

A remote process may use a forwarded signing agent.

## What to check

Check forwarding is off unless explicitly required for a trusted destination and
scope exceptions narrowly.
