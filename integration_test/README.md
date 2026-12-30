# Integration test

`make test-integration` uses the service that runs here, as a window does: through hero_router, with real components of hero_proc and blood_planner. First: `make run`.

It makes a space `test_freeflow`, begins a session, presses, goes back and forward, takes another branch, changes the layout, keeps the start, and looks at the same session from two windows. Two sessions that began alike have to have other names. Then a second session makes the program fail twice, see below, and the first one is at its last step after that. A text is typed, `hfreeflow` begins again in the normal way, and the text is still there. At the end, also after a failure, the space and its session are deleted.

`run.sh` calls `freeflow_integration stranger` and `begin`, runs `guard.py`, calls `typed`, restarts `hfreeflow`, and calls `go_on`. `clean` only takes away what is left.

`stranger` opens three sessions at hero_router: of nobody, of a person and of a Hero that this Hero does not know. With each it calls the service on its own socket, 4 methods and the stream, and is refused. No right is given or taken away for it.

## Pictures of the layouts

`pictures/pictures.py` puts real components in each layout, at 1024x700 and 1920x1080, and draws them to `target/pictures/` without a window on the screen. How to build its program stands at the top of the file.

## A session in which the program fails

`guard.py` opens a second session beside the first, each with a window. The program has no way to make it fail, so the script holds the process still until its record says that it works on the second session, and sends SIGABRT. After the second time that session is not opened any more: its window hears why, its steps are still there, and it opens again one step back. The first session goes on for 35 s in the same process, longer than the 30 s after which hero_proc forgets earlier failures.
