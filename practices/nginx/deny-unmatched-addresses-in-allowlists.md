---
type: SecurityPractice
title: "Deny unmatched addresses in NGINX allowlists"
description: "Verify that an IP allowlist explicitly denies clients outside the approved ranges."
tags: [nginx, authorization, networking, configuration]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#6-implement-access-control"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Deny unmatched addresses in NGINX allowlists

## When it applies

An NGINX location that restricts access by source address can leave unlisted
clients with access when the rules contain only `allow` entries.

## What to check

Trace the effective ordered `allow` and `deny` rules for each restricted
location. Check that approved ranges come before a final `deny all`. In a
controlled test, confirm an allowed source reaches the protected location and
a source outside the approved ranges is denied.[^nginx-hardening]

[^nginx-hardening]: Access control.
