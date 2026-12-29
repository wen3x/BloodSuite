# Local HTTP/2 in Repeater

Use **Ctrl+H** or **HTTP/2** in a Repeater tab. The highlighted button selects HTTP/2. Copying an HTTP/2 entry from History selects it automatically. Both ends of this connection run in memory. They never contact the address in an archive. The browser lab continues to use HTTP/1.1.

Press **Ctrl+Enter** to send. **Sent** shows the pseudo-headers, ordinary headers and body decoded by the local peer. **Frames** or **Ctrl+I** shows the connection and stream numbers, frame payload lengths and flags, followed by the decoded request and response fields. The arrows point to the server (→) and back to the client (←). The trace omits the connection preface, connection-wide control traffic and payload contents. **Copy** above the response copies the selected representation. **Copy** above the request uses a pasteable HTTP/1.1 envelope even when sending over HTTP/2.

![HTTP/2 DATA and HEADERS frames decoded in Repeater](../images/http2.png)

## Overlap two requests

1. Start a new tab with **Ctrl+T**, enable HTTP/2, set **Delay** to two seconds and choose **Duplicate**.
2. Return to the first tab. Send, switch to the duplicate and send there while the first is still waiting. The duplicate inherits the draft, cart and protocol. Its delay starts off.
3. Check both **Frames** views. On a fresh connection, the first request uses stream 1 and the second uses stream 3. The second response can arrive before the first. Each tab still owns a separate cart.
4. Start another delayed request. Press **Esc** to reset only that stream. Closing its tab with confirmation has the same effect. Previously received revisions remain unchanged when a request is cancelled.

The elapsed time starts at submission and includes the selected delay, UI scheduling and local processing. It does not measure internet latency. For archived browser measurements, see [HTTP timing](http-details.md).

## Implementation

Blood's `http.H2Conn` exchanges the client preface, settings, HPACK-compressed fields and DATA frames over byte buffers. The server defers the Store operation until the reply is requested. A cancellation sends `RST_STREAM(CANCEL)`. The modified cart becomes visible only after the client has received and checked the matching response. The connection supports twelve concurrent streams. An idle connection is periodically replaced after repeated resets.
