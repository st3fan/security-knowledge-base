---
type: SecurityPractice
title: "Keep browser request construction under application control"
description: "Trace browser-controlled input into request methods and destinations."
tags: [csrf, web, javascript]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep browser request construction under application control

## When it applies

Untrusted URL fragments can steer authenticated requests made by frontend code.

## What to check

Trace browser-controlled input into request methods and destinations. Select
operations from fixed application-defined choices.
