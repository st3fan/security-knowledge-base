---
type: SecurityPractice
title: "Disable directory listings where they are unnecessary"
description: "Verify that NGINX serves directory listings only where publication is intentional."
tags: [nginx, configuration, file-handling, web]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#11-disable-unnecessary-modules"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Disable directory listings where they are unnecessary

## When it applies

Static locations that generate directory indexes can disclose filenames and
tree contents beyond the pages the service intends to publish.

## What to check

Review the effective `autoindex` setting for static locations. In a test
deployment, request a directory without an index file and confirm that the
listing is unavailable unless the directory is explicitly intended to be
browsable.[^nginx-hardening]

[^nginx-hardening]: Optional modules and features.
