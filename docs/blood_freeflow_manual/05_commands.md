# Commands

**Most people need only one command: `hfreeflow_ui` opens the window.**

## The window

| Command | What it does |
|---|---|
| `hfreeflow_ui` | opens the window |
| `hfreeflow_ui "freeflow://..."` | opens it at the view or the step of this link |
| `hfreeflow_ui --light` | light, for this window only |
| `hfreeflow_ui --dark` | dark, for this window only |
| `hfreeflow_ui --version` | which version it is |
| `hfreeflow_ui --help` | all commands |

Without `--light` or `--dark` the window looks as you chose in the other windows of Blood OS. They all share that choice.

## The service on a Hero

These you type on the Hero itself. Most of the time you do not need them: `make run`, or **Install** in the window, starts the service.

<!-- mdbooklet:avoid-break-start -->
| Command | What it does |
|---|---|
| `hfreeflow --start` | starts it. From then on it is kept running |
| `hfreeflow --stop` | stops it |
| `hfreeflow --restart` | stops it and starts it again |
| `hfreeflow --status` | does it run? |
| `hfreeflow --health` | does it answer? |
| `hfreeflow --logs -n 100` | the last 100 lines that it wrote |
| `hfreeflow --logs -f` | follows what it writes |
| `hfreeflow --delete` | stops it and does not keep it running any more. Your spaces stay |
| `hfreeflow --version` | which version it is |
<!-- mdbooklet:avoid-break-end -->
