# Linux x86-64 development

Target Debian 13 on a Haswell or Zen CPU or newer. Install the following system packages with your distribution's package manager.

```sh
apt-get install ca-certificates curl git unzip clang-19 lld-19 libc6-dev libwayland-dev \
  libxcb1-dev libxcb-randr0-dev libxkbcommon-dev libfreetype-dev libharfbuzz-dev \
  libfontconfig-dev libvulkan1 mesa-vulkan-drivers fonts-dejavu-core
```

From the repository root, as your regular user:

```sh
scripts/bootstrap-linux
scripts/verify --render
build/bloodsuite
```

The bootstrap script downloads Blood 0.0.26 and wgpu-native 29.0.1.1 from their upstream releases, checks SHA-256 digests and extracts them in `.local/`. The native compiler wrapper must be located in the same prefix as the GPU headers. Keep the checkout in place while running a development build. The executable references the local wgpu library.

For individual commands:

```sh
export PATH="$PWD/.local/blood:$PATH"
export BLOOD_CC="$PWD/.local/bin/wgpu-clang"
blood --frozen test
blood --frozen build --dev desktop.main -o build/bloodsuite
```

`--render` writes `build/smoke.png` without a display. For a software-rendered test on Debian 13, set `VK_DRIVER_FILES=/usr/share/vulkan/icd.d/lvp_icd.json`. A successful headless test alone does not establish that the Linux display server works. Test the native window separately under X11 or Wayland.

If using a custom Clang installation, keep the compiler wrapper in its `bin/` directory, compiler resource headers under `lib/clang` and development headers in `include/`. Blood verifies these paths for native dependencies. A user-supplied `BLOOD_CC` takes precedence in `scripts/verify`.

## Portable development build

