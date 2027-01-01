BloodSuite for Linux x86-64 · development build

Extract the complete archive. In the extracted directory run

  ./bloodsuite
  ./bloodsuite --demo
  ./bloodsuite path/to/archive.har
  ./bloodsuite examples/notes.yaml
  ./bloodsuite examples/notes.graphql
  ./bloodsuite examples/notes.proto
  ./bloodsuite work.bsproj
  ./bloodsuite --check-project work.bsproj
  ./bloodsuite --check-rpc examples/notes.proto Watch
  ./bloodsuite --check-api examples/notes.yaml
  ./bloodsuite --check-graphql examples/notes.graphql examples/notes-schema.graphql
  ./bloodsuite --check-contract examples/notes.yaml path/to/notes.har

No installer, elevated privileges or Blood compiler required. This build
targets Debian 13 or a compatible x86-64 system with X11 or Wayland, a
Vulkan driver, FreeType, HarfBuzz, Fontconfig, xkbcommon and XCB. Choose a
Haswell or Zen CPU or newer. The archive includes wgpu-native 29.0.1.1.
It does not include a GPU driver.

Ctrl+O opens the file view. Ctrl+K opens commands. Ctrl+, opens settings.
Ctrl+L in History opens collections. Enter a name to group the selected
request. Add matches includes every filtered result. Open limits History
to the collection. All history returns to the entire log.

Ctrl+I in History shows connection information and timing. Ctrl+6 opens
WebSocket and SSE records from a HAR. Ctrl+4 opens Proxy. Select Try
example store to start the self-contained browser lab. Ctrl+R in History
copies a draft to the in-memory Store Repeater.

To connect your own test API, press Ctrl+4 and choose a method and path,
or select an operation from an OpenAPI file and choose Proxy.
Enter the port of the running server on 127.0.0.1,
start Proxy and open the copied listener URL in a browser. Forward sends
the draft to that one local endpoint. Cancel request stops delivery.
Use only test data. Stop Proxy when finished. No system proxy setup,
certificates or authentication are required.

Ctrl+7 opens the offline API workspace. Load a local OpenAPI 3 file in
YAML or JSON, select an operation and press Ctrl+Enter. Ctrl+Page Down
changes the example response. Use Ctrl+Shift+R on a matching History row
to import its method, path and text body. Reveal query fields in History
first if you want to include them.

Ctrl+9 opens RPC. Load examples/notes.proto with Ctrl+O. Switch between
Request and Response. Ctrl+Enter encodes JSON, Ctrl+Shift+C copies Base64
and Ctrl+Shift+J copies the editor text. With a matching HAR request
selected, Ctrl+Shift+P imports its body. Use History response in RPC for
the reply. Message contents can include private data.

--check-rpc prints counts for a local proto3 schema. --rpc-encode
and --rpc-decode convert JSON and Base64 gRPC messages offline and
print their contents. Add --bare for one plain Protobuf message.
Run ./bloodsuite --help for the argument order.

Ctrl+8 opens the GraphQL editor. Open examples/notes.graphql and then
examples/notes-schema.graphql with Ctrl+O. Ctrl+Enter checks the operation
and its variables. Ctrl+Shift+C copies its JSON request. In History use
Ctrl+Shift+G to import a recorded operation. This workspace is offline.

With an OpenAPI file open, press Ctrl+J in History to check one exchange.
Use arrow keys to browse results. Ctrl+Shift+C copies the row number and
outcome labels. Esc closes the check. Hidden query values are checked
locally and excluded from the copied result.

--check-contract writes a counts-only JSON report with up to 100 sample
row numbers and result labels. Exit 0 means all supported checks passed.
Exit 3 indicates mismatches. Exit 4 indicates incomplete or empty input.
Exit 1 is an error and exit 2 indicates incorrect arguments.

Ctrl+E opens JSON fields in Proxy, Repeater and API. Ctrl+F finds a path.
Ctrl+Enter applies changes to the draft. Esc discards them. Sending or
forwarding the draft is a separate action.

Ctrl+S saves a .bsproj snapshot of the current History log and Repeater
tabs. Ctrl+O opens it. Snapshots include hidden headers, credentials,
queries and bodies in plain text. Choose a private directory. Unsaved
changes are lost when you quit. No listener or request is restarted.

--create-project INPUT.har NEW.bsproj imports a local HAR without
overwriting a file. --check-project reads it and prints counts only.

An archive can contain private information.
Inspect any text before copying or sharing it. This is an experimental
build for local development. Use synthetic data when evaluating it.

The source revision is recorded in REVISION. The code and license notices
are available at https://github.com/wen3x/BloodSuite.
