---
type: SecurityPractice
title: "Minimize server-to-browser data"
description: "Inspect serialized output and pass only fields the current viewer needs."
tags: [nextjs, javascript, web, privacy, react]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nextjs_Security_Cheat_Sheet.md"
    title: "OWASP — Next.js Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/React_Security_Cheat_Sheet.md"
    title: "OWASP — React Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Frontend_Security_Cheat_Sheet.md"
    title: "OWASP — Web Frontend Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize server-to-browser data

## When it applies

Client component properties may serialize fields the interface never displays.

## What to check

Inspect serialized output and pass only fields the current viewer needs.
