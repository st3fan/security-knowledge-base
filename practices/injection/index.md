# injection

* [Isolate user-authored templates](isolate-user-authored-templates.md) - Where custom templates are required use a restricted engine in an isolated environment with minimal resource access.
* [Keep template source independent of user input](keep-template-source-independent-of-user-input.md) - Load a trusted template and pass dynamic values only as data.
* [Limit the template rendering context](limit-the-template-rendering-context.md) - Pass only required primitive values or purpose-built view objects and disable unnecessary engine features.
* [Match escaping to the interpreter](match-escaping-to-the-interpreter.md) - When binding is unavailable verify the encoder targets the exact grammar and insertion context.
* [Prefer structured APIs over command interpreters](prefer-structured-apis-over-command-interpreters.md) - Trace externally influenced values to interpreter calls.
* [Restrict subprocess authority](restrict-subprocess-authority.md) - Check the executing identity has only the permissions necessary for the external operation.
* [Separate process arguments from command text](separate-process-arguments-from-command-text.md) - Use a fixed executable and pass arguments as distinct values through a process API without an intervening shell.
* [Validate command options independently](validate-command-options-independently.md) - Restrict arguments to permitted values and use an end-of-options delimiter where the program supports it.
