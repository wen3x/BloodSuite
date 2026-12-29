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
