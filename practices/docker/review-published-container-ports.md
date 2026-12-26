---
type: SecurityPractice
title: "Review published container ports"
description: "Check host interface bindings and effective forwarding rules from the intended network zones."
tags: [docker, infrastructure, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review published container ports

## When it applies

Publishing a container port may expose it beyond intended interfaces.

## What to check

Check host interface bindings and effective forwarding rules from the intended
network zones.
