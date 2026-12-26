# deserialization

* [Avoid untrusted pickle inputs](avoid-untrusted-pickle-inputs.md) - Inspect model, cache and file loaders for pickle-capable functions.
* [Exclude privileged fields from serialization](exclude-privileged-fields-from-serialization.md) - Check sensitive members are excluded and trusted state is reconstructed independently.
* [Reject untrusted native object streams](reject-untrusted-native-object-streams.md) - Trace serialized inputs including stored blobs to object loaders.
* [Restrict Java object input filters](restrict-java-object-input-filters.md) - Inspect the deserialization filter for allowed classes and graph limits.
