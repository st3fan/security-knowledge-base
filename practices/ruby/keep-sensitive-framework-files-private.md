---
type: SecurityPractice
title: "Keep private files out of public web roots"
description: "Check which configuration files, logs and credentials a web server can serve as static content."
tags: [ruby, rails, web, secrets, nginx, configuration]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Ruby_on_Rails_Cheat_Sheet.md"
    title: "OWASP — Ruby on Rails Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#6-implement-access-control"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Keep private files out of public web roots

## When it applies

A static file handler can publish private files packaged alongside public assets.

## What to check

Inspect static directories and deployment artifacts for credentials, backups and
private application files. For NGINX, resolve the effective `root` for each
location that serves files. Check that the public tree excludes server
configuration, access logs and password files, including those in subdirectories.

Where NGINX also uses explicit deny rules, verify their effective scope on
static routes. Use harmless test files to check coverage for hidden files and
backup artifacts.[^nginx-hardening]

[^nginx-hardening]: Access control.
