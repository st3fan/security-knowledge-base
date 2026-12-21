---
type: SecurityPractice
title: "Review GitHub Actions audit events"
description: "Use account and organization logs to attribute sensitive Actions changes."
tags: [github-actions, logging, secrets, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#auditing-github-actions-events"
    title: "GitHub Docs — Secure use reference"
---

# Review GitHub Actions audit events

## When it applies

A secret or setting can change outside a pull request, leaving no corresponding
workflow diff.

## What to check

Use the personal security log or organization audit log as appropriate. For example,
look up `org.update_actions_secret` and compare the actor and timestamp with the
expected rotation.
