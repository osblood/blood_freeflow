# Methods

**The service `blood_freeflow` has 19 methods in two domains, `space` and `session`.** The names are as in `services/blood_freeflow/oschemas/`. The page *Step 1* was written before them and has some older names.

## Domain `space`

| Method | Kind | What it does |
|---|---|---|
| `space_mine` | read | the spaces that the caller may read |
| `space_make` | write | makes a space. The caller is its first admin |
| `space_change` | write | changes the name, description, services or theme. Needs `write` |
| `space_drop` | write | deletes a space and its sessions. Needs `admin` |
| `space_offers` | read | the components of its services that run now, and the layouts |
| `space_services` | read | the names of the services that a space can choose |
| `space_service_offers` | read | the same services, with their titles and what they have |

## Domain `session`

| Method | Kind | What it does |
|---|---|---|
| `session_begin` | write | begins a session, at the start of the space or with the view of a link |
| `session_mine` | read | the sessions of the caller in a space, the last one first |
| `session_read` | read | a session with its steps |
| `session_act` | write | brings a `Deed` from the window to a component |
| `session_go` | write | `back`, `forward`, or the id of a step |
| `session_keep` | write | makes the view of now the start of the space. Needs `write` |
| `session_drop` | write | deletes a session |
| `view_set` | write | changes the state, place or form of a component |
| `view_add` | write | puts a component in the view |
| `view_replace` | write | puts another component where one stands |
| `view_remove` | write | takes a component away |
| `session_watch` | stream | `view.whole`, `view.change`, `session.moved`, `window.do` and `session.over` |
