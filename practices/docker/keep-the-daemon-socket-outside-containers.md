---
type: SecurityPractice
title: "Keep the daemon socket outside containers"
description: "Inspect mounts and API access."
tags: [docker, infrastructure, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep the daemon socket outside containers

## When it applies

Daemon control can grant authority over the host.

## What to check

Inspect mounts and API access. Reject container access to the engine socket
including read-only mounts.
