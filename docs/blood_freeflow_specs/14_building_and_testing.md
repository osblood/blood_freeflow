# Building and testing

**`make test` needs nothing that runs; the other two kinds of tests talk to the service on this computer.**

## Targets

<!-- mdbooklet:avoid-break-start -->
| Target | What it does |
|---|---|
| `make build` | makes `server/gen/` from the schemas, packs `services/blood_freeflow/`, and builds `target/hfreeflow` for debugging |
| `make release` | builds the fast `target/hfreeflow` |
| `make install` | puts `hfreeflow` and `hfreeflow_ui` in `~/hero/bin/` |
| `make run` | builds, installs, and restarts `hfreeflow` under `hero_proc` |
| `make app` | builds the window in `target/hfreeflow_ui` |
| `make app-run` | builds the window and opens it. The service must run |
| `make test` | the unit tests |
| `make test-integration` | `integration_test/run.sh` on the service that runs here |
| `make app-test` | `ui/test/window_test.py`: the window, on the service that runs here |
| `make docs-check`, `make docs-build` | checks and builds the manual |
<!-- mdbooklet:avoid-break-end -->

## The service in the foreground

`hfreeflow --server` runs it with its usual database. `hfreeflow --server NAME FILE` runs it under another name with another database, for tests. `hfreeflow --meta` prints the schemas and happs that are in the binary.

## Pictures without a window

`hfreeflow_ui` has 37 scenes. All that they show is made up, so no Hero is needed.

```bash
hfreeflow_ui --list-scenes
hfreeflow_ui --scene home --theme dark --size 1280x820 --snap home_dark.png
```

## A window for tests

`hfreeflow_ui --debug NAME` opens a window that the tools of `blood_ui` can see and use. With `--as KEY` it opens at the home screen of that person, without a password. Nothing goes to the ledger from such a window. `--as` works only together with `--debug`.

## The layouts in Hero Navigator

Each layout also opens alone. It then shows its empty state.

```bash
hnav --app services/blood_freeflow/happs2/free --light
hnav --app services/blood_freeflow/happs2/rows --light
hnav --app services/blood_freeflow/happs2/sidebar --light
```

## Files and sockets

| Path | What it is |
|---|---|
| `~/hero/var/blood_freeflow/blood_freeflow.sqlite` | spaces, sessions, steps, and what is being typed |
| `~/hero/var/blood_freeflow/blood_freeflow.sqlite.running` | which session is at work, to count crashes |
| `~/hero/var/sockets/local/blood_freeflow/rpc_bin.sock` | the socket of the service |
| `~/hero/var/hfreeflow_ui/kept.json` | the Heroes and people that the window remembers |
