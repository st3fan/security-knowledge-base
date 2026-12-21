---
type: SecurityPractice
title: "Look up action advisories before accepting a revision"
description: "Compare the selected release or commit with published vulnerability information."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#being-aware-of-security-vulnerabilities-in-actions-you-use"
    title: "GitHub Docs — Secure use reference"
---

# Look up action advisories before accepting a revision

## When it applies

A familiar Marketplace action can have affected releases, and automated alert
coverage varies with the reference format.

## What to check

Filter the GitHub Advisory Database to GitHub Actions and search by owner and action.
Compare the selected revision with affected and fixed releases. For commit pins,
establish which changes the commit includes before dismissing an advisory.
