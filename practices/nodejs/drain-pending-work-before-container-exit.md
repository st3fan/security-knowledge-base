---
type: SecurityPractice
title: "Drain pending work before container exit"
description: "Check the shutdown handler stops accepting new requests and closes active resources within the grace period."
tags: [nodejs, docker]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NodeJS_Docker_Cheat_Sheet.md"
    title: "OWASP — Node.js Docker Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Drain pending work before container exit

## When it applies

Immediate shutdown can interrupt transactions.

## What to check

Check the shutdown handler stops accepting new requests and closes active resources
within the grace period.
