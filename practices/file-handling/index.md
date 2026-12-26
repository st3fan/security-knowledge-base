# file-handling

* [Allowlist upload extensions after decoding](allowlist-upload-extensions-after-decoding.md) - Normalize the submitted name before checking its final extension against the required formats.
* [Authorize file retrieval independently](authorize-file-retrieval-independently.md) - Test that another account cannot retrieve private uploads using an otherwise valid file reference.
* [Avoid races during file resolution](avoid-races-during-file-resolution.md) - Inspect file operations for directory-relative safe opening and no-follow guarantees where directories are writable.
* [Block local file references in renderers](block-local-file-references-in-renderers.md) - Check the renderer disables local file loading and unsupported resource schemes.
* [Bound expanded upload size](bound-expanded-upload-size.md) - Enforce limits while unpacking and stop before cumulative extracted size exceeds the budget.
* [Check resolved path containment](check-resolved-path-containment.md) - Resolve the path relative to a trusted root and compare path components.
* [Confine archive entries to the extraction root](confine-archive-entries-to-the-extraction-root.md) - Validate each resolved entry and link target before writing.
* [Generate storage names for uploads](generate-storage-names-for-uploads.md) - Use server-generated identifiers for storage and keep display names separate.
* [Inspect uploaded files before release](inspect-uploaded-files-before-release.md) - Verify malware scanning or format-appropriate reconstruction completes before files become available.
* [Isolate each document conversion](isolate-each-document-conversion.md) - Run each conversion in a disposable unprivileged sandbox with minimal read-only access.
* [Limit rendering resources](limit-rendering-resources.md) - Set execution and output budgets.
* [Map file choices to server-side paths](map-file-choices-to-server-side-paths.md) - Use identifiers mapped to approved files instead of incorporating submitted paths directly.
* [Restrict renderer network access](restrict-renderer-network-access.md) - Deny outbound access at the network boundary and allow only required resource origins.
* [Select document decoders explicitly](select-document-decoders-explicitly.md) - Restrict accepted formats and configure the expected decoder before processing.
* [Store uploads outside executable web paths](store-uploads-outside-executable-web-paths.md) - Check uploads reside outside the web root or on isolated storage with execution disabled.
* [Verify uploaded content independently of metadata](verify-uploaded-content-independently-of-metadata.md) - Check signatures and format parsing against permitted content.
