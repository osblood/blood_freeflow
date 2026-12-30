# Integration test

`make test-integration` uses the service that runs here, as a window does: through hero_router, with real components of hero_proc and blood_planner. First: `make run`.

It makes a space `test_freeflow`, begins a session, presses, goes back and forward, takes another branch, changes the layout, keeps the start, and looks at the same session from two windows. Two sessions that began alike have to have other names. Then the process of `hfreeflow` is killed: hero_proc starts it again, and the session is at its last step. A text is typed, `hfreeflow` begins again in the normal way, and the text is still there. At the end, also after a failure, the space and its session are deleted.

`run.sh` calls `freeflow_integration stranger` and `begin`, kills `hfreeflow`, calls `typed`, restarts `hfreeflow`, and calls `go_on`. `clean` only takes away what is left.

`stranger` opens three sessions at hero_router: of nobody, of a person and of a Hero that this Hero does not know. With each it calls the service on its own socket, 4 methods and the stream, and is refused. No right is given or taken away for it.

## Pictures of the layouts

`pictures/pictures.py` puts real components in each layout, at 1024x700 and 1920x1080, and draws them to `target/pictures/` without a window on the screen. How to build its program stands at the top of the file.
