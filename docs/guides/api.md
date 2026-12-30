# Work with an OpenAPI file

Open a local OpenAPI 3.0, 3.1 or 3.2 YAML or JSON file using **Ctrl+O** or pass it at launch. Try `./bloodsuite examples/notes.yaml` in the extracted development archive. The API workspace and HTTP History keep separate data. Press **Ctrl+7** to return to API.

## Test a request locally

1. Select **Create a note** in the sample. The editor uses the schema to prepare a request, skipping the read-only ID. **Copy** under Request copies the method, relative path, selected content type, byte length and body.
2. Press **Ctrl+Enter** or choose **Run mock**. The inspector shows the selected response, initially **201** in this example. The example is independent of the edited request body. It does not update a server or a database.
3. Edit the body to `{}` and run again. The diagnostic `Body/title is required` identifies the missing field. Nested errors use slash-separated paths and zero-based array indices. Unsuccessful checks do not add runs.
4. **Paste body** accepts a single line of text or a complete JSON document, including formatted JSON from the clipboard. For a multiline document it removes only formatting whitespace outside strings. Long IDs, numeric notation, repeated keys and escape sequences are preserved. The inspector shows a formatted preview.
5. The arrows beside the status, **Ctrl+Page Up** and **Ctrl+Page Down** switch between defined responses. Restore a valid body, select **422** and run to inspect the error example. **Copy body** copies the original example text.
6. Use the arrows beside the run count to restore earlier successful requests and their selected responses. **Reset** restores the generated draft. The session keeps up to 32 successful runs shared across operations, and up to 32 edited operations. Closing the API discards them. Changes are never written back to the file.

Use **Ctrl+F** to search methods, paths, summaries and operation IDs. Press **Esc** to leave the search field. Use arrows, **Home**, **End** and the page keys to move through a large list. A dot marks an edited draft.

![Notes operation with a generated request and example response](../images/api.png)

To try the selected path with your own local development server, choose [Proxy](local-proxy.md). It requires a local port and a separate action to start a listener. **Run mock** always stays offline.

## Use a request from History

Open the API and a HAR in either order. Use **Ctrl+J** in History to [check both sides of a recorded exchange](contract-checks.md#review-one-exchange) without modifying the current API draft.

Select a History row and choose **To API** or press **Ctrl+Shift+R**. The app matches the HTTP method and path, preferring a literal path over a template. It ignores the original server and headers. Query parameters are omitted while **Mask fields** is in effect. Use **Reveal fields** before transferring to include the query. A second action confirms replacement of an existing edited draft. Unmatched operations and invalid bodies leave existing drafts intact.

Review paths, query values, examples and bodies before copying. They can contain private information. No credentials are required. The offline workspace never calls a URL in the specification or the archive.

## What is checked

- Up to 8 MiB per file, 4,096 operations, 128 path and query parameters per operation, an 8 KiB target, 64 KiB per body and 32 responses with up to 1 MiB of example text in all.
- Same-document references are resolved lazily. Request and response content selection prefers JSON, then structured JSON media types, then text. The first inline example or named example value is used when available. External references and external example URLs are never fetched.
- The editor checks scalar path and query parameters, JSON syntax, duplicate keys, required fields, read-only and write-only fields, type and nullability, scalar constants and enums, numeric ranges, string and array lengths, extra properties and bounded schema alternatives.
- This is a subset of OpenAPI and JSON Schema. Unimplemented constraints include regular expressions, format validation and complex parameter serialization. Some checks are marked **Partial**. Initial values derived from a schema can need editing. Generated examples are suggestions. **Run mock** never claims conformance of a live service.

## Command line

`./bloodsuite --check-api examples/notes.yaml replaceNote` prints counts and timings only. The sample contains five operations and the filter matches one. This checks indexing and search. Use the desktop for individual operation details.
