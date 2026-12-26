---
type: SecurityPractice
title: "Use HTTPS across the entire site"
description: "Check redirects and all embedded resources, scripts and form targets for consistent HTTPS use."
tags: [tls, transport-security, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Service_Security_Cheat_Sheet.md"
    title: "OWASP — Web Service Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use HTTPS across the entire site

## When it applies

Insecure subresources can undermine an otherwise protected page.

## What to check

Check redirects and all embedded resources, scripts and form targets for consistent
HTTPS use.
