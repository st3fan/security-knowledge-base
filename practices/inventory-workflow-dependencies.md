---
type: SecurityPractice
title: "Inventory actions and reusable workflows in the dependency graph"
description: "Identify the owner, caller and selected revision of each workflow dependency."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#understanding-dependencies-in-your-workflows"
    title: "GitHub Docs — Secure use reference"
---

# Inventory actions and reusable workflows in the dependency graph

## When it applies

An action used by several workflows can remain in service after one caller is
updated.

## What to check

Compare the dependency graph against both step-level and job-level `uses` entries
under `.github/workflows/`. For private repositories check whether the graph is
enabled. Trace each flagged revision to all calling files.
