# grpc

* [Authorize individual RPC methods](authorize-individual-rpc-methods.md) - Inspect interceptors and service handlers for per-method access checks.
* [Limit RPC message sizes](limit-rpc-message-sizes.md) - Inspect client and server send and receive limits and test rejection of oversized messages.
* [Meter streaming calls by work performed](meter-streaming-calls-by-work-performed.md) - Check how per-client quotas account for streamed messages and concurrent operations under sustained load.
* [Propagate RPC deadlines](propagate-rpc-deadlines.md) - Check calls use bounded deadlines and cancellation reaches downstream work.
* [Restrict production service reflection](restrict-production-service-reflection.md) - Verify production reflection is disabled or limited to authorized diagnostic clients.
* [Validate decoded protocol buffer messages](validate-decoded-protocol-buffer-messages.md) - Check allowed ranges, lengths and field combinations before processing each message.
