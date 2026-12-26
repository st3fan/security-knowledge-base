# payments

* [Authenticate payment notifications](authenticate-payment-notifications.md) - Verify the provider’s callback authenticator before processing any event fields.
* [Confirm payment through the provider before fulfillment](confirm-payment-through-the-provider-before-fulfillment.md) - Query the provider from the server and verify final status, order reference, amount and currency before releasing goods.
* [Log payment state changes safely](log-payment-state-changes-safely.md) - Correlate initiation, callback verification and fulfillment using event and order references without sensitive payloads.
* [Remove card verification data after authorization](remove-card-verification-data-after-authorization.md) - Inspect persistence, analytics and backups for retained card verification codes or PIN data after authorization.
* [Separate checkout expiry from delivery freshness](separate-checkout-expiry-from-delivery-freshness.md) - Check delivery authentication and timestamp independently of order state.
