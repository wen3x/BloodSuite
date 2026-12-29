BloodSuite for Linux x86-64 · development build

Extract the complete archive. In the extracted directory run

  ./bloodsuite
  ./bloodsuite --demo
  ./bloodsuite path/to/archive.har
  ./bloodsuite examples/notes.yaml
  ./bloodsuite --check-api examples/notes.yaml

No installer, elevated privileges or Blood compiler required. This build
targets Debian 13 or a compatible x86-64 system with X11 or Wayland, a
Vulkan driver, FreeType, HarfBuzz, Fontconfig, xkbcommon and XCB. Choose a
Haswell or Zen CPU or newer. The archive includes wgpu-native 29.0.1.1.
It does not include a GPU driver.

Ctrl+O opens the file view. Ctrl+K opens commands. Ctrl+, opens settings.
Ctrl+I in History shows connection information and timing. Ctrl+6 opens
WebSocket and SSE records from a HAR. Ctrl+4 opens the optional local
browser lab. Ctrl+R copies a draft to Repeater. The browser lab and
Repeater run a built-in example API and never contact an imported host.

Ctrl+7 opens the offline API workspace. Load a local OpenAPI 3 file in
YAML or JSON, select an operation and press Ctrl+Enter. Ctrl+Page Down
changes the example response. Use Ctrl+Shift+R on a matching History row
to import its method, path and text body. Reveal query fields in History
first if you want to include them.

History stays in memory. An archive can contain private information.
Inspect any text before copying or sharing it. This is an experimental
build for local development. Use synthetic data when evaluating it.

The source revision is recorded in REVISION. The code and license notices
are available at https://github.com/wen3x/BloodSuite.
