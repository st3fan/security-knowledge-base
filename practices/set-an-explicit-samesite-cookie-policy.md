---
type: SecurityPractice
title: "Set an explicit SameSite cookie policy"
description: "Use the strictest compatible SameSite mode and verify independent forgery checks still guard sensitive requests."
tags: [web, csrf, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XS_Leaks_Cheat_Sheet.md"
    title: "OWASP — Cross-site leaks Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Set an explicit SameSite cookie policy

## When it applies

Ambient cookies can accompany cross-site actions.

## What to check

Use the strictest compatible SameSite mode and verify independent forgery checks
still guard sensitive requests.
