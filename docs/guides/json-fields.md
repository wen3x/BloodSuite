# Edit a JSON value

Use **Fields** or **Ctrl+E** on a paused request in [Proxy](local-proxy.md), a [Repeater](repeater.md) draft or a request in the [API workspace](api.md). This opens a temporary editor for the body.

1. Select a row or press **Ctrl+F** to filter by a path. Array indices start at zero. For example, `/notes/0/title` selects the title of the first note.
2. Enter a JSON value. Use `"A new title"` for a string, `42` for a number, `true` or `false` for a boolean and `null` for an explicit null. The preview follows the last valid edit.
3. Choose another field to make more changes. Correct or reset invalid input before moving on. **Reset** reverts the edit made since selecting this field.
4. **Apply to draft** or **Ctrl+Enter** returns to the request with all the changes. **Cancel** or **Esc** discards every change made in this editor. Neither action runs a request.
5. Check the draft, then use the usual send, forward or mock action. A paused request keeps its original deadline while the editor is open. If that request expires, its edits cannot be applied to another request.

The editor indexes up to 256 individual values. It preserves the exact bytes surrounding each replacement, including whitespace, duplicate keys and the original spelling of unedited numbers. Row numbers distinguish duplicate paths. In a path, `~1` denotes a slash and `~0` denotes a tilde. Control characters in keys are escaped.

For an empty object, an empty array, or a change to the structure, use the body field in the request editor. The original size limit still applies. Proxy and Repeater accept up to 8 KiB and API accepts up to 64 KiB.
