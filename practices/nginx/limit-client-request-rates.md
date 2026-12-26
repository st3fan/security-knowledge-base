---
type: SecurityPractice
title: "Apply NGINX request-rate limits to covered routes"
description: "Verify that declared rate zones are enforced with route-appropriate rates and burst settings."
tags: [nginx, resource-limits, configuration, web]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#9-rate-limiting-and-ddos-protection"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Apply NGINX request-rate limits to covered routes

## When it applies

Public routes, especially authentication endpoints, can receive requests
faster than the service can handle them.

## What to check

Review the key and rate in each `limit_req_zone`. Trace the corresponding
`limit_req` to the server or location that must enforce it. Check that the burst
settings and any tighter login limits match the route's traffic. Verify in
staging that sustained requests beyond the configured limit are throttled while
ordinary requests still complete.[^nginx-hardening]

[^nginx-hardening]: Traffic and request-size limits.
