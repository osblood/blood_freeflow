# Integration test

`make test-integration` uses the service that runs here, as a window does: through hero_router, with real components of hero_proc and blood_planner. First: `make run`.

It makes a space `test_freeflow`, begins a session, presses, goes back and forward, takes another branch, changes the layout, keeps the start, and looks at the same session from two windows. Then `hfreeflow` begins again, and the session goes on. At the end, also after a failure, the space and its session are deleted.

`run.sh` calls `freeflow_integration begin`, restarts `hfreeflow`, and calls `go_on`. `clean` only takes away what is left.

## Pictures of the layouts

`pictures/pictures.py` puts real components in each layout, at 1024x700 and 1920x1080, and draws them to `target/pictures/` without a window on the screen. How to build its program stands at the top of the file.
