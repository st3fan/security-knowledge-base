---
type: SecurityPractice
title: "Restrict access to TLS private key files"
description: "Verify that only authorized principals can read or replace private keys used by the TLS listener."
tags: [tls, secrets, file-handling, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#12-file-permissions-and-ownership"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Restrict access to TLS private key files

## When it applies

A TLS private key stored on disk can be disclosed or replaced if file access is
broader than the identities that manage or load it.

## What to check

Identify the deployed key files, including the effective `ssl_certificate_key`
paths for NGINX. Check ownership, file modes and access through mount or parent
directory permissions. Verify the TLS service can load its keys and unrelated
accounts cannot read or replace them. Apply these checks to private keys
independently of the public certificate files.[^nginx-hardening]

[^nginx-hardening]: File permissions and ownership.
