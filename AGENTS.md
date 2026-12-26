# Security review knowledge base

Build an [Open Knowledge Format (OKF)](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)
knowledge base in `practices/`. Security code review agents use it to find
relevant guidance by tag and check it against the code under review.

The OKF v0.3 bundle starts at [practices/index.md](practices/index.md).
Point OKF tools at `practices/`.

## Find practices for a review

Use [INDEX.md](INDEX.md) to map a technology such as `nginx` or a security
keyword such as `injection` to relevant articles. The topic table links to
the exact tag headings. Each section lists article titles and relative paths.

To read one section without loading the whole index, replace `nginx` in this
command with the desired tag.

```sh
awk -v tag=nginx '/^## / {show = ($0 == "## " tag)} show && /^- /' INDEX.md
```

When combining tags, deduplicate articles by path. Read each article's
`When it applies` section before using its checks.

## Group practices by primary tag

Store each practice in one file at `practices/<primary-tag>/<short-kebab-case-name>.md`.
Use the first entry in the YAML `tags` list as the folder name. Choose the
standard tag that best describes what a reviewer checks. Use a technology
as the primary tag when the check depends on that technology.

- An NGINX-specific routing check with `tags: [nginx, configuration, web]`
  belongs in `practices/nginx/`.
- A response-header validation check with `tags: [input-validation, web, nginx]`
  belongs in `practices/input-validation/`. The tag index makes it discoverable
  under all three tags.

Keep the path when adding or removing secondary tags. If the primary tag
changes, move the file to the new primary-tag folder, update links to it, and
regenerate the indexes.

## Require a source before indexing

**Every practice must list at least one source in its YAML frontmatter.**
Check each supplied document for a source before indexing its content.

- A URL supplied by the user is enough. Record it in `sources[].resource`.
- For a supplied PDF, the title and author together are enough. Read them
  from the document or its metadata and record them as a single citation
  in `sources[].resource`, such as `"Document Title — Author Name"`.
  An organization can be the author.
- If the user provides no source, refuse to index the unsourced material.
  A citation for another document does not cover it. This rule also
  applies when a PDF lacks a title or author and no URL is supplied.
  Never guess a citation or substitute a source you found elsewhere.

When refusing, explain what is missing and how to proceed. For example,

> I can’t index this material without a source. Please provide a URL or,
> for a supplied PDF, its title and author.

## Extract one practice per document

1. Read the supplied material and identify each independently actionable
   security practice or review technique. Preserve its scope and exceptions.
2. Write one Markdown file per practice in its primary-tag folder.
   If a reviewer could check two recommendations independently, split them.
   If the same practice already exists, update it and retain its sources.
3. Record every source that contributes to the practice in that file's
   `sources` list. Include only guidance supported by the cited material.
4. Explain when the practice applies, what risk it addresses, and what
   evidence a reviewer should look for in the code or tests.

## Combine sources for the same practice

One practice can draw on multiple documents. Merge their guidance into one
article, preserving any differences in when the advice applies. If a new
source supports an existing practice, add its citation even when the wording
needs no change.

- Use a separate YAML list entry with its own `resource` for each citation.
  Keep existing citations, preserve useful section anchors and avoid duplicates.
- Cite each source in every article it informs. Do not attach unrelated
  sources just because they were supplied in the same batch.
- Keep attribution in `sources`. Use only the information needed to identify
  the source. Never store credentials or access tokens in citation URLs.

## Write generic practices and examples

Describe the security behavior a reviewer can verify without identifying the
actual systems in the source material. Apply this to filenames, titles,
descriptions, tags, prose, code snippets and examples.

- Use functional terms such as “the API”, “the identity provider” or “the
  build runner”. Omit source system names, organizations, customer names,
  repository names, internal paths and other identifying details.
- Use entirely synthetic example data. Example hostnames such as
  `api.example.org` are fine. Never copy real hostnames, account IDs, request
  payloads, log entries, credentials or other operational data.
