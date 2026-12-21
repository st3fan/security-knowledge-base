# Security review knowledge base

Build an [Open Knowledge Format (OKF)](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)
knowledge base in `practices/`. Security code review agents use it to find
relevant guidance by tag and check it against the code under review.

## Require a source before indexing

**Every practice must list at least one source in its YAML frontmatter.**
Check the source before creating or updating any practice.

- A URL supplied by the user is enough. Record it in `sources[].resource`.
- For a supplied PDF, the title and author together are enough. Read them
  from the document or its metadata and record them as a single citation
  in `sources[].resource`, such as `"Document Title — Author Name"`.
  An organization can be the author.
- If the user provides no source, refuse to index the material. This also
  applies when a PDF lacks a title or author and no URL is supplied.
  Never guess a citation or substitute a source you found elsewhere.

When refusing, explain what is missing and how to proceed. For example,

> I can’t index this material without a source. Please provide a URL or,
> for a supplied PDF, its title and author.

## Extract one practice per document

1. Read the supplied material and identify each independently actionable
   security practice or review technique. Preserve its scope and exceptions.
2. Write one Markdown file per practice at `practices/<short-kebab-case-name>.md`.
   If a reviewer could check two recommendations independently, split them.
   If the same practice already exists, update it and retain its sources.
3. Give each file its own source citation, even when several practices come
   from the same document. Include only guidance supported by the cited material.
4. Explain when the practice applies, what risk it addresses, and what
   evidence a reviewer should look for in the code or tests.

## Document template

Replace all example values with details from the supplied material.

```markdown
---
type: SecurityPractice
title: "Check access to each requested object"
description: "Verify that the caller may access the object selected by a request."
tags: [api, authorization]
sources:
  - resource: "https://example.org/guide/object-access"
---

# Check access to each requested object

## When it applies
Describe the affected code and the risk.

## What to check
Describe the practice and how to verify it in code or tests.
```

## Standard tags

Choose at least one tag from this list. Use the exact spelling and include
only tags that help a reviewer find the practice.

- **Technologies** — `java`
- **Identity and access** — `authentication`, `authorization`, `sessions`
- **Inputs and outputs** — `input-validation`, `output-encoding`, `injection`, `deserialization`, `file-handling`
- **Data protection** — `cryptography`, `secrets`, `privacy`, `data-storage`
- **Interfaces** — `api`, `web`, `mobile`, `networking`, `transport-security`
- **Runtime behavior** — `memory-safety`, `concurrency`, `error-handling`, `logging`, `resource-limits`, `business-logic`
- **Build and deployment** — `cicd`, `dependencies`, `supply-chain`, `configuration`, `infrastructure`, `github-actions`
- **Languages and runtimes** — `c`, `cpp`, `dotnet`, `javascript`, `typescript`, `nodejs`, `php`, `python`, `ruby`
- **Frameworks and tooling** — `django`, `fastapi`, `laravel`, `nextjs`, `react`, `rails`, `symfony`, `npm`, `docker`, `kubernetes`
- **AI and automation** — `ai`, `agents`, `llm`, `mcp`, `rag`, `machine-learning`, `bot-management`
- **Protocols and identity** — `oauth`, `oidc`, `saml`, `jwt`, `passkeys`, `mfa`, `tls`, `ssh`, `ldap`
- **Application boundaries** — `cors`, `csrf`, `csp`, `xss`, `ssrf`, `xml`, `graphql`, `grpc`, `websockets`, `sql`, `nosql`, `browser-extensions`, `multi-tenancy`
- **Architecture and review** — `threat-modeling`, `security-testing`, `code-review`, `microservices`, `cloud`, `serverless`, `zero-trust`, `incident-response`, `vulnerability-management`
- **Domains** — `payments`, `advertising`, `automotive`, `embedded`, `email`

If a distinct review area is missing, add a lowercase kebab-case tag here
before using it. Reuse existing tags for synonyms.

Before finishing, verify that each changed file covers one practice, its
frontmatter parses as YAML, and both `tags` and `sources` are nonempty lists
with valid entries.
