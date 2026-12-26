# websockets

* [Authorize each socket message](authorize-each-socket-message.md) - Check the current principal’s rights for each requested operation and resource.
* [Bound socket workload per client](bound-socket-workload-per-client.md) - Verify connection quotas, message size ceilings and rate limits are enforced under load.
* [Check socket handshake origins](check-socket-handshake-origins.md) - Compare browser origins with a strict allowlist before accepting the upgrade.
* [End socket access when sessions expire](end-socket-access-when-sessions-expire.md) - Invalidate the session while connected and verify privileged messages stop immediately.
* [Monitor socket activity beyond the handshake](monitor-socket-activity-beyond-the-handshake.md) - Verify message validation failures, authorization denials and abnormal disconnects are recorded without sensitive message contents.
* [Require encrypted socket connections](require-encrypted-socket-connections.md) - Verify production clients and proxies use secure WebSocket transport and reject insecure upgrades.
* [Validate socket message schemas](validate-socket-message-schemas.md) - Reject unexpected message types, invalid fields and unsupported operations before dispatch.
