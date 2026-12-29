# WebSocket and server-sent events

Open an exported HAR through **Ctrl+O**. Select a row marked **WS** or **SSE** and press **Ctrl+6**. To try both formats without a file, run `bloodsuite --demo` and press **Ctrl+6**.

![A synthetic WebSocket history with an evicted prefix and one skipped message](../images/streams.png)

## Inspect a conversation

- Use the arrows beside the channel count or **Ctrl+Page Up** and **Ctrl+Page Down** to switch conversations. The list follows the original archive order.
- **Ctrl+F** searches the current conversation by name, SSE ID and recorded payload. Choose **Sent** or **Received** to filter WebSocket messages by direction. **Esc** leaves the search field.
- Click a row or press **Up**, **Down**, **Home**, **End**, **Page Up** or **Page Down** to move through messages.
- **Pretty** formats JSON when possible. **Raw** shows the exported text. **Hex** displays decoded bytes, including binary WebSocket payloads. **Copy** writes the current preview to the clipboard. Treat payloads as private.
- **History #…** returns to the HTTP exchange. Filters that exclude that exchange are cleared. The original archive stays unchanged.

## What the file needs to contain

For WebSocket, BloodSuite reads the Chrome-style `_webSocketMessages` array on an entry. This extension is optional. The inspector distinguishes an empty array, a missing conversation and an unsupported message format. `type` supplies the direction. `time` is displayed in seconds as supplied. Non-text opcodes with numeric values use the Chrome Base64 convention. If decoding fails the original text remains available in Raw.

For SSE, the response needs `text/event-stream` in its MIME type or Content-Type header and a recorded body in UTF-8 or Base64. Each blank line completes a block. A block with a data field produces an event. Multiple data lines join with newlines. An ID persists until replaced or cleared. A valid retry value is the recommended reconnect delay in milliseconds. A partial tail is marked and never presented as a complete message.

Viewing a file does not open connections or reconnect to the recorded host. Exports from some browsers contain only the handshake or omit still-open streams.

## Retention

Each conversation keeps its most recent 2,048 messages within 2 MiB of text, including names and IDs. Older messages removed by these limits count as **evicted**. Malformed messages, payloads over 64 KiB and names or IDs over 512 bytes count as **skipped**. The complete HAR has a separate limit of 100,000 retained stream messages and 64 MiB of retained stream text across all entries. Text previews are bounded at 32 KiB and hex previews at 4 KiB of decoded data.
