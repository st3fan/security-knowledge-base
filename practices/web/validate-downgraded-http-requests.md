---
type: SecurityPractice
title: "Validate downgraded HTTP requests"
description: "Check the proxy validates pseudo-headers, field characters and body length before serializing HTTP/1.1."
tags: [web, networking, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md"
    title: "OWASP — HTTP Request Smuggling Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate downgraded HTTP requests

## When it applies

Translation can create invalid downstream header or length semantics.

## What to check

Check the proxy validates pseudo-headers, field characters and body length before
serializing HTTP/1.1.
