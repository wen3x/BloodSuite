# Local HTTP Proxy

BloodSuite can sit between a test client and **one endpoint on your own local development API**. This is a reverse proxy for JSON over HTTP/1.1. You choose the concrete path and local port. An explicit listener address connects a test client to that endpoint. No system or browser proxy configuration is needed.

## Start a session

1. Start your development server on IPv4 loopback. Keep its port number handy. Use synthetic data on an endpoint that does not require credentials.
2. Press **Ctrl+4** to open **Proxy**. Choose a method and type one path such as `/notes` without a query string. If a specification is already open, choose **Enter path** to use a single method. Press Enter in the path field to move to the port.
3. For multiple methods on the same path, open your local OpenAPI 3 file with **Ctrl+O**, select the operation in **API** and choose **Proxy**. Fill in a concrete path such as `/notes/42` in API for a template such as `/notes/{id}`. The bundled `examples/notes.yaml` describes GET and POST on `/notes`. It supplies examples without starting a server.
4. Enter the port of your running development server in **Proxy** and choose **Start Proxy**. The first request will pause.
5. Choose **Copy URL** and open the address in a dedicated local browser. BloodSuite serves a small client at this address. Select a method, enter a JSON body or query and press **Send request**. The editor starts empty apart from `{}`. Your API examples are never embedded in the page.
6. The desktop shows the original request beside an editable draft. **Copy** copies reconstructed application fields. **Reset** reverts edits. **Forward** or **Ctrl+Enter** releases the draft once. **Cancel request** returns 499 to the client without sending the request to your server.
7. Open **History** to compare the original and the edit. If you also imported a HAR, switch between **Local log** and **File log**. Stop the listener before changing the port or endpoint.

![Paused request with a changed JSON field beside the original](../images/local-proxy.png)

## Use a native test client

Send a request to the exact URL copied from the desktop, with the header `X-BloodSuite-Local: 1`. For a nonempty JSON body set `Content-Type: application/json`. The marker identifies an intentional test request. It is not a secret or an authentication mechanism. A normal browser navigation opens the client page.

The browser client sends same-origin requests. Requests from unrelated web origins, unsupported methods and changes of destination are rejected. The proxy constructs new request headers and lengths on the local hop. It never forwards cookies, unrelated headers or the client marker. Do not send sensitive information in a path, query or body.

## What to expect

- **All requests** waits for each decision. **Changes only** passes reads automatically. **Off** continues recording with no pause. The selected rule applies to the next request.
- One active request at a time. Other calls may queue. Waiting decisions expire after 90 seconds. Stopping a listener cancels an unreleased request. A request already delivered to the API cannot be recalled.
- The manual profile allows one method. A profile loaded from OpenAPI allows all supported methods declared on the chosen path. Supported methods are GET, POST, PUT, PATCH and DELETE. The path is fixed before the listener starts. Path segments accept unreserved ASCII. The prefix `/__bloodsuite/` is reserved for the console. A query may change on each request. Request targets are limited to 2 KiB. GET and DELETE have no body. Other methods accept empty bodies or up to 8 KiB of UTF-8 JSON.
- The server address is always `127.0.0.1` on a selected port from 1024 to 65535. Server URLs, DNS, authentication, TLS interception, tunnels and redirects are not used. The connection to your application has a separate four-second total deadline. It accepts empty responses or JSON up to 64 KiB.
- History labels **Proxy error** and **Cancelled** separately from an API that returns the same status. The API response keeps its normalized JSON media type for inspection. A 502 or 504 after release may mean the server processed the request but its response did not arrive in time or was unusable. Check the development server's own records before trying again. BloodSuite does not retry writes.
- This test profile is intended for use on a trusted local machine. Another local process can reach the listener while it is running. Stop it when finished.

To explore the editor without running a server, use [offline examples](api.md) or select [Try example store](browser-lab.md).
