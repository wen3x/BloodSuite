# Current work

M0 baseline verified. The native shell runs on Debian 13 x86-64 with Blood 0.0.26, Clang 19 and wgpu-native 29.0.1.1.

- Verified PNG rendering through Mesa software Vulkan, then opened a separate X11 window under Xvfb and closed it with a pointer click. The UI native host exercises the FFI boundary.
- Tested shell layout, virtual list ranges over 100,000 rows, multiline UTF-8 edits, stale revisions, undo and redo.
- Tested SQLite migration idempotence, parameter binding and preference recovery after closing and reopening a temporary database.
- A clean Linux CI run built and rendered the shell. Run `scripts/verify --render` after setup.

M1 and M2 overlap in the first working workspace. File paths and `--demo` open the history. Ctrl+O was verified with an actual X11 key sequence, including typing and importing a synthetic HAR. The inspector, filters, sorting, annotations, text decoder and basic navigation are wired. The file browser accepts paths and folder navigation. Settings restore the theme and inspector divider position from SQLite. X11 testing included dragging to 57%, changing to the light theme, reopening the app and resizing to 820 × 560. Remaining work includes cancellable imports and keyboard navigation. There is no live transport in this build.
