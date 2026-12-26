# nodejs

* [Drain pending work before container exit](drain-pending-work-before-container-exit.md) - Check the shutdown handler stops accepting new requests and closes active resources within the grace period.
* [Exclude development packages from runtime images](exclude-development-packages-from-runtime-images.md) - Inspect the final image for a clean production-only dependency installation.
* [Forward termination signals to the application](forward-termination-signals-to-the-application.md) - Stop the container and verify the application receives termination through its entry point.
* [Monitor event loop delay](monitor-event-loop-delay.md) - Confirm sustained processing delays trigger observable metrics or alerts under representative load.
* [Pin container base images by digest](pin-container-base-images-by-digest.md) - Verify the build uses a reviewed image digest and check the process for applying security updates.
* [Reject ambiguous duplicate parameters](reject-ambiguous-duplicate-parameters.md) - Define which parameters accept arrays.
* [Remove unused application routes](remove-unused-application-routes.md) - Compare registered production endpoints with the intended route inventory and remove leftover development handlers.