A successful [Linux workflow](https://github.com/wen3x/BloodSuite/actions/workflows/linux.yml) keeps a downloadable development archive and checksum for seven days. Extract the workflow artifact, run `sha256sum --check ./*.tar.gz.sha256`, unpack the tarball and launch `./bloodsuite --demo` from the extracted directory.

To build that archive locally, install `patchelf` and run `scripts/package-linux` after verification. This produces a revision-labelled tarball and SHA-256 file under `build/`. The binary looks for wgpu-native relative to its own location. Extract the entire folder before launching. The packaged runtime targets Debian 13 or a compatible system. It still requires a display, a Vulkan driver, Wayland/X11 libraries, FreeType, HarfBuzz and Fontconfig.

For an optimized build, replace the development executable with `blood --frozen build desktop.main -o build/bloodsuite` using the environment above, then repeat the smoke and packaging checks. The `dev` suffix means a development snapshot, independent of compiler optimization level.

## Reproduce the import benchmark

With a fresh build and Python 3, run `scripts/bench-har` at the repository root. Add `--runs 5 --sizes 1000 10000 100000` to change the sample. The script generates deterministic HARs in a temporary directory, starts a new process per sample and verifies both the imported count and the expected matches for `items/9`. Python is only a development dependency for this script.

For a paired comparison, keep a copy of the previous development executable and run `scripts/bench-har --compare build/previous --exe build/bloodsuite --runs 5`. Each trial runs both programs against identical bytes and alternates the order. The script prints each executable’s SHA-256 and checks both result counts.

On an AMD EPYC 9V74 Linux guest with a two-core CPU quota and 8 GiB of RAM, the following medians compare five paired trials with Blood 0.0.26 development builds. The baseline was `2da838f`. The updated parser walks the HAR envelope incrementally and collects each entry’s metadata in one pass.

| Entries | HAR bytes | Baseline load | Updated load | Baseline filter | Updated filter |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10,000 | 2,827,817 | 229.66 ms | 175.33 ms | 2.70 ms | 3.10 ms |
| 100,000 | 28,477,817 | 2,940.78 ms | 1,457.83 ms | 46.89 ms | 31.13 ms |

The updated 100,000-row load ranged from 1.30 to 1.83 seconds. One filter sample took 261.37 ms, over the 250 ms target. The filter implementation was unchanged. These guest measurements include scheduling variation.

The monotonic timer covers reading, decoding, indexing and the first pair of previews. Filtering covers one substring search over the resulting history. Process startup, window setup, rendering and persistent project storage are outside the timed interval. Real browsers can produce much larger or more deeply nested entries.

## Native archive checks

Run `scripts/test-streams` with Python 3, Xvfb, xauth, xdotool and xclip. This generates a temporary HAR containing a WebSocket conversation longer than the retention window, an SSE body in Base64 and a handshake without recorded messages. The test starts a fresh X server, exercises the native inspector, verifies the clipboard and returns to HTTP History at 820 × 560. It does not start a browser.

## Persistent projects

Run `scripts/test-project` to verify versioned snapshots, mode 0600 under a permissive umask, refusal to follow links or overwrite existing CLI output, corrupt input and counts-only reports. `scripts/test-project --large` repeats the test on 100,000 synthetic rows. Run `scripts/test-project-editor` to save a filtered collection, a marked and annotated request and two tabs in X11, remove the source HAR, start a new process and verify restoration and a confirmed overwrite. Set `BLOODSUITE_PROJECT_LARGE=1` for the same X11 test on 100,000 rows.

On Debian 13 x86-64, a development build imported the same 100,000-row `large.har` fixture with both formats. Five fresh processes per build ran `--check-project` in alternating first/second order. The table measures in-process load and index time (`load_us`) with a warm filesystem cache. It excludes UI startup. Timing depends on the machine, build and capture shape.

| Project format | Bytes | Five loads in seconds | Median |
| --- | ---: | --- | ---: |
| 1 | 66,889,154 | 3.116, 3.137, 4.411, 3.432, 4.018 | 3.432 s |
| 2 | 42,489,154 | 1.987, 2.776, 2.731, 2.798, 2.239 | 2.731 s |

The version 2 reader also reopened the earlier 100,000-row version 1 file. The separate large X11 test included an additional save with the collection and three Repeater revisions.

Run `scripts/test-collections` to check grouping, filtered bulk additions, duplicate handling, selection and deletion under Xvfb at 820 × 560.

## Native schema editors

Run `scripts/test-rpc-editor` after building to exercise field editing, framed and bare Protobuf, clipboard round trips, search, validation and importing both sides of a recorded call under Xvfb.

Run `scripts/test-rpc` with Debian’s `protobuf-compiler` package to compare encoded bytes against `protoc` and decode independent wire fixtures in all four streaming modes. This dependency is only for interoperability tests.

Run `scripts/test-graph-editor` for a native X11 walkthrough of local schema attachment, filtering, variable editing, validation and importing a recorded operation at the compact window size.

Run `scripts/test-graphql` for the supplied SDL example pair, missing schema, mismatches and invalid input. When BLOODSUITE_TEST_APP points to an extracted archive, this test uses the packaged examples.

Run `scripts/test-contract` to check CLI exit codes, aggregate counts and report privacy. Use `scripts/test-review` for the X11 walkthrough of filtered History, verdicts in the clipboard and transfer to an API draft. Both use an in-memory fixture written to a temporary HAR.

The same X11 setup supports `scripts/test-api`, which opens `examples/notes.yaml`, tries different response examples, restores a previous run and copies an entry from a freshly generated HAR while its query is hidden.

## Local HTTP Proxy integration

Run `scripts/test-proxy` after building the desktop. It runs a Python test server separate from the BloodSuite process, drives a private X11 window and uses a synthetic HTTP client. Both ports are ephemeral on IPv4 loopback. The server counts deliveries and records the received test bytes in memory. The test compares those bytes with the edited draft and exercises errors and cancellation. No service needs to be running beforehand.

With Chromium and the Python Playwright package installed, `scripts/test-proxy-browser` also exercises the browser client served by the listener. It uses a fresh browser context. Proxy and browser lab tests have separate initial states. Each expects a 1230 × 812 window at 1× scaling.

## Browser and native window smoke test

After a development build, run `scripts/test-browser-lab` from the checkout. This optional integration test needs Xvfb, xauth, xdotool, xclip, Chromium, Python 3 and the Python Playwright package. None are required for normal desktop use. The script starts a private X server, gives BloodSuite a temporary configuration directory and launches an isolated headless Chromium session. Its only application traffic goes to the store URL copied from the test window.

The test copies a paused edit to Repeater, sends two revisions, restores the first draft and cancels a delayed send. It checks that the browser is still waiting. It also checks editing and forwarding, cancelling a second order, allowing reads, switching pausing off, copying the original request, restarting the lab and confirming an empty cart. The last step uses two Repeater tabs to verify HTTP/2 stream numbers, frame traces and independent carts. Pointer coordinates assume the default 1230 × 812 window at 1× scaling. Update the coordinates if the layout moves. Run `scripts/verify --render` separately to cover the full Blood test suite.

## Check event retention

Build the small test driver separately from the GUI. It has no sockets or personal data.

```sh
blood --frozen build --dev eventsoak.main -o build/eventsoak
scripts/soak-events
scripts/soak-events --smoke
scripts/soak-events --realtime >build/soak-realtime.log
```

The default run simulates eight hours. The smoke run tests pacing for two seconds. The last command runs for eight actual hours with a monotonic clock. Both long runs feed twenty SSE events and twenty synthetic WebSocket messages per second, with one interrupted SSE record and reconnect each minute. The SSE queue hits the item limit and the second queue hits the byte limit. The driver checks both bounds after every pair and verifies numbering on the final snapshots. The Python wrapper reports retained text bytes and samples the Blood process RSS via Linux procfs. The peak child RSS can include the pre-exec launcher. These measurements exclude Chromium, GPU memory and the native UI.
