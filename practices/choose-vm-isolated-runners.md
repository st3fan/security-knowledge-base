---
type: SecurityPractice
title: "Choose VM-based hosted runners for jobs requiring VM isolation"
description: "Verify that the selected hosted runner provides the isolation the job needs."
tags: [github-actions, infrastructure, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-caution-with-public-repositories"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Choose VM-based hosted runners for jobs requiring VM isolation

## When it applies

Single-CPU hosted runners such as `ubuntu-slim` run in containers on shared virtual
machines. A job requiring its own VM needs a different runner.

## What to check

Resolve `runs-on` through any matrix or reusable workflow inputs. For each job
requiring VM isolation, confirm that the resulting hosted runner uses a fresh VM for
that job.
