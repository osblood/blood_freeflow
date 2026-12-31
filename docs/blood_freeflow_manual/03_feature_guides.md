<!-- mdbooklet:page-break -->

# Feature Guides

Once you have created a space and placed your first components, FreeFlow provides layout engines, step-based session history, zero-secret sharing links, and fine-grained access rules to keep daily work fast and predictable.

## Choosing the Right Layout

Layouts in FreeFlow are regular `.hview` components that host other components via the `Inside` element. Switching layouts preserves all open components and their states—each layout simply interprets or ignores placement metadata from other layouts so nothing is lost if you switch back.

<!-- mdbooklet:avoid-break-start -->
| Layout | Happ ID | Placement Format | Key Behavior |
|---|---|---|---|
| **Free** | `free` | `"x y w h"` (`0`–`1` ratios) | Auto-tiles 1–9+ components; drag/resize snaps to a 48×32 grid; vertical scroll below `640` px. |
| **Sidebar** | `sidebar` | `"side"` or `"main"` | Pins narrow or first component on the left (`280`–`520` px) beside the main pane; stacks below `720` px. |
| **Rows** | `rows` | Numeric rank (`"1"`, `"2"`) | Stacks components vertically at full width, lowest rank first; a single component fills the viewport. |
<!-- mdbooklet:avoid-break-end -->

### Sidebar Layout in Practice

The **Sidebar** layout keeps a primary navigation or overview component anchored on the left while giving the adjacent workspace room to breathe. When a component declares a narrow form (`column`, `card`, or `row`), Sidebar automatically sizes the left column to `280` px on compact screens and `340` px on wider displays.

<!-- mdbooklet:image width="100%" align="center" caption="The Sidebar layout (blood_freeflow/sidebar) pinning Router on the left alongside Processes in the main pane." -->
![Sidebar layout with pinned left component and main pane](img/05_layout_sidebar.png)

### Rows Layout in Practice

The **Rows** layout gives every component the full width of the window—ideal for wide tables, service catalogs, logs, or step-by-step operational checklists. Hover over the top edge of any row to close it without disturbing the remaining stack.

<!-- mdbooklet:image width="100%" align="center" caption="The Rows layout (blood_freeflow/rows) giving full window width to each component stacked vertically." -->
![Rows layout stacking full-width Hero components](img/06_layout_rows.png)

## Sessions, Steps, and History

Every time you open a space from the home screen, FreeFlow begins a fresh **session** starting from the space's saved start view. Every meaningful change—adding a component, switching layouts, clicking into a subpage, or running an action that updates the view—becomes a numbered **step**.

- **Instant navigation with Back and Forward.** Click `←` or `→` in the top bar to revisit any earlier view in the session. Going back changes what is shown, never undoing side effects that already ran on a service (such as deleting an item or restarting a job).
- **Non-destructive branching.** Taking a new action after stepping backward starts a new branch from that step while keeping the previous path recorded in the session.
- **What does not clutter your history.** Hovering, scrolling, opening menus, resizing the window, and intermediate typing are not recorded as separate steps; typed text travels along with the next committed step and is preserved even across server restarts.

### Resuming Earlier Sessions

To return to a previous journey rather than starting fresh:

1. On the home screen, open the `…` menu on a space card and select **Earlier sessions**.
2. Review the list ordered most-recently-active first, showing the last recorded action, relative time, and step count.
3. Click any session to reopen it at the exact step where you left off, or click the trash icon to drop sessions you no longer need.

<!-- mdbooklet:image width="100%" align="center" caption="Earlier sessions for a space, showing the last action, elapsed time, and step count so you can resume or clean up past work." -->
![Earlier sessions list for a space](img/07_earlier_sessions.png)

## Sharing Views and Sessions via Links

Click the **Copy link** button in the top-right session bar to copy one of two shareable `freeflow:` URLs to your clipboard:

<!-- mdbooklet:avoid-break-start -->
| Link Type | What It Encodes | What Happens When Opened |
|---|---|---|
| **Link to this view** | The Hero, space, and component tree (IDs, layout, and non-secret state). | Starts a brand-new private session for the recipient initialized to that exact view. |
| **Link to this step** | The Hero, space, session ID, and current step ID. | Opens that specific step of the existing session (only if the recipient is a member of the session). |
<!-- mdbooklet:avoid-break-end -->

To open a received link, either choose **More → Open a link** from the home screen or pass the `freeflow:...` URI directly as a command-line argument to `hfreeflow_ui`. Links **never** grant permissions and **never** embed passwords, secret inputs, or cached service responses.

<!-- mdbooklet:page-break -->

## Access Control and Component Sandboxing

FreeFlow enforces strict boundaries on both people and components:

| Right | Allowed Operations |
|---|---|
| `read` | Open the space, start and resume your own sessions, and interact with its components. |
| `write` | Everything in `read`, plus edit the space name, description, authorized services, theme, and save a view with **Keep as start**. |
| `admin` | Everything in `write`, plus manage the access list and delete the space. Every space always retains at least one admin. |

Components running inside a session are sandboxed to the services listed on that space (plus `blood_freeflow` view updates and read-only service discovery on `hero_router`). A component can never read secrets, modify which services a space allows, or call unauthorized Hero services.

## Adaptive Forms and Crash Isolation

Components declare the sizes at which they look best (`card`, `row`, `column`, `page`) in `happ.otoml`. Layouts and the agent inspect those hints when placing components, and every component re-renders cleanly for the exact width and height (`ui.width`, `ui.height`) it receives.

If a malformed component causes a runtime trap in `hfreeflow`, `hero_proc` automatically restarts the service within a second and open windows reconnect to their last step. If the same session triggers two crashes, FreeFlow quarantines that session from auto-opening—preserving all earlier steps—and offers **One step back**, **Try again**, or **Begin a new session** so no work is lost.
