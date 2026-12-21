---
type: SecurityPractice
title: "Coordinate action vulnerability fixes privately"
description: "Give maintainers and reporters a private place to prepare the patch."
tags: [github-actions, supply-chain, privacy]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#protecting-actions-youve-created"
    title: "GitHub Docs — Secure use reference"
---

# Coordinate action vulnerability fixes privately

## When it applies

Public discussion or a public patch branch can disclose an unresolved issue to
consumers before a fix is ready.

## What to check

For a public action repository, check that maintainers can use a draft repository
security advisory and a temporary private fork to discuss and test the fix with the
reporter.
