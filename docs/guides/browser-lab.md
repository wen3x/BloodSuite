# Try Intercept with the local store

BloodSuite includes a small example store for testing the full path from browser to request editor to response. Its cart lives only in the current lab. No system proxy, extension or certificate setup is necessary. Use synthetic data.

1. Launch BloodSuite. Open **Proxy** with **Ctrl+4**, choose **Try example store** and then **Start browser lab**. In demo mode the store setup is already selected.
2. Choose **Copy URL** and paste the address into a browser on the same machine. The listener binds to `127.0.0.1` on a free port. Leave the app running.
3. In the browser, choose **Add to cart** under Orbit. Leave the default quantity of two. The store waits for BloodSuite.
4. In Proxy, change the body to `{"productId":18,"quantity":3}`. The original request remains visible. **Reset** restores it. **Copy** copies the current draft with a recalculated byte length.
5. Choose **Forward** or press **Ctrl+Enter**. In a fresh cart the page shows HTTP 201 and a total of €147. Forwarding the original would have added €98.
6. Send another request. **Cancel request** returns HTTP 499 and leaves the cart unchanged. A request still paused after 90 seconds expires with HTTP 504.
7. Open **History** in the lab. For an edited exchange, **Show original** and **Show edit** switch between versions. The browser lab retains the latest 1,000 exchanges separately from the imported HAR. Switch between them using **File log** and **Local log**.
8. **Stop lab** closes the listener. Restarting creates a fresh cart and may select a different port. Copy the new address.

![BloodSuite editing an order before the store receives it](../images/intercept.png)

![The resulting total returned to the browser](../images/browser.png)

## Decide what to pause

| Mode | Behavior for the next Store API request |
| --- | --- |
| All requests | Wait for a decision on every API operation |
| Changes only | Let reads pass and pause POST, PATCH and DELETE |
| Off | Complete requests immediately and keep recording |

Changing the mode leaves a request already on screen paused. One request waits at a time. Other calls may queue while it waits. Static assets never enter the editor.

## Limits

The example profile handles its own store only. To connect a separate local development API, see [Local HTTP Proxy](local-proxy.md). The method, store path and UTF-8 body can be edited. The app reconstructs the relevant headers and ignores personal browser headers. It cannot attach to unrelated browsing sessions. See the [design and data boundary](../decisions/0002-local-browser-lab.md).
