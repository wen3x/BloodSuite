# Save and reopen a project

Use **Ctrl+S** to save an explicit snapshot of the current History log and your Repeater tabs. BloodSuite keeps new sessions in memory until you save them. Closing the application discards changes made since the last save.

**Project files contain unencrypted traffic.** This includes hidden headers, credentials, query strings, message bodies, original requests, notes and drafts. Use a private directory on a trusted local filesystem. On Linux, BloodSuite publishes projects with owner-only permissions. Anyone who can read the file can read the recorded data.

## Try it with local example data

1. Start `./bloodsuite --demo`. Press **Ctrl+M** to mark the selected row and add a note.
2. Press **Ctrl+L**, type `Checkout`, press **Enter** and open the new collection.
3. Press **Ctrl+R** to copy the request to Repeater. Press **Ctrl+Enter** to run it against the in-memory fixture.
4. Press **Ctrl+S**, enter a path such as `checkout.bsproj` and choose **Save project**. A relative path uses the process working directory. Replacing an existing project requires confirmation.
5. Quit and run `./bloodsuite checkout.bsproj`, or open it with **Ctrl+O**. Return to History with **Ctrl+2** and to Repeater with **Ctrl+5**.

![Saving a local project](../images/project.png)

## What is restored

| Included | Kept outside the snapshot |
| --- | --- |
| All rows of the selected log, even those hidden by a filter | Other logs and HAR extensions not retained on import |
| Original and edited traffic, timings, duplicate headers, retained SSE and WebSocket messages | A running Proxy listener, live connections and pending requests |
| Marks, notes, collections, search, status filter, sort order and selected row | Reveal settings, clipboard, scroll offsets and device preferences |
| Repeater tabs, unsent drafts, retained revisions, HTTP/2 traces and local fixture state | OpenAPI, GraphQL and RPC editors and their separate drafts |

A saved project is independent of the source HAR. Opening it replaces the previous file history and Repeater tabs after confirmation. A live log remains separate. Fields are masked again on open. No request is sent when you open a project.

Finish or cancel any pending Repeater send before saving. Save captures the log as it was at the time you submitted the form. Later arrivals are available in the live history. Saving and loading run on a worker with progress and cooperative cancellation. If a replacement fails before publication, the previous file stays in place. A separate warning reports a directory sync failure after replacement.

BloodSuite reads both versions of the project format. Saving writes version 2. Use a new path to keep a version 1 file for an older build. The file limit is 192 MiB. A project can contain up to 100,000 rows, 32 collections, 12 Repeater tabs and 32 revisions per tab. Read the [format and limits](../decisions/0004-local-projects.md) for precise budgets.

## Terminal commands

```sh
./bloodsuite --create-project example.har new.bsproj
./bloodsuite --check-project new.bsproj
```

The first command imports one local HAR and creates a new file. It refuses to overwrite an existing destination. The second verifies the entire project and reports counts, the selected original row number (one-based, zero if absent) and elapsed load time in microseconds. Neither command prints traffic, paths, collection names or notes. Status 0 means success, 1 means an input or output error and 2 means invalid arguments.
