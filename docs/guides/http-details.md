# Inspect HTTP versions and timing

Open an exported HAR with **Ctrl+O**. Choose an exchange in History and press **Ctrl+I** or click **Details**. The connection panel and timing graph follow the current selection. Press the shortcut again to return to the message views.

![Connection metadata with the request timing waterfall](../images/http-details.png)

## Protocol and connection

- Click **Protocol** to sort. The table uses the recognized response version, falling back to the request version. The inspector retains the original labels from both sides.
- Filter with `h2` or `HTTP/2` to include common HTTP/2 labels such as `h2c` and `HTTP/2.0`. HTTP/3 has equivalent aliases. These are substring searches over the usual index, so a matching path or note also counts.
- **Connection** is the HAR `connection` value. **Stream** appears only for numeric `_streamId` values. HAR 1.2 does not require stream numbers. A shared connection ID alone cannot establish which streams overlapped.
- For HTTP/2 and HTTP/3 the panel reconstructs pseudo-headers from the method, URL and status. Review **Headers** to see which fields were actually exported. **Reveal fields** includes the URL query in the derived path. Changing the selection masks it again.

## Timing

Read the bars from left to right. **Blocked** is time in the browser queue. DNS lookup and connection establishment can be missing for a reused connection. TLS appears within the connection interval when both durations are present. **Send**, **Wait** and **Receive** cover request transmission, waiting for the first byte and reading the response.

The total comes from the archive and may differ from the sum after rounding or omission of phases. A reported zero has a label and no colored bar. Missing, negative and over-24-hour phases are excluded from the graph. Missing phase timings never turn into simulated measurements.

Run `bloodsuite --demo` and press **Ctrl+I** to inspect a synthetic HTTP/2 example without opening a file.
