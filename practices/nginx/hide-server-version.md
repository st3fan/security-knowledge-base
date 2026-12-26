---
type: SecurityPractice
title: "Hide the NGINX version in responses"
description: "Verify that externally visible headers and built-in error pages omit the server version."
tags: [nginx, configuration, web]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#1-hide-nginx-version-information"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Hide the NGINX version in responses

## When it applies

A version printed in a response exposes details about the deployed server build.

## What to check

Inspect the effective `server_tokens` setting for public servers and their
locations. Check a normal response and a built-in error response in a test
environment. Verify the `Server` header and any server-generated page omit the
version number.[^nginx-hardening]

[^nginx-hardening]: Version disclosure.
