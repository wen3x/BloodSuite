# BloodSuite roadmap

Each milestone ends with a working build. A feature is done when it has a user-visible path, tests, documentation and a verified Linux build. No release is implied by a milestone number.

| Milestone | Outcome | Acceptance check |
| --- | --- | --- |
| M0 · 0.0.1 | Pin Blood, native Linux rendering, CI, FFI and storage probes | Build from a clean tree, render a window, exercise 100k virtual rows, an editor and SQLite migrations |
| M1 · 0.1 | Desktop workspace | Navigate with mouse and keyboard, switch themes, choose a file, restore preferences |
| M2 · 0.2 | HAR and HTTP history | Inspect, filter, annotate and copy records from a 10k-entry synthetic archive |
| M3 · 0.3 | Browser debugging | Pause, edit, continue or cancel a request in a dedicated local test browser and see the result |
| M4 · 0.4 | API client | Work on independent drafts with revision history and cancellation against a local test service |
| M5 · 0.5 | HTTP/2 | Check parallel streams, timings and cancellation on a fixture server |
| M6 · 0.6 | WebSocket and SSE | Bound memory over an eight-hour event stream with reconnects |
| M7 · 0.7 | API formats | Exercise OpenAPI, GraphQL and schema-backed RPC workflows using supplied schemas |
| M7b · before 0.8 | [Local HTTP Proxy](docs/decisions/0003-local-proxy.md) preview | Route a request through BloodSuite to a separate local development API. Prove editing, selective forwarding and cancellation with the receiving server's own log. |
| M8 · 0.8 | Persistent projects | Restore a 100k-record project with annotations, collections and tabs after restart |
| M9 · 0.9 | Analysis | Reproduce comparisons and API contract checks, inspect sanitized reports outside the app |
| M10 · 0.10 | Extensions | Run isolated, resource-bounded formatters and recover from a failed extension |
| M11 · 0.11 | Beta | Profile, test upgrades, review accessibility and validate English and Russian UI |
| M11b · before 1.0 | HTTPS to a selected internet API | Verify the server certificate and hostname. Pause, edit and release a request to an authorized staging API. Reject untrusted or mismatched certificates before sending application data. |
| M12 · 1.0 | Stable Linux release | Install and run without the compiler on a clean supported machine. Repeat the Proxy workflow with both a local API and a controlled remote HTTPS API. |
| M13 · after 1.0 | Incoming HTTPS requests from internet clients | Accept an authorized remote test client on an explicitly enabled endpoint. Verify access denial, cancellation, bounded queues and shutdown from a second machine. |

## Proxy in 1.0

The first target is a manual HTTP/1.1 reverse proxy for a local development API, available as a preview before M8 and required for 1.0. The browser lab in M3 uses an in-process store. Passing its tests alone does not satisfy the Proxy milestone. A developer must be able to point a test client at the local listener, decide which requests to pause, change a draft, continue or cancel it and inspect the exchange. The current preview accepts local HTTP only. The following milestones cover two distinct network directions.

### Outbound HTTPS before 1.0

A local test client sends a request to BloodSuite. The developer selects an authorized remote API by HTTPS origin and path. Proxy shows the destination before starting and keeps it fixed for the session. Opening a HAR or API file never starts a connection. Keep the listener on loopback by default.

Use a maintained TLS implementation with normal certificate chain and hostname verification. Show the negotiated protocol and distinguish DNS, connection, TLS and application failures in History. Never downgrade to HTTP or retry a write automatically. Verify the edited payload arrives exactly once and a cancelled request never reaches the staging API. Include an expired certificate, a hostname mismatch and a redirect to another origin in the test matrix.

### Incoming internet requests after 1.0

A remote test client connects to a dedicated HTTPS endpoint operated by the developer. Require explicit activation, a server certificate, authenticated clients and one fixed backend. Show when remote access is active and provide a stop control. Bound request size, concurrency, waiting time and queue length. Reject unauthenticated callers before recording or forwarding their payloads. An external caller cannot select a destination.

Verify from a second machine that authorized requests appear in the pause queue, edits reach the configured backend once, cancellation prevents delivery and stopping removes access. Restarting BloodSuite must leave remote access disabled.

Both milestones use explicit application endpoints. System-wide capture and decryption of unrelated browser sessions remain outside the plan.

## Performance goals

Measure on a documented reference machine. Aim for cold start under 2 s, idle RSS under 200 MiB, 60 FPS, p95 input latency below 50 ms, reopening 100k records in 3 s and filtering them in 250 ms. Report GPU memory separately. These are targets, not measurements.

## Data handling

Keep temporary sessions in memory. Treat imported data as untrusted, bound parser work and avoid copying secrets into logs, screenshots or fixtures. Make persistent storage explicit. Do not change system trust or attach to personal browser sessions. Limit integration tests to controlled local services.
