<!-- mdbooklet:page-break -->

# CLI and Service Operations

Blood FreeFlow follows the standard Hero one-binary model: `hfreeflow` serves the daemon and standard lifecycle commands, while `hfreeflow_ui` provides the native desktop window and offline scene capture tools.

## Common Makefile Workflows

Run these targets from `~/hero/code/blood_freeflow`:

<!-- mdbooklet:avoid-break-start -->
| Target | What It Does |
|---|---|
| `make build` | Generates `server/gen/` from `oschemas/`, packs `services/blood_freeflow/`, and compiles debug `target/hfreeflow`. |
| `make release` | Builds optimized `target/hfreeflow`. |
| `make install` | Installs `hfreeflow` and `hfreeflow_ui` into `~/hero/bin/`. |
| `make run` | Builds, installs, and restarts `hfreeflow` under `hero_proc`. |
| `make app` | Builds the native desktop window into `target/hfreeflow_ui`. |
| `make app-run` | Builds and opens `target/hfreeflow_ui` against the running `hfreeflow` service. |
| `make test` | Runs all Blood unit tests (`blood test`) with no running service required. |
| `make test-integration` | Runs `integration_test/run.sh` against the live local service. |
| `make app-test` | Runs end-to-end headless UI tests (`ui/test/window_test.py`) on `target/hfreeflow_ui`. |
| `make docs-check` | Validates chapter order and Markdown structure for `docs/blood_freeflow_manual`. |
| `make docs-build` | Builds the PDF and ebook manual with `--strict` validation. |
<!-- mdbooklet:avoid-break-end -->

## Server CLI (`hfreeflow`)

`hfreeflow` implements the standard Hero service command line plus a test-mode `--server NAME FILE` override:

```bash
hfreeflow --start                       # start blood_freeflow via hero_proc
hfreeflow --stop                        # stop the running daemon
hfreeflow --restart                     # restart the daemon
hfreeflow --status                      # report service health and PID
hfreeflow --logs -n 100                 # print the last 100 log lines
hfreeflow --info                        # display embedded service metadata and version
hfreeflow --server                      # run in the foreground with default SQLite DB
hfreeflow --server test_ff /tmp/ff.db   # run isolated instance under custom name & DB
```

## Desktop Window CLI (`hfreeflow_ui`)

`hfreeflow_ui` supports theme overrides, deep links, headless scene snapshots, and `--debug` automation:

<!-- mdbooklet:avoid-break-start -->
| Argument | Purpose |
|---|---|
| `freeflow:LINK` | Launch directly into a shared view or session step. |
| `--light` / `--dark` | Force light or dark appearance instead of following the OS setting. |
| `--list-scenes` | Print all 37 built-in UI preview scenes supported by headless capture. |
| `--scene NAME --snap FILE.png` | Render a named scene (e.g. `home`, `space_looks`, `adding`, `earlier`) to a PNG without a running Hero (`--theme light\|dark`, `--size WxH`). |
| `--debug NAME` | Expose the native window over `blood-ui-mcp` for automated UI testing. |
| `--as KEY` | With `--debug` only: open the home screen as a test identity without touching `hero_ledger`. |
<!-- mdbooklet:avoid-break-end -->

Example headless snapshot command:

```bash
target/hfreeflow_ui --scene home --theme dark --size 1280x820 --snap home_dark.png
```

## Inspecting Layout Happs with `hnav`

Each layout happ under `services/blood_freeflow/happs2/` can be opened directly in Hero Navigator:

```bash
~/hero/bin/hnav --app services/blood_freeflow/happs2/free --light
~/hero/bin/hnav --app services/blood_freeflow/happs2/rows --light
~/hero/bin/hnav --app services/blood_freeflow/happs2/sidebar --light
```

## Runtime Files and Sockets

<!-- mdbooklet:avoid-break-start -->
| Path | Description |
|---|---|
| `~/hero/var/blood_freeflow/blood_freeflow.sqlite` | Primary SQLite store for spaces, sessions, steps, and draft inputs. |
| `~/hero/var/blood_freeflow/blood_freeflow.sqlite.running` | Active-session crash-trace lock file used for two-crash quarantine. |
| `~/hero/var/sockets/local/blood_freeflow/rpc_bin.sock` | Binary RPC socket registered with `hero_router`. |
| `~/hero/var/hfreeflow_ui/kept.json` | Local list of Heroes and recent profiles remembered by `hfreeflow_ui`. |
<!-- mdbooklet:avoid-break-end -->

<!-- mdbooklet:avoid-break-start -->
## Troubleshooting

| Symptom | Likely Cause | Resolution |
|---|---|---|
| Home screen shows *"Freeflow is not on this Hero yet"* | `hfreeflow` is not installed or running on that Hero. | Click **Install** (if Hero admin) or run `make run` on that Hero. |
| Home screen shows *"No answer"* | The Hero is offline or unreachable via `hero_router`. | Verify `hero_router` connectivity and peer reachability, then click **Try again**. |
| A component tile shows a single error line | That backing Hero service stopped or was removed from the space. | Restart the service in `hero_proc`, or edit the space to authorize the service. |
| Session displays crash quarantine notice | The same session triggered two runtime crashes in `hfreeflow`. | Click **One step back** to step before the faulty view, or **Begin a new session**. |
| Link fails with *"You have no access"* | Caller lacks `read` right on the space or is not a member of the session. | Ask a space `admin` to grant `read` access, or request a **Link to this view** instead of a session-step link. |
<!-- mdbooklet:avoid-break-end -->
