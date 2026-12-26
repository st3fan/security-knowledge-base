# docker

* [Keep build secrets out of image layers](keep-build-secrets-out-of-image-layers.md) - Use temporary build secret mounts and inspect resulting layers for retained credentials.
* [Keep container hosts and engines patched](keep-container-hosts-and-engines-patched.md) - Compare deployed kernel and engine versions with supported patch levels and verify replacement hosts receive updates.
* [Keep the daemon socket outside containers](keep-the-daemon-socket-outside-containers.md) - Inspect mounts and API access.
* [Limit container resources](limit-container-resources.md) - Check effective memory, CPU and process limits under load.
* [Minimize container capabilities](minimize-container-capabilities.md) - Drop capabilities by default and justify each capability restored for the workload.
* [Prevent container privilege escalation](prevent-container-privilege-escalation.md) - Check the runtime enables no-new-privileges and test the effective security context.
* [Require container syscall filtering](require-container-syscall-filtering.md) - Inspect the active seccomp profile and investigate unconfined workloads.
* [Restrict container filesystem writes](restrict-container-filesystem-writes.md) - Mount the root filesystem read-only and scope writable volumes to required paths.
* [Review published container ports](review-published-container-ports.md) - Check host interface bindings and effective forwarding rules from the intended network zones.
* [Run containers as an unprivileged user](run-containers-as-an-unprivileged-user.md) - Inspect the image user and deployment overrides.
* [Scan container images before release](scan-container-images-before-release.md) - Verify CI scans the final image digest and routes actionable findings for remediation.
