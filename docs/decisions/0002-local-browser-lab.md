# 0002 · Dedicated browser lab

The first live workflow connects a browser to a tiny store shipped with BloodSuite. The user starts the lab explicitly. A Blood worker listens on a free port on IPv4 loopback. The app supplies the page, its style sheet and a browser-side script from the same origin. The script sends a request only on a user action.

## Data boundary

- Only predefined store routes are registered. No upstream proxy, name lookup, certificate installation or browser profile changes are involved.
- Require the listener's exact numeric Host. Check the caller's Origin for writes, the lab header and fetch metadata when present. Do not opt in to cross-origin access. Serve the assets with a restrictive content security policy.
- The HTTP application passes just the method, path and UTF-8 body to the desktop. It discards unrelated browser headers. Recorded requests reconstruct the store's application fields. The history is unsuitable as a byte-exact packet capture.
- The browser is a test client. Every local process with access to this machine may reach its loopback port. Use synthetic data exclusively. No purchase, credential or account belongs to the store.
- Application code and the store are Blood. Browser JavaScript only drives controls on the fixture page. The pinned first-party `http` package declares Clock, Fs, Net, Process, Random and Scheduler as a group. Its manifest also depends on TLS packages. This listener runs plain HTTP/1.1 on loopback and uses none of the pre-alpha TLS implementation.

## Lifetime and limits

The HTTP reactor accepts at most eight connections, with 8 KiB request bodies and a 10 s idle limit. One application request may await a decision at a time. While it waits, other browser requests may queue. The desktop has 90 s to answer before the request expires. A serial number ties a decision to its own request. Stop and shutdown wake a blocked handler. The cart holds at most seven units of Orbit and four of Zenith. It resets on restart.

Keep the store independent of the UI, the transport and filesystem permissions. Test its state transitions, the in-memory HTTP routes and a real loopback round trip separately.
