---
type: SecurityPractice
title: "Disable unneeded NGINX server-side includes"
description: "Verify that server-side includes are enabled only on routes that require them."
tags: [nginx, configuration, web]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#11-disable-unnecessary-modules"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Disable unneeded NGINX server-side includes

## When it applies

Server-side includes add a content-processing feature which may be unnecessary
for the files or responses a location serves.

## What to check

Review effective `ssi` settings, including inherited values. Check that
locations without a documented need leave server-side includes disabled and
that any enabled locations match the routes intended to use the feature.[^nginx-hardening]

[^nginx-hardening]: Optional modules and features.
