<!-- mdbooklet:page-break -->

# Architecture and Data Flow

Blood FreeFlow splits UI execution from UI painting across the Hero boundary. Components execute on the Hero where services and permissions live, while `hfreeflow_ui` stays a thin, responsive native renderer on your computer.

## Domain Model & Hero Connection

<!-- mdbooklet:image width="100%" align="center" caption="Blood FreeFlow domain model: a Hero holds spaces, each space holds sessions, and each session steps through live component views." -->
![Blood FreeFlow Domain Model](images/01_model.svg)

<!-- mdbooklet:image width="100%" align="center" caption="Window-to-Hero streaming connection: deeds travel to hfreeflow over hero_router and incremental picture diffs stream back over SSE." -->
![Blood FreeFlow Window-to-Hero Connection](images/02_connection.svg)

## System Map

The mind map below summarizes how the server, desktop window, shared `happ` engine, built-in layout happs, and RPC domains fit together.

```mindmap
# Blood FreeFlow
- Native Window
  - Built-in shell happs (ui/happ/)
  - Native painting via lib/happ_draw
  - Local hero_router master key sign-in
  - Instant typing, scrolling, and drag preview
- Hero Service
  - Headless component runtime (lib/happ Stage)
  - SQLite store for spaces and sessions
  - Crash trace and two-crash quarantine
  - Embedded service bundle (services/blood_freeflow)
- Layout Happs
  - free (48x32 grid, movable, resizable)
  - sidebar (side/main split with auto-sizing)
  - rows (rank-ordered full-width vertical stack)
- RPC & SSE
  - space (CRUD, offers, service catalog)
  - session (begin, act, go, view_*, watch SSE)
```

## Server-Side Stage and Live Streaming

Unlike browser SPAs that bundle business logic and service calls into the client, FreeFlow runs every workspace component inside a headless `Stage` on the Hero:

1. **User interaction (`Deed`).** When you click a button, submit a form, or drop a resized component, `hfreeflow_ui` sends a compact JSON `Deed` to `blood_freeflow.session.session_act`.
2. **Authorized execution.** `hfreeflow` delivers the deed to the target component on the session's `Stage`. Any service call the component emits (`Want.Call` or `Want.Follow`) is checked against the space's authorized `services` list and executed via `hero_router` on behalf of the caller.
3. **Incremental picture diffing.** `Stage.picture()` builds a pure visual node tree (`Picture`) containing no program code or secrets. `change(old, new)` computes a minimal delta string.
4. **Live SSE broadcast (`session_watch`).** Every window subscribed to `/api/session/events?sid=<id>` receives `view.whole` on initial connect followed by sequential `view.change`, `session.moved`, `window.do`, and `session.over` events. If a window misses a sequence number, it automatically reconnects for a fresh `view.whole`.
5. **Local immediacy.** Operations that cannot wait for a network round-trip—button press feedback, scrolling, open menus, text typing with sequence counters, and drag outlines—are handled immediately inside `happ_draw.App` and reconciled seamlessly when the next picture arrives.

## Service Contract Surface

The chart below compares the schema and RPC footprint across Blood FreeFlow's two service domains (`space` and `session`), compiled directly from `services/blood_freeflow/oschemas/`.

```chart
type  = "bar"
title = "Blood FreeFlow Service Contract by Domain"
x     = ["Schema Types", "RPC Methods", "Read-Only Methods", "Mutating Methods", "SSE Event Kinds"]

[[series]]
name = "space domain"
data = [9, 7, 4, 3, 0]

[[series]]
name = "session domain"
data = [9, 12, 3, 9, 5]
```

<!-- mdbooklet:page-break -->

## Stream Events Reference

Each open session window maintains its own numbered SSE stream (`session_watch`) delivering five event types:

<!-- mdbooklet:avoid-break-start -->
| Stream Event | Payload Fields | Purpose |
|---|---|---|
| `view.whole` | `nr`, `picture` | Full encoded `Picture` sent on connect or resync. |
| `view.change` | `nr`, `change` | Incremental diff applied directly to the live `Picture`. |
| `session.moved` | `now`, `back`, `forward`, `differs` | Updates Back, Forward, and Keep as start controls. |
| `window.do` | `do` (`copy`/`save`/`open`), args | Delegates clipboard, save, or URL open to the user's window. |
| `session.over` | `why`, `crashed?`, `back?` | Ends the stream cleanly on close or crash quarantine. |
<!-- mdbooklet:avoid-break-end -->

## Storage and Isolation

- **One SQLite database per Hero.** Spaces, sessions, steps, and suspended draft inputs are stored in `$PATH_VAR/blood_freeflow/blood_freeflow.sqlite` using the shared `store` library.
- **No direct root-object bypass.** Neither `Space` nor `Session` is exposed as a raw `[rootobject]`; every read and mutation passes through explicit RPC methods in `space` and `session` so per-space access rights and session membership checks are always enforced.
- **Embedded service bundle.** `make gen` packs all of `services/blood_freeflow/` (service manifest, both oschema domains, and all three layout happs) directly into the `hfreeflow` binary so the daemon runs self-contained with zero checkout required.
