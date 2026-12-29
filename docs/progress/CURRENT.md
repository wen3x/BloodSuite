# Current work

M0 baseline verified. The native shell runs on Debian 13 x86-64 with Blood 0.0.26, Clang 19 and wgpu-native 29.0.1.1.

- Verified PNG rendering through Mesa software Vulkan, then opened a separate X11 window under Xvfb and closed it with a pointer click. The UI native host exercises the FFI boundary.
- Tested shell layout, virtual list ranges over 100,000 rows, multiline UTF-8 edits, stale revisions, undo and redo.
- Tested SQLite migration idempotence, parameter binding and preference recovery after closing and reopening a temporary database.
- A clean Linux CI run built and rendered the shell. Run `scripts/verify --render` after setup.

M1 and M2 overlap in the first working workspace. File paths and `--demo` open the history. Ctrl+O was verified with an actual X11 key sequence, including typing and importing a synthetic HAR. The inspector, filters, sorting, annotations, text decoder and basic navigation are wired. The file browser accepts paths and folder navigation. Settings restore the theme and inspector divider position from SQLite. X11 testing included dragging to 57%, changing to the light theme, reopening the app and resizing to 820 × 560. The keyboard and wheel now navigate a bounded slice of the history and retain the selection during sorting.

A single Blood worker imports local files selected through Ctrl+O. It stages the history privately and publishes it only after the full document validates. Progress and cooperative cancellation are checked every 128 records. A file read and the initial JSON document scan can still run to completion after cancellation. A generation check prevents that work from replacing a newer session. CLI imports remain synchronous for deterministic headless operation.

X11 smoke testing included opening a 100,000-entry synthetic file, cancelling, immediately importing a different file and successfully opening the original large file afterwards.

M3 now has an opt-in HTTP/1.1 listener for the [local browser lab](../guides/browser-lab.md). A clean headless Chromium session opened the page served by the X11 app. We edited an Orbit order from two to three units and copied the modified raw request. Ctrl+Enter returned 201 with €147 in the browser. Cancelling Zenith returned 499 and the cart stayed at €147. In Changes only mode a GET completed automatically. Off mode let a POST through, producing €239. The original quantity of two remained available in History. Restarting bound a new port with an empty cart. Quitting with an outstanding request exited cleanly.

The lab is limited to one waiting request and a local store. It records reconstructed HTTP fields. It does not configure a general browser proxy.

M4 introduces [Repeater](../guides/repeater.md) for the in-memory Store API. Verified on X11 at 1230 × 812 and 820 × 560. Copied a History request with Ctrl+R, sent it, changed the quantity, sent again and restored the earlier request. The second response remained available after cancelling a delayed send. Clipboard paste, duplication, tab switching and the close prompt were exercised in the native window.

M5 begins with [protocol details](../guides/http-details.md) for local archives. The HTTP version column, aliases, connection and optional stream ID, derived pseudo-headers and timing chart work on HARs. Tested the demo with Ctrl+I at 1230 × 812 and 820 × 560. Checked that filtering to two HTTP/2 rows and moving between them refreshes both panels. The graph excludes unreported phases and keeps TLS within connect when recorded together.

The [local HTTP/2 client and fixture server](../guides/http2.md) in Repeater use Blood's protocol library over memory buffers. Tests cover overlapping streams with out-of-order completion, RST_STREAM, per-stream isolation, twelve pending bodies at the editor limit, flow-control credit and connection renewal. The desktop tests cover cancellation and closing a tab while another response arrives. The frame inspector was exercised under X11 at both target window sizes. These tests cover protocol handling within the application. They do not establish interoperability over a network or TLS.

M6 adds [Streams](../guides/streams.md) for Chrome-style WebSocket exports and UTF-8 or Base64 SSE responses. On a generated HAR, X11 displayed messages 805 through 2852 with 804 older messages evicted and one malformed message skipped. Verified binary bytes, channel switching, filtering and jump to History, including a missing stream and a truncated SSE tail. A simulation of two eight-hour event sources at 20 messages per second produced 576,000 events per queue and 479 SSE reconnects. The measured post-warmup RSS of the isolated test driver was 5,548–5,584 KiB. The driver uses synthetic events and excludes the renderer. See [the reproduction guide](../development/linux.md).

M7 includes an [offline OpenAPI workspace](../guides/api.md). A native X11 session opened the supplied Notes schema, displayed 201 and 422 examples, identified a missing required field and restored successful runs. Search, navigation and confirmation before transferring a HAR request were checked at 820 × 560. The copied request contained the original body and its UTF-8 byte length, without cookies or a masked query. The API and HAR remain independent. Run `scripts/test-api` after building to exercise this path under Xvfb.

M7b has a [working local HTTP Proxy](../guides/local-proxy.md) for a selected path from OpenAPI. An independent loopback server saw a single POST with the edited JSON and an 18-byte UTF-8 body. Cancelling a second request returned 499 without a second delivery. The native client test checked automatic reads, a stopped listener, restart, redirects, excessive and malformed replies and a slow API. Chromium exercised the page served by the listener in a separate test. The browser received the edited data from the external development server. The store remains an optional fixture.
