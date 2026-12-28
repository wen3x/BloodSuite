# Current work

M0 in progress on Debian 13 x86-64.

- Built the native Blood 0.0.26 shell with Clang 19 and wgpu-native 29.0.1.1.
- Verified PNG rendering via Mesa software Vulkan, then opened a separate X11 window under Xvfb and closed it with a pointer click.
- Passed two Blood tests covering workspace bounds and virtual list ranges over 100,000 rows.
- Next verify the editor and SQLite, automate Linux setup and repeat the checks on a clean tree.
