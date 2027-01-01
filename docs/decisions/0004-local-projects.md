# 0004 · Explicit local projects

A session starts in memory. Only the user's Save project action or the explicit `--create-project` command writes a traffic snapshot. Small device preferences continue to use SQLite independently. A portable project is self-contained and cannot request another local file, configure an endpoint, start a listener, send a request or opt into revealing masked headers.

## Scope of version 1

Save the current History source, the current search, filter, sort, selected original row, marks, notes, collection names and their row numbers. Save all Repeater tabs, including drafts, fixture quantities, selected revision, HTTP/2 traces and recorded responses. Loading a project creates an independent file log. A running local log stays separate. Searches, table projections and preview strings are rebuilt from records. Repeater work in progress must finish or be cancelled before the snapshot. Its ticket sequence comes from the current host session.

This stores the application's projection of a HAR, including retained stream messages. HAR extensions that were discarded at import cannot be recovered. The original HAR can be moved or removed. The project is **unencrypted** and may include credentials, cookies, hidden queries, bodies, notes and original requests. A project belongs in a private directory. Use sanitized reports for sharing.

## File layout

The writer uses version 2. The reader accepts versions 1 and 2. Every line ends with LF. In order, the file contains the following data.

1. The ASCII identifier `BLOODSUITE-PROJECT 2` for new projects.
2. One UTF-8 JSON manifest with the record count and view state.
3. One JSON object containing the deck of tabs.
4. One JSON object for each retained record, in original order.
5. The word `END`, one space, a decimal CRC-32 of all preceding bytes including the last LF, and a final LF.

Version 1 wrote all columns, even unavailable timing phases and empty event metadata. Version 2 omits absent timing, stream, start time and connection columns. A zero-duration phase remains significant. An empty stream with an issue, a skipped message or an incomplete tail also remains significant. Opening an older project does not write to it. An explicit save updates it to version 2.

The checksum detects incomplete copies and accidental changes. It provides no authenticity. The decoder always validates field bounds, indices, ordering, counters, stock and sizes. An unknown version, extra content, an invalid late record or a mismatched checksum prevents publication of the entire project. Any breaking change to the serialized projection requires a separate version and an explicit reader for previous versions.

## Resource limits and I/O

The project is limited to 192 MiB, with up to 100,000 rows, 500,000 HTTP headers and 100,000 retained events. The manifest is limited to 4 MiB, the Repeater deck to 16 MiB and each record to 80 MiB. The same collection, stream and Repeater limits apply as in the live application. The writer emits blocks from a snapshot so it need not build a second full project string in memory.

Use an exclusive sibling temporary file with POSIX mode 0600. Before publication, compare the selected destination's type, identity and metadata with the state at confirmation. Abort on a mismatch. Synchronize the staging descriptor, close, rename and synchronize the directory. Explicitly distinguish an error after rename from a failure that left the old file untouched. These checks reduce accidental overwrites in a trusted directory. They do not provide locking against concurrent writers or defend against races in an adversarial directory.
