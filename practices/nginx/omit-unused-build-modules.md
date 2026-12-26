---
type: SecurityPractice
title: "Omit unnecessary modules from custom NGINX builds"
description: "Verify that build options include only modules needed by the deployed service."
tags: [nginx, configuration, dependencies, infrastructure]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#11-disable-unnecessary-modules"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Omit unnecessary modules from custom NGINX builds

## When it applies

In a custom build, unused modules increase the number of features available
to the deployed server.

## What to check

Review the build's configure options or the built image's module inventory.
Match enabled modules to intended configuration and features, and remove
unneeded modules where the build is under project control. For packages with a
fixed compiled inventory, review whether unused features can be left disabled at
runtime.[^nginx-hardening]

[^nginx-hardening]: Optional modules and features.
