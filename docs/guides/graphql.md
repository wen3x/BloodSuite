# Check GraphQL operations offline

BloodSuite reads an executable GraphQL document and an optional separate schema in the GraphQL schema definition language (SDL). It works on local files. It never queries an endpoint, requests introspection or follows imports.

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
