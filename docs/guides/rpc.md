# Inspect Protobuf and gRPC locally

BloodSuite reads one self-contained proto3 schema using Blood's `proto.gen` front end and `proto` wire codecs. It never follows imports, contacts a server or writes generated source. Each method has a separate input and output type. Streaming can apply independently to the client and server.

## Work in the RPC tab

1. Open `examples/notes.proto` with **Ctrl+O** or run `./bloodsuite examples/notes.proto`. **Ctrl+9** returns to the editor. Search with **Ctrl+F**, leave the search field with **Esc** and use the arrow keys to select a method.
2. Select **Find**, **Request** and **gRPC**. The schema shows each field number, JSON name, original name and type. Change the sample directly or press **Ctrl+E** to edit a field. **Paste JSON** accepts formatted input.
3. Press **Ctrl+Enter** to encode the draft, then switch between **Schema**, **Decoded** and **Hex**. **Ctrl+Shift+C** copies the binary result as Base64. **Ctrl+Shift+J** copies the JSON editor text, including any unvalidated edits.
4. Choose **Watch** and **Response** for an array of messages. Switch to **Protobuf** for a single message without the gRPC prefix. Each method, direction and framing has an independent draft. **Reset** restores the generated example.

![A pair of decoded Watch responses in the RPC editor](../images/rpc.png)

### Inspect a recorded call

Open a HAR and its matching schema in either order. Select a row in History and press **Ctrl+Shift+P** for the request. You can also switch to **RPC** and choose **History request** or **History response**. An edited draft with different content requires a second click or shortcut. The original archive stays unchanged.

BloodSuite matches an exact POST method path such as `/notes.v1.Notes/Watch`. It reads the chosen side's recorded body and its media type. Use `application/grpc` or `application/grpc+proto` for framed messages and `application/protobuf` or `application/x-protobuf` for bare Protobuf. The HAR payload may have `encoding` set to `base64`. Headers, URL parameters and the other body stay out of the editor. **Message fields themselves can contain sensitive data.** Only copy data you intend to put on the system clipboard.

**Paste Base64** also opens a recorded binary message. While the status reads **Original bytes**, copying Base64 preserves the exact bytes, even after switching methods. Editing JSON or pressing **Encode** replaces that representation. There is room for 32 imported or edited drafts in memory. Closing the schema or quitting ends the session. Hex shows the first 4 KiB and Decoded shows up to 32 KiB. Copies use the full current value.

## Try the bundled schema in the terminal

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
