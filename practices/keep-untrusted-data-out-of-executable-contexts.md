---
type: SecurityPractice
title: "Keep untrusted data out of executable contexts"
description: "Trace template substitutions into script bodies and event handlers."
tags: [web, xss, output-encoding, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross Site Scripting Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md"
    title: "OWASP — DOM based XSS Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep untrusted data out of executable contexts

## When it applies

General HTML escaping cannot make arbitrary script fragments safe.

## What to check

Trace template substitutions into script bodies and event handlers. Pass data
through non-executable channels instead.
