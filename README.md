# BloodSuite

A native Linux workspace for inspecting HTTP exchanges and debugging your own applications. Built in [Blood](https://github.com/anomalyco/blood) with Blood UI.

**Status** · Early development, targeting Linux x86-64. The [roadmap](ROADMAP.md) describes the planned features. See [current progress](docs/progress/CURRENT.md) for what has actually been tested.

[Build and test on Linux](docs/development/linux.md)

![BloodSuite showing a synthetic local store exchange](docs/images/history.png)

## Try the workspace

After building, run `build/bloodsuite --demo` for a synthetic Store API session or `build/bloodsuite path/to/archive.har` to open a local HAR 1.2 log. Use **Ctrl+O** to browse folders or enter a path, **Ctrl+K** for commands, **Ctrl+,** for settings and **Ctrl+Q** to quit.

Filter and sort the history, mark a record or add a note, then switch between raw, formatted, headers and hexadecimal previews. Use **Ctrl+F** to filter, **Esc** to leave the field and **Ctrl+M** to toggle a mark. Arrow keys, Home, End and Page Up/Down navigate the filtered list. Scroll without changing the selection and click its number to return. **Ctrl+1**, **Ctrl+2** and **Ctrl+3** open Home, History and Decoder. The decoder handles UTF-8 text with Base64, hexadecimal or percent encoding. Use **Ctrl+S** to save your work. A successful HAR import replaces the file log. Imports opened from the file browser run in the background. **Cancel import** keeps the path for another attempt. **Esc** returns to the previous tool. Errors and cancellations preserve the existing log. Files passed at launch load before the window opens.

Press **Ctrl+L** in History to [organize requests into collections](docs/guides/collections.md). Add the current request or all filtered matches, then open a collection to search inside it.

Use **Ctrl+I** in History for [connection details and timing](docs/guides/http-details.md). Sort by **Protocol**, search for `h2` to find HTTP/2 exchanges, or inspect individual phases and pseudo-headers.

For [WebSocket messages and server-sent events](docs/guides/streams.md), press **Ctrl+6**. Switch conversations with **Ctrl+Page Up** and **Ctrl+Page Down**, search their contents and inspect binary frames in Hex. The demo includes one conversation of each type.

Drag the divider between Request and Response to adjust the inspector. Theme and divider changes persist in `$XDG_CONFIG_HOME/bloodsuite/preferences.db` or `~/.config/bloodsuite/preferences.db`. The app creates this database only after you change a preference.

File inspection and the decoder work offline. HAR imports are limited to 64 MiB, 100,000 entries and 500,000 headers. Raw views reconstruct the recorded fields, they are not byte-exact network captures. Common sensitive headers and URL parameters are hidden by default. **Bodies, paths and custom headers may still contain secrets.** Inspect the preview before copying it. Do not share real logs in issues.

## Save and reopen a project

Press **Ctrl+S** to [save a local project](docs/guides/projects.md) and **Ctrl+O** to open a `.bsproj` file. Projects keep the full selected log, annotations, collections, filters and Repeater tabs. The original HAR is no longer needed. Sessions stay in memory until you save them.

**Projects are unencrypted and include hidden fields.** Store them in a private directory. Use `./bloodsuite --check-project work.bsproj` to validate a project and see a counts-only summary.

## Debug one endpoint on your local API

Start your development server on IPv4 loopback. Press **Ctrl+4** for **Proxy**, choose a method and enter a path such as `/notes`. Alternatively, open an OpenAPI file and select an operation in **API**. Enter the local server port in **Proxy** and choose **Start Proxy**. Open the copied listener URL in a test browser. You can now pause a real request, edit it and forward it to your separate local server or cancel it before delivery. The **Changes only** rule automatically passes reads.

The [local HTTP Proxy guide](docs/guides/local-proxy.md) covers the test client, limits and failure cases. The session pins one path on `127.0.0.1` and accepts UTF-8 JSON. This is a reverse proxy for local development. System proxy settings, browser profiles and system trust stay untouched.

![Proxy reviewing a JSON request to a local development server](docs/images/local-proxy.png)

## Edit nested JSON

Press **Ctrl+E** on a paused request or a draft in Repeater or API. In [JSON fields](docs/guides/json-fields.md), search for a path, edit one or more values and press **Ctrl+Enter** to apply them to the draft. The request stays paused until you forward it.

## Try a built-in example

In **Proxy**, choose **Try example store**, then **Start browser lab**. In `--demo` the lab setup opens directly with **Ctrl+4**. Open the copied address in a browser on the same machine. Add two Orbit lamps, change the quantity to three in BloodSuite, then press **Ctrl+Enter**. A fresh cart will show €147.

The [browser lab guide](docs/guides/browser-lab.md) covers the self-contained store. No separate server is needed for this example.

## Reuse a request

Press **Ctrl+R** on a History record or a paused request to copy it into [Repeater](docs/guides/repeater.md). Use **Ctrl+Enter** to run the draft, edit its body and send again. Browse previous responses or restore a request with **Use request**. **Ctrl+5** opens Repeater directly.

Each tab uses a private in-memory copy of the example Store API. No request goes to the host named in the original record. Only the method, path and UTF-8 body are carried over. A paused request still needs a decision in Intercept.

Use **Ctrl+H** for [HTTP/2 in Repeater](docs/guides/http2.md). Send a request and toggle **Frames** with **Ctrl+I** to inspect the stream. Multiple tabs can share a connection while retaining independent drafts and carts.

## Validate a local archive

`build/bloodsuite --check-har path/to/archive.har [FILTER]` prints a JSON object with `entries`, `matches`, `load_us` and `filter_us`. It exits with code 0 on success, 1 for a file or format error and 2 for a missing path. It skips the desktop and settings. Avoid putting private search terms in your shell history.

## Work with your own API

Open `build/bloodsuite examples/notes.yaml` or choose a local OpenAPI document with **Ctrl+O**. Press **Ctrl+7** to return to the [API workspace](docs/guides/api.md). Edit a request, choose an example response and press **Ctrl+Enter** to check it locally. **Ctrl+Shift+R** on a matching History row copies its request into an API draft. The original archive stays open.

## Check GraphQL operations

Open `examples/notes.graphql` and `examples/notes-schema.graphql` with **Ctrl+O**. Press **Ctrl+8** to check variables, edit fields and copy the selected operation as JSON. **Ctrl+Shift+G** imports a request from History.

Run `./bloodsuite --check-graphql examples/notes.graphql examples/notes-schema.graphql` in the extracted build to check two queries, a mutation and a subscription against [the supplied SDL schema](docs/guides/graphql.md). The report contains counts only. No server is involved.

## Inspect Protobuf and gRPC

Open `examples/notes.proto` with **Ctrl+O**. Press **Ctrl+9** for RPC, select **Request** or **Response** and encode the sample with **Ctrl+Enter**. In History, **Ctrl+Shift+P** decodes a matching request. Choose **History response** in RPC to inspect a recorded reply.

Run `./bloodsuite --check-rpc examples/notes.proto Watch` to index the [sample service](docs/guides/rpc.md). The offline converters support unary messages, client and server streams, bidirectional streams and bare Protobuf. The conversion commands output message data.

## Check recorded traffic

With a specification open, choose **Check** (**Ctrl+J**) in History to check the selected request and response. Use `./bloodsuite --check-contract examples/notes.yaml notes.har` to check a HAR against a local OpenAPI file. The [JSON report](docs/guides/contract-checks.md) contains counts and source row numbers without exporting request contents. No connection is opened.

## Index a local OpenAPI file

Run `build/bloodsuite --check-api examples/notes.yaml [FILTER]` with the [Notes example](examples/notes.yaml) or a local OpenAPI 3.0, 3.1 or 3.2 YAML or JSON file up to 8 MiB. The optional filter searches methods, paths, summaries and operation IDs. The command returns operation and match counts with timings, without reporting the document's contents. It checks indexing only. Operation-specific details such as schemas and examples are resolved on demand. No URLs are opened.

## Design

- Keep sessions local. No accounts or analytics.
- Preserve the original message when editing a copy.
- Share one inspector across history, browser debugging and API tools.
- Keep the interface responsive on large projects. Test with synthetic data.
- Prefer Blood for application logic. Use maintained native libraries through small, tested interfaces where needed.

## License

[MIT](LICENSE)
