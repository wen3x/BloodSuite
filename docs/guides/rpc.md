# Inspect Protobuf and gRPC locally

BloodSuite reads one self-contained proto3 schema using Blood's `proto.gen` front end and `proto` wire codecs. It never follows imports, contacts a server or writes generated source. Each method has a separate input and output type. Streaming can apply independently to the client and server.

## Try the bundled schema

Run these commands from the extracted archive.

```sh
./bloodsuite --check-rpc examples/notes.proto Watch
printf '%s' '{"id":"42","includeLabels":true}' > lookup.json
./bloodsuite --rpc-encode examples/notes.proto /notes.v1.Notes/Find request lookup.json > lookup.b64
./bloodsuite --rpc-decode examples/notes.proto /notes.v1.Notes/Find request lookup.b64
```

The index prints counts for one service, five methods, four messages and one enum. It reports one match for `Watch`. Its filter searches method paths and input and output types. The index never prints those names. The two conversion commands **write message contents** to standard output. Use them with test data.

The example encodes as `AAAAAAQIKhAB`. Decoding it gives `{"id":"42","includeLabels":true}`. The first five bytes are the gRPC compression flag and a four-byte big-endian size. Pass `--bare` as the last argument to both commands to work with a single Protobuf message without a gRPC header.

| Command | Input | Standard output |
| --- | --- | --- |
| `--check-rpc FILE.proto [FILTER]` | Local schema | JSON counts |
| `--rpc-encode FILE.proto METHOD DIRECTION INPUT.json [--bare]` | UTF-8 JSON | Standard Base64 |
| `--rpc-decode FILE.proto METHOD DIRECTION INPUT.b64 [--bare]` | Standard Base64, optionally wrapped with LF or CRLF | Compact JSON |

Use either `request` or `response` for the direction. Method paths are case sensitive. Exit 0 indicates success, 1 indicates an input, conversion or output error and 2 indicates incorrect arguments. A malformed message produces a diagnostic on standard error and no partial result.

## Streams

Use one JSON object on a unary side and an array on a streaming side. A stream of two responses for `/notes.v1.Notes/Watch` can be written as follows.

```json
[{"id":"42","content":{"title":"First"}},{"id":"43","content":{"title":"Next"}}]
```

An empty array is an empty stream. An empty object represents one message with default values. The supported format contains consecutive uncompressed gRPC frames only. Exclude HTTP/2 headers, trailers and gRPC-Web framing.

## Values and limits

- A schema may be up to 512 KiB. Each conversion accepts up to 64 KiB of JSON and 64 KiB of binary input or output. A Base64 text file is limited to 90,000 bytes. A stream may contain up to 128 messages.
- Use the schema's field names or their JSON names. The decoder writes JSON names. Non-present fields are omitted. Optional values and oneof members retain explicit defaults.
- Use decimal strings for 64-bit integers. Integer literals are read without a floating-point conversion. Floats accept finite values and the strings `NaN`, `Infinity` and `-Infinity`. Bytes use standard Base64 and enum values can be symbolic or numeric.
- Repeated values are arrays and maps are objects. A JSON null leaves the corresponding field unset. Duplicate names, multiple oneof members, unknown fields, ambiguous singular wire values and malformed frames are rejected. This strict subset does not implement every ProtoJSON coercion or all well-known types.
- Decoding and re-encoding preserves the represented values within this subset. Map ordering, field ordering, packed form and omitted defaults can change the bytes. Keep the original capture when exact bytes matter.
