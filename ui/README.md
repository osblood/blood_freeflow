# hfreeflow_ui

The window of Freeflow. It signs a person in, shows their Heroes and spaces, and draws the picture of a session that a Hero makes.

- The screens are hview, in `happ/`. What they ask of the service `here` is answered in `here.blood`.
- `start_check.blood`: what this computer needs, and how it gets it. `person.blood`: the key. `ledger.blood` and `heroes.blood`: whose Heroes. `links.blood`: `freeflow:` addresses.
- `window.blood`: the loop. All calls are made beside the drawing.
- It keeps one file, `$PATH_VAR/hfreeflow_ui/kept.json`: who signed in last, and which Heroes were added or taken off here. No secrets.

```
make app                                        # target/hfreeflow_ui
blood test freeflow_ui                          # with a computer and a Hero that are made up
make app-test                                   # the window on the running service, half a minute: makes a space test_.. and removes it
ui/test/window_test.py target/hfreeflow_ui --hero NAME   # the same on another Hero, as hero_router here calls it
ui/test/key_test.py target/hfreeflow_ui         # by hand: the sign-in screens with a real key, made and thrown away
target/hfreeflow_ui --list-scenes               # pictures of every screen, without a window:
target/hfreeflow_ui --scene home --theme dark --size 1024x700 --snap home.png
```

`key_test.py` leaves lines in the audit log of hero_router, and its note of each time the key of this computer was made. It takes away the key itself.
