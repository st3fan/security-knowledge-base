# automotive

* [Authenticate vehicle messages with freshness](authenticate-vehicle-messages-with-freshness.md) - Verify message authentication and reject replayed freshness values before dispatch.
* [Avoid fleet-wide shared secrets](avoid-fleet-wide-shared-secrets.md) - Check enrollment issues independent credentials and permits revocation of one vehicle without affecting its peers.
* [Check commands against vehicle state](check-commands-against-vehicle-state.md) - Test that the handler rejects operations outside the permitted operating state.
* [Restrict vehicle diagnostic functions](restrict-vehicle-diagnostic-functions.md) - Check production debug settings and require authorization for enabled repair operations.
* [Revoke vehicle access after handover](revoke-vehicle-access-after-handover.md) - Test that ownership transfer invalidates the previous principal’s command privileges.
* [Separate vehicle control networks](separate-vehicle-control-networks.md) - Inspect gateway rules and permit only required message flows into control networks.
* [Test interrupted vehicle updates](test-interrupted-vehicle-updates.md) - Interrupt installation on a simulator and verify recovery uses authenticated software without bypassing rollback rules.
* [Verify the vehicle boot chain](verify-the-vehicle-boot-chain.md) - Trace startup verification from a protected root through every executable stage including recovery.
* [Verify vehicle updates on the controller](verify-vehicle-updates-on-the-controller.md) - Check signed metadata, image integrity, hardware compatibility and rollback restrictions on the target controller.
