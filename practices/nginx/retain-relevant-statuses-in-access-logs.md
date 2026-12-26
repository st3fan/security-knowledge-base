---
type: SecurityPractice
title: "Keep relevant response statuses in filtered access logs"
description: "Verify that NGINX access-log conditions keep the failure statuses needed for monitoring."
tags: [nginx, logging, configuration, incident-response]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#10-logging-and-monitoring"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Keep relevant response statuses in filtered access logs

## When it applies

When NGINX sends selected responses to a dedicated security log, the
condition determines which failures are visible there.

## What to check

Trace the `access_log` condition to the `map` or other setting that computes it.
Check that the rule keeps the required client and server failures, including
their representative 4xx and 5xx responses. Verify that both classes are written
to the intended log in a test deployment.[^nginx-hardening]

[^nginx-hardening]: Logging and monitoring.
