---
type: SecurityPractice
title: "Pass event data to JavaScript actions as inputs"
description: "Keep contributor-controlled values out of generated script text."
tags: [github-actions, injection, input-validation]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-an-action-instead-of-an-inline-script"
    title: "GitHub Docs — Secure use reference"
---

# Pass event data to JavaScript actions as inputs

## When it applies

An event field such as a pull request title can change the meaning of a script built
from that field.

## What to check

When an action handles the value, follow it from `with` to the JavaScript input
reader. Confirm the processing code treats the entire value as data. For shell steps,
use [an environment variable](isolate-shell-inputs.md).
