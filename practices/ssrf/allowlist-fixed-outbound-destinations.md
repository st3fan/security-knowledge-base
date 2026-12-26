---
type: SecurityPractice
title: "Allowlist fixed outbound destinations"
description: "For known integrations compare parsed destinations with an explicit list of approved addresses or domains before connecting."
tags: [ssrf, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Server-Side Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Allowlist fixed outbound destinations

## When it applies

An external input can redirect a backend client to an unintended service.

## What to check

For known integrations compare parsed destinations with an explicit list of approved
addresses or domains before connecting.
