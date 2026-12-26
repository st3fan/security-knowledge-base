---
type: SecurityPractice
title: "Store each sensitive value separately"
description: "Give each credential its own secret so the runner can recognize it in output."
tags: [github-actions, secrets, logging]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Store each sensitive value separately

## When it applies

A job that parses a JSON, XML or YAML secret may print just one field. The runner may
only recognize the entire original string.

## What to check

Look for a single secret unpacked into multiple credentials. Check that each
sensitive field has its own secret entry, even when a tool ultimately needs a
structured configuration file.