- Preserve the conditions, exceptions and concrete review steps. For example,
  “Check that the API rejects a request for another account’s invoice” gives
  the reviewer a specific test without naming the original service.

## Document template

Use generic wording for the practice. Replace the sample citations with the
actual contributing sources. The example shows a URL and a PDF citation.

```markdown
---
type: SecurityPractice
title: "Check access to each requested object"
description: "Verify that the caller may access the object selected by a request."
tags: [authorization, api]
sources:
  - resource: "https://example.org/guide/object-access"
  - resource: "Example Access Control Handbook — Example Authors"
---

# Check access to each requested object

## When it applies
Describe the affected code and the risk.

## What to check
Describe the practice and how to verify it in code or tests.
```

## Standard tags

Code review agents search by tag to find practices relevant to the code
under review. Give each article at least one tag. Choose tags for the
technology, the area of expertise, or both.

For example, use `[java, deserialization]` for a Java deserialization check
and `[cicd, secrets]` for a check that applies across CI/CD platforms.
Use technology names when they affect how the practice applies. Keep names
of specific deployments, repositories and organizations out of tags.

Feel free to introduce new tags when they help reviewers find an article.
Add them to the list below in lowercase kebab-case. Reuse the exact spelling
of existing tags and avoid synonyms.

- **Technologies** — `java`, `github-actions`, `nginx`
- **Identity and access** — `authentication`, `authorization`, `sessions`
- **Inputs and outputs** — `input-validation`, `output-encoding`, `injection`, `deserialization`, `file-handling`
- **Data protection** — `cryptography`, `secrets`, `privacy`, `data-storage`
- **Interfaces** — `api`, `web`, `mobile`, `networking`, `transport-security`
- **Runtime behavior** — `memory-safety`, `concurrency`, `error-handling`, `logging`, `resource-limits`, `business-logic`
- **Build and deployment** — `cicd`, `dependencies`, `supply-chain`, `configuration`, `infrastructure`
- **Languages and runtimes** — `c`, `cpp`, `dotnet`, `javascript`, `typescript`, `nodejs`, `php`, `python`, `ruby`
- **Frameworks and tooling** — `django`, `fastapi`, `laravel`, `nextjs`, `react`, `rails`, `symfony`, `npm`, `docker`, `kubernetes`
- **AI and automation** — `ai`, `agents`, `llm`, `mcp`, `rag`, `machine-learning`, `bot-management`
- **Protocols and identity** — `oauth`, `oidc`, `saml`, `jwt`, `passkeys`, `mfa`, `tls`, `ssh`, `ldap`
- **Application boundaries** — `cors`, `csrf`, `csp`, `xss`, `ssrf`, `xml`, `graphql`, `grpc`, `websockets`, `sql`, `nosql`, `browser-extensions`, `multi-tenancy`
- **Architecture and review** — `threat-modeling`, `security-testing`, `code-review`, `microservices`, `cloud`, `serverless`, `zero-trust`, `incident-response`, `vulnerability-management`
- **Domains** — `payments`, `advertising`, `automotive`, `embedded`, `email`

## Before finishing

- Verify that each changed article covers one practice and its frontmatter
  parses as YAML with nonempty `tags` and `sources` lists.
- Check that the tag list includes any new tags and that every contributing
  source is cited without duplicate entries.
- Keep [INDEX.md](INDEX.md) in sync with the articles and standard tags.
  Group the tag links by topic, sort tag headings alphabetically and list
  each article once under every tag in its frontmatter. Sort links by title
  and update them when a title or path changes.
- Regenerate both indexes when a practice is added, removed, or changes title,
  description, tags, or path. Remove a folder's `index.md` if its last practice
  is removed. Add a dated entry to [the bundle log](practices/log.md) for bundle
  changes, then run the validator from the repository root.

  ```sh
  uv run --no-project --with pyyaml python scripts/update-okf-index.py
  uv run --no-project --with pyyaml python .agents/skills/okf-generate/scripts/validate.py practices --strict
  ```

- Check that source identities appear only in citations and that no real
  operational data appears anywhere in the file.
