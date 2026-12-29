# Repeater

Use Repeater to try changes against the built-in Store API. Each tab owns a separate in-memory cart. No pasted server name, archived address or browser session is contacted. The reserved name `store.test` identifies this local model in the reconstructed HTTP view.

![A second run of an edited request in Repeater](../images/repeater.png)

## Start a request

- Press **Ctrl+R** on an exchange in History or on a paused request in the example store. A paused request stays paused and its 90-second deadline continues. Its copy starts with the current cart snapshot. Imported exchanges start with an empty cart.
- Open **Repeater** with **Ctrl+5** and choose **New request** to try a sample. **Ctrl+T** adds another tab. **Duplicate** copies the current draft and cart. **Ctrl+Tab** cycles between tabs.
- **Paste** reads a raw HTTP request from the clipboard. It expects a request line, optional headers and a blank line before the body. The editor takes only the method, origin-form path and body. It omits the original host, query, fragment and headers. Bodies can still contain private data. Use test data.

## Try revisions

1. Send the default order with **Ctrl+Enter**. Two Orbit lamps cost €98.
2. Change the quantity to one and send again. A new item is added, bringing the cart to €147.
3. Switch between responses with **‹** and **›**. **Sent** shows the draft used for that run. **Use request** copies it back to the editor. Browsing old responses never rolls back the cart.
4. Choose **Delay 2 s**, then **Send** and **Esc**. Cancellation leaves the cart and previous responses intact. The timed run uses the draft that existed when you chose Send.
5. Press **Ctrl+W** to close the selected tab. Confirm before discarding changes, a pending request or revision history.

## HTTP/2

Switch protocols with **Ctrl+H**. **Ctrl+I** toggles the frame trace for a completed HTTP/2 request. See [HTTP/2 in Repeater](http2.md) for a two-tab example.

## Store operations

| Method | Path | JSON body |
| --- | --- | --- |
| GET | `/api/v1/catalog` | Empty |
| GET | `/api/v1/products/18` or `/api/v1/products/42` | Empty |
| POST | `/api/v1/cart/items` | `{"productId":18,"quantity":2}` |
| PATCH | `/api/v1/cart/items/18` or `/api/v1/cart/items/42` | `{"quantity":1}` |
| GET | `/api/v1/cart` | Empty |
| DELETE | `/api/v1/cart` | Empty |

Other paths under `/api/v1/` may return 404. The editor accepts up to 8 KiB of UTF-8 body text in a single line. Pasting valid multiline JSON flattens its formatting whitespace. The workspace holds 12 tabs with up to 32 recent runs each. Tabs, revisions and carts are temporary.
