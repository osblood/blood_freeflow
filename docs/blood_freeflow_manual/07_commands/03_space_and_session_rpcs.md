# Space & Session RPC Reference

## `space` Domain (`blood_freeflow/space/*`)

| Method | Kind | Purpose |
|---|---|---|
| `space_list` | Read | List all spaces visible to the caller on this Hero |
| `space_get` | Read | Fetch a space's metadata, theme, authorized services, and access list |
| `space_offers` | Read | List live UI components offered by authorized services in a space |
| `space_services` | Read | Enumerate Hero services available to bind into a space |
| `space_create` | Write | Create a new named space with icon, color, and service permissions |
| `space_update` | Write | Update space title, description, theme, services, start view, or access |
| `space_delete` | Write | Delete a space and clean up its stored sessions |

## `session` Domain (`blood_freeflow/session/*`)

| Method | Kind | Purpose |
|---|---|---|
| `session_begin` | Write | Open a new session in a space (or resume from a shared view) |
| `session_list` | Read | List earlier sessions for a space |
| `session_get` | Read | Inspect session metadata, step cursor, and member list |
| `session_act` | Write | Deliver a user `Deed` to a component on the server-side `Stage` |
| `session_go` | Write | Step Back or Forward through the session's recorded view timeline |
| `session_keep_start` | Write | Promote the current view to become the space's starting view |
| `session_view_add` / `remove` / `layout` | Write | Add or remove live components and switch layout happs (`free`, `sidebar`, `rows`) |
| `session_watch` | SSE | Stream `view.whole`, `view.change`, `session.moved`, `window.do`, and `session.over` |
