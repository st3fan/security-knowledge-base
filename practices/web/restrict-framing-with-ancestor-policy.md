---
type: SecurityPractice
title: "Restrict framing with ancestor policy"
description: "Send an enforced CSP `frame-ancestors` directive on HTML responses."
tags: [web, csp]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Clickjacking_Defense_Cheat_Sheet.md"
    title: "OWASP — Clickjacking Defense Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Content_Security_Policy_Cheat_Sheet.md"
    title: "OWASP — Content Security Policy Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Headers_Cheat_Sheet.md"
    title: "OWASP — HTTP Security Response Headers Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XS_Leaks_Cheat_Sheet.md"
    title: "OWASP — Cross-site leaks Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict framing with ancestor policy

## When it applies

An external page can overlay controls on a sensitive interface.

## What to check

Send an enforced CSP `frame-ancestors` directive on HTML responses. Deny all framing
unless named ancestors are required.
