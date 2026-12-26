---
type: SecurityPractice
title: "Reject ambiguous HTTP message framing"
description: "Verify all HTTP/1.1 hops reject conflicting length or transfer framing rather than forwarding ambiguous input."
tags: [web, networking, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md"
    title: "OWASP — HTTP Request Smuggling Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject ambiguous HTTP message framing

## When it applies

Different parsers may disagree about the end of a request.

## What to check

Verify all HTTP/1.1 hops reject conflicting length or transfer framing rather than
forwarding ambiguous input.
