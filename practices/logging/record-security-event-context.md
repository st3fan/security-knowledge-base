---
type: SecurityPractice
title: "Record security event context"
description: "Check events include time, actor, action, affected resource, outcome and an interaction identifier."
tags: [logging, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Vocabulary_Cheat_Sheet.md"
    title: "OWASP — Application Logging Vocabulary Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#10-logging-and-monitoring"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Record security event context

## When it applies

An isolated error string rarely identifies who did what.

## What to check

Check events include time, actor, action, affected resource, outcome and an
interaction identifier.

For NGINX access logs used in incident review, check that the format records
the event time, the request context, and the response status. Check that request
and upstream timing fields are present where operators need them to diagnose
proxy failures.[^nginx-hardening]

[^nginx-hardening]: Logging and monitoring.
