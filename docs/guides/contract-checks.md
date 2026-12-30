# Check recorded traffic against OpenAPI

BloodSuite can check an existing HAR against a local OpenAPI 3 specification. This works offline. It compares all HTTP and HTTPS records by method and path, ignoring the authority, user information and fragment. If several services share routes, use an archive from the service that owns the specification.

## Review one exchange

1. Open a local OpenAPI file and a HAR in either order with **Ctrl+O**. You can also use the History of your local Proxy session.
2. In **History** (**Ctrl+2**), select a record. Choose **Check** or press **Ctrl+J**. The four results below identify the failing part, including a field path when available.
3. Use **↑**, **↓**, **Home** and **End** to browse the current filter and sort order. The number after `#` identifies the source row. New Proxy traffic leaves the review in place until the selected record ages out of the local log.
4. **Copy result** (**Ctrl+Shift+C**) copies one JSON object with the source row number and outcome labels. **Esc** returns to the messages. **To API** (**Ctrl+Shift+R**) opens a matching request for [offline editing](api.md).

![A request includes a read-only ID and the response omits a required ID](../images/contract-check.png)

The check reads recorded query values in memory even while they are hidden. The editor only imports them if you reveal fields first. Diagnostics on screen can include schema field names. The copied result excludes these details. A request cancelled in Proxy or a locally generated error supplies no server status or response evidence.

## Check a complete file

Run the following command from the extracted archive with your own HAR.

```sh
./bloodsuite --check-contract examples/notes.yaml notes.har > report.json
```

The sample specification declares five operations. It describes the expected data and never starts a server. An example file can be replaced with a YAML or JSON definition of your own.

Each exchange receives four checks.

| Part | What is checked |
| --- | --- |
| `parameters` | HTTP method, concrete or templated path, supported path and query parameter rules |
| `request` | Recorded media type, required request body, JSON structure and supported schema rules |
| `status` | Exact status first, then a group such as `2XX`, then `default` |
| `response` | The content defined for that status and media type, with response-specific rules for read-only and write-only fields |

Media types are matched without parameters. Exact declarations take priority over a type range and then `*/*`. A missing type can be inferred from a single declaration, which yields a partial check. A body omitted by a HAR exporter may leave too little evidence to check a required field. A recorded zero length or an explicitly empty body is stronger evidence. Plain UTF-8 and Base64-encoded bodies up to 64 KiB after decoding are supported. HEAD and no-content statuses have separate rules.

The checker evaluates the [supported subset of OpenAPI and JSON Schema](api.md#what-is-checked). It does not evaluate authentication, cookies or arbitrary header schemas. It can check one status even when a different response has an unusable example. Loading a specification never fetches a reference or contacts a server.

## Interpret the report

The JSON contains a format version, an entry count and five exclusive outcome counts. A known mismatch takes precedence over missing evidence for other parts of a matched operation.

| Outcome | Meaning |
| --- | --- |
| `passed` | All four supported checks passed |
| `mismatch` | At least one supported rule was violated |
| `partial` | An operation matched but the available data or supported rules could not resolve every part |
| `unmatched` | No operation matched the recorded HTTP method and path |
| `unavailable` | The record could not be matched, for example a WebSocket URL or an excessive target |

`samples` contains the first 100 nonpassing records, with one-based source entry numbers and fixed outcome labels only. The counts cover the entire input even when `truncated` is true. The report excludes URLs, headers, body values, parameter names, diagnostic text and filenames. Entry numbers and aggregate counts can still reveal information about a session.

| Exit code | Meaning |
| ---: | --- |
| 0 | All records passed and the archive was nonempty |
| 1 | Unreadable or invalid input, processing limit or output error |
| 2 | Incorrect arguments |
| 3 | At least one mismatch |
| 4 | Incomplete, unmatched or empty input with no known mismatches |

Codes 0, 3 and 4 produce a report on standard output. Input errors discard the staged report, including errors discovered after the final entry. The existing HAR limits apply. Batch checks stop between records if processing exceeds one minute.
