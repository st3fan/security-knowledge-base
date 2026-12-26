---
type: SecurityPractice
title: "Authenticate extension messages"
description: "Validate sender origin and message schema before invoking privileged handlers."
tags: [browser-extensions, web, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Browser_Extension_Vulnerabilities_Cheat_Sheet.md"
    title: "OWASP — Browser Extension Security Vulnerabilities Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate extension messages

## When it applies

A page can request privileged work through an extension bridge.

## What to check

Validate sender origin and message schema before invoking privileged handlers.
