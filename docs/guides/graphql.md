# Check GraphQL operations offline

BloodSuite reads an executable GraphQL document and an optional separate schema in the GraphQL schema definition language (SDL). It works on local files. It never queries an endpoint, requests introspection or follows imports.

## Prepare a request in the desktop

1. Start `./bloodsuite examples/notes.graphql` from the extracted archive. Use **Ctrl+O** to open `examples/notes-schema.graphql` too. Either order works. BloodSuite recognises executable documents and SDL by their contents in `.graphql`, `.gql` and `.graphqls` files.
2. Press **Ctrl+8** to return to GraphQL. Choose **CreateNote**. The editor offers `{"input":{"title":"Example"}}` based on the required input fields. Optional fields and variables with defaults are omitted.
3. Edit the JSON directly, use **Paste** for a formatted JSON object or press **Ctrl+E** to edit individual values. Try `{"input":{"title":false}}` and press **Ctrl+Enter**. The diagnostic points to `Variables/input/title`. Reset the draft to restore the example.
4. **Copy source** copies the selected operation with its referenced fragments. **Copy request** (**Ctrl+Shift+C**) checks both the selection and variables before copying a JSON object with `query`, `variables` and, for named operations, `operationName`. A known mismatch leaves the clipboard unchanged. Partial checks still allow copying.

![The FindNote operation, its shared fragment, variables and local schema](../images/graphql.png)

Use **Ctrl+F** to filter by name or operation kind. The arrow keys, Home, End and page keys navigate the results. Each edited operation keeps a separate draft. The editor holds up to 32 changed operations and up to 64 KiB of variables per operation. Loading a schema refreshes untouched examples and keeps your edits. Opening a different operation document prompts before replacing edited drafts. The HAR and OpenAPI workspaces stay open.

## Start with a captured request

Select a GraphQL record in History and press **Ctrl+Shift+G**, or use **From History** in GraphQL. The selected request must contain a single JSON envelope or a raw `application/graphql` document. Plain text and Base64-encoded HAR bodies up to 512 KiB after decoding are supported. Multiple operations in the envelope require a matching `operationName`. Batch arrays and persisted queries missing the actual document are unsupported.

Only the selected operation, its reachable fragments and the variables are transferred. Reset restores the captured variables. Request headers, the URL and GraphQL extensions are omitted. Source comments, literals and variables can contain private text. Inspect them before copying. The combined query and fragments in **Copy request** are limited to 256 KiB. No request is sent and no subscription is opened.

## Check a document from the terminal

Run the following command in an extracted development archive.

```sh
./bloodsuite --check-graphql examples/notes.graphql examples/notes-schema.graphql
```

The example has two queries, one mutation, one subscription and a shared fragment. The schema declares seven types. Each operation is checked independently. The report contains counts only.

```json
{"operations":4,"fragments":1,"schema_types":7,"passed":4,"partial":0,"mismatch":0}
```

Omit the second filename to check syntax and local dependencies without a schema. These operations are counted as partial. No report contains operation names, literals, filenames or field paths.

| Exit code | Meaning |
| ---: | --- |
| 0 | All operations passed the supported checks |
| 1 | Unreadable file, invalid document, unresolved dependency or processing error |
| 2 | Incorrect arguments |
| 3 | At least one operation failed a check |
| 4 | Incomplete checks and no known mismatch |

## What is checked

- The parser handles named and anonymous operations, comments, aliases, arguments, lists, input objects, directives, named fragments and inline type conditions. It rejects duplicate operation names, dangling or cyclic spreads and undeclared variables.
- The SDL index resolves roots, object fields, scalar types, input objects, enums, interfaces and unions. It supports explicit roots and the usual `Query`, `Mutation` and `Subscription` defaults.
- Schema checks cover selected field names, scalar and composite selection rules, arguments, required values, list and nullability wrappers, variable compatibility, input object fields and enum members. A variable default can make a nullable variable valid in a required position.
- Custom scalar coercion and some abstract type overlaps are marked partial. This is a subset of GraphQL validation. Directive semantics, response key merging, schema extensions, server execution rules and authorization are outside these checks. A successful check alone cannot predict a server response.

Each UTF-8 document is limited to 2 MiB, 100,000 tokens and names of up to 128 ASCII characters. A document can contain up to 1,024 operations and 256 fragments. Selection depth, fragment depth, input size and repeated work have separate limits. Use a single SDL file with all definitions available locally.
