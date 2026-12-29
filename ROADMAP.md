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
| M12 · 1.0 | Stable Linux release | Install and run without the compiler on a clean supported machine. Repeat the Proxy workflow with a separate local API. |

## Proxy in 1.0

The first target is a manual HTTP/1.1 reverse proxy for a local development API, available as a preview before M8 and required for 1.0. The browser lab in M3 uses an in-process store. Passing its tests alone does not satisfy the Proxy milestone. A developer must be able to point a test client at the local listener, decide which requests to pause, change a draft, continue or cancel it and inspect the exchange. System-wide capture and HTTPS decryption are outside this release plan.

## Performance goals

Measure on a documented reference machine. Aim for cold start under 2 s, idle RSS under 200 MiB, 60 FPS, p95 input latency below 50 ms, reopening 100k records in 3 s and filtering them in 250 ms. Report GPU memory separately. These are targets, not measurements.

## Data handling

Keep temporary sessions in memory. Treat imported data as untrusted, bound parser work and avoid copying secrets into logs, screenshots or fixtures. Make persistent storage explicit. Do not change system trust or attach to personal browser sessions. Limit integration tests to controlled local services.
