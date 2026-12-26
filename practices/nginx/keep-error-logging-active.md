---
type: SecurityPractice
title: "Keep NGINX error logging active"
description: "Verify that effective error log settings record failures to a destination collected by operations."
tags: [nginx, logging, configuration, incident-response]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#10-logging-and-monitoring"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Keep NGINX error logging active

## When it applies

The reverse proxy may be the only layer that observes certain request or
upstream failures. Missing error events make them harder to diagnose.

## What to check

Inspect the effective `error_log` destination and severity at each relevant
scope, including overrides. In a test deployment, trigger an ordinary upstream
failure and verify a corresponding error entry reaches the intended sink.
Confirm the destination is configured as a working file or service and the
severity permits the event to be recorded.[^nginx-hardening]

[^nginx-hardening]: Logging and monitoring.
