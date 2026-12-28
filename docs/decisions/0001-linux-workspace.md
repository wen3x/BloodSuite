# 0001 · Linux desktop and data boundaries

Use the Blood 0.0.26 workspace format. Changes to the compiler, first-party packages or native renderer require a lockfile review and a clean Linux verification run. The bootstrap script checks upstream archives by SHA-256. A native UI dependency needs C ABI permissions for the window and GPU backends. Other packages do not inherit those permissions.

The desktop owns views, keyboard and pointer actions. Protocol data and transformations belong in host-independent packages with no file or network capabilities. The desktop supplies bytes on import. User edits create separate drafts.

Use the official sql.sqlite adapter over bsqlite for small local settings. Access preferences through a fixed set of keys. Apply migrations by version, bind all user values, and test reopening a file. Keep traffic outside the preferences database. Revisit the adapter before committing to a large session store.

Use released system libraries for production transport security. Blood's pre-alpha cryptography is outside the trusted boundary. Local UI smoke tests use a software Vulkan implementation, which checks rendering paths but says little about physical GPU performance.
