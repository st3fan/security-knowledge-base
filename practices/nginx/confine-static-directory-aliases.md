---
type: SecurityPractice
title: "Confine static directory aliases to their path boundary"
description: "Verify that an NGINX alias for a directory matches the intended URL prefix at a segment boundary."
tags: [nginx, configuration, file-handling, input-validation]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#7-prevent-path-traversal-with-alias"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Confine static directory aliases to their path boundary

## When it applies

A prefix `location` mapped to a directory with `alias` can match more paths than
the public directory prefix was intended to cover.

## What to check

For directory aliases, compare the end of the location prefix with the directory
boundary in the alias. Use a slash-terminated location for a directory prefix
or review whether a direct `root` mapping fits the URL layout. In a test
deployment, confirm a public fixture is served and that similarly named routes
stay outside the alias.[^nginx-hardening]

[^nginx-hardening]: Static directory aliases.
