---
type: SecurityPractice
title: "Run static security checks on the effective NGINX configuration"
description: "Verify that a local configuration scan covers included files and reports findings in the deployment workflow."
tags: [nginx, configuration, security-testing, cicd]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#verify-your-configuration-with-gixy"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Run static security checks on the effective NGINX configuration

## When it applies

A scan of the top-level file alone can miss the virtual hosts and route rules
assembled through includes.

## What to check

Run a static NGINX configuration analyzer against the deployment configuration
and its included files. In CI, check that the report is available to reviewers
and contains findings for the configuration that will actually be deployed.[^nginx-hardening]

[^nginx-hardening]: Configuration analysis.
