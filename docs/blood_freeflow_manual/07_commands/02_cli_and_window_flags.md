# CLI Flags & Headless Window Scenes

## Service Lifecycle (`hfreeflow`)

| Flag | Description |
|---|---|
| `--server [NAME] [DB_PATH]` | Run daemon in foreground (optional isolated service name and SQLite path) |
| `--start` / `--stop` / `--restart` | Manage background daemon under `hero_proc` |
| `--status` / `--health` | Report live service PID, socket state, and health check |
| `--logs [-n LINES]` | Print recent daemon log lines |
| `--info` / `--meta` / `--version` | Emit embedded service metadata, OSchema bundle, and commit stamp |

## Desktop Window (`hfreeflow_ui`)

| Flag | Description |
|---|---|
| `freeflow:<LINK>` | Deep-link directly into a shared space view or session step |
| `--light` / `--dark` | Override shared theme (`~/.config/hero-blood/theme.env`) for this window |
| `--list-scenes` | List all 37 deterministic built-in preview scenes |
| `--scene <NAME> --snap <OUT.png>` | Capture a deterministic GPU-textured PNG (`--theme light\|dark`, `--size WxH`) |
| `--debug <NAME>` | Attach the `blood-ui-mcp` inspection & automation socket |
| `--as <KEY>` | Test identity override (allowed only alongside `--debug`) |
