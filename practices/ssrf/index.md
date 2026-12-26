# ssrf

* [Allowlist fixed outbound destinations](allowlist-fixed-outbound-destinations.md) - For known integrations compare parsed destinations with an explicit list of approved addresses or domains before connecting.
* [Block unnecessary backend network access](block-unnecessary-backend-network-access.md) - Test egress rules prevent fetch workers from reaching internal management and instance metadata services.
* [Prevent redirect bypass of destination checks](prevent-redirect-bypass-of-destination-checks.md) - Disable automatic redirects or repeat destination checks on each permitted hop.
* [Restrict outbound client protocols](restrict-outbound-client-protocols.md) - Allow only protocols required by the integration before handing a parsed URL to the client.
* [Validate every resolved destination address](validate-every-resolved-destination-address.md) - Where external destinations are unrestricted, check all IPv4 and IPv6 answers and ensure the connection uses a validated address.
