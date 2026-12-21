---
type: SecurityPractice
title: "Trace workflow secrets to their destinations"
description: "Check where repository scripts and actions send or print credentials."
tags: [github-actions, secrets, networking, logging]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Trace workflow secrets to their destinations

## When it applies

A step that receives a secret may pass it to another program, a log or a remote host.

## What to check

Follow each secret through the called code. Compare network destinations with the
service the credential belongs to and flag output statements that reveal its value.
