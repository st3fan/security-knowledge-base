---
type: SecurityPractice
title: "Verify PHP script targets before FastCGI dispatch"
description: "Check that a PHP suffix alone cannot send a nonexistent script path to the interpreter."
tags: [nginx, php, configuration, file-handling]
sources:
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
---

# Verify PHP script targets before FastCGI dispatch

## When it applies

An NGINX `location` that matches a `.php` suffix can forward a request for a
missing file. PHP may then receive request-controlled path components as
script metadata.

## What to check

Trace how `$fastcgi_script_name` contributes to `SCRIPT_FILENAME`. Where the
request selects the script, check that NGINX verifies the file exists before
`fastcgi_pass`. In a routing test, confirm a real script reaches the interpreter
and a missing script with the same suffix does not.
