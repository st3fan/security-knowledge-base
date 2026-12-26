---
type: SecurityPractice
title: "Reject requests for unrecognized virtual hosts"
description: "Verify that unknown hostnames reach an explicitly configured rejecting default server."
tags: [nginx, configuration, input-validation, networking]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#5-prevent-host-header-spoofing"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Reject requests for unrecognized virtual hosts

## When it applies

When several virtual hosts share a listener, requests for names outside the
deployed host list can fall through to a server that serves application traffic.

## What to check

Inspect the effective `listen` declarations and identify the `default_server`
for each relevant address and port. Check each HTTP and HTTPS listener in use.
In a test deployment, verify an unconfigured hostname receives the rejection
and a configured hostname still reaches its intended virtual host.[^nginx-hardening]

[^nginx-hardening]: Default virtual hosts.
