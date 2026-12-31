# Command & RPC Reference Overview

Blood FreeFlow ships two binaries (`hfreeflow` and `hfreeflow_ui`) and 19 typed RPC methods across two OSchema domains (`space` and `session`). Use the following reference pages to look up any CLI flag, window capture scene, or RPC method without reading source files.

## Surface Summary

| Surface | Entry Point | Primary Use |
|---|---|---|
| Headless Service Daemon | `hfreeflow --server` / `--start` | Runs SQLite storage, server-side `Stage`, and binary RPC socket (`rpc_bin.sock`) |
| Desktop Window | `hfreeflow_ui [freeflow:LINK]` | Native GPU PoraUI client with local immediacy and SSE picture diffing |
| Headless Capture & Debug | `hfreeflow_ui --scene NAME --snap OUT.png` | Deterministic 1280×820 PNG snapshots and `--debug` automation |
| `space` RPC Domain | `blood_freeflow/space/*` | Space CRUD, offers, authorized service catalogs, and access control |
| `session` RPC Domain | `blood_freeflow/session/*` | Session lifecycle, `Deed` actions, history navigation, and `session_watch` SSE |
