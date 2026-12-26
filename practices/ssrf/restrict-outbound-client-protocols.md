---
type: SecurityPractice
title: "Restrict outbound client protocols"
description: "Allow only protocols required by the integration before handing a parsed URL to the client."
tags: [ssrf, networking, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Server-Side Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict outbound client protocols

## When it applies

A generic URL client can support local or privileged schemes.

## What to check

Allow only protocols required by the integration before handing a parsed URL to the
client.
