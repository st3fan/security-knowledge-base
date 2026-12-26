---
type: SecurityPractice
title: "Restrict unused browser features with Permissions Policy"
description: "Verify that the response policy disables browser capabilities the application does not need."
tags: [web, privacy, configuration, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#4-add-security-headers"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Restrict unused browser features with Permissions Policy

## When it applies

Pages that have no use for sensitive browser capabilities can explicitly
disable them through their response policy.

## What to check

Compare the effective `Permissions-Policy` header with the page's feature
requirements. For example, confirm that a site with no camera, microphone or
geolocation features sends a policy disabling those capabilities. Inspect the
headers received by the browser for the relevant pages.[^nginx-hardening]

[^nginx-hardening]: Security response headers.
