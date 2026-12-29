# 0003 · Local HTTP Proxy for a development API

**[Working preview](../guides/local-proxy.md) in the development branch. Required for 1.0.** The [browser lab](0002-local-browser-lab.md) remains available as a self-contained example. Its store cannot stand in for the independent server in the following acceptance checks.

## Scope

The developer starts a separate local test API, selects a loopback port and explicitly starts Proxy in BloodSuite. A dedicated client uses the displayed loopback address as its API base URL. BloodSuite can hold an HTTP/1.1 request before that API receives it. An edit changes only a draft. History retains the original alongside the forwarded request and the resulting status and body. A cancelled request never reaches the API.

Each session permits UTF-8 JSON on one selected development API path and either one manually selected method or the supported methods declared for that path in OpenAPI. The local OpenAPI workspace supplies operation names, request formats and example payloads. Loading a document never starts a listener or calls its servers. Store settings and browser settings remain independent of Proxy.

## Boundaries

- Bind the listener on an ephemeral IPv4 loopback port. Keep one numeric loopback destination fixed for the session. Reject self-routing, absolute-form targets, tunnels and destination overrides. Never follow redirects.
- Limit the incoming client and the accepted methods and routes. Reconstruct application fields and byte lengths for the next hop. Do not copy browser cookies, credentials or arbitrary transport headers. Use synthetic data on local development services.
- Apply size limits and deadlines on both sides. A rejected edit, cancellation, timeout or closed session must not release a waiting request to the API. Distinguish cancellation before forwarding from a failure after the server may have received data. Never retry a write automatically.
- Leave system proxy settings, trust stores, browser profiles and unrelated traffic untouched. General web interception and HTTPS decryption have no scheduled milestone.

## Acceptance checks

Use a second process with its own receive log and predictable JSON replies. Check the following in a clean Linux build and again from the packaged executable.

1. With interception off, send a read and verify the actual server response and History.
2. Pause a change. Verify the receive log is unchanged. Edit UTF-8 text, copy the draft, forward once and compare the log, byte length, client response and History with the edit.
3. Cancel a second change and prove the server saw nothing. Under the changes-only rule a read passes without a decision.
4. Stop with a waiting request, restart and verify no stale action affects a new request.
5. Exercise a closed port, a slow or excessive reply, a destination override and an out-of-scope path. Check that the UI remains usable and a later valid request still succeeds.
