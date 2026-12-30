# hfreeflow_ui

The window of Freeflow. It signs a person in, shows their Heroes and spaces, and draws the picture of a session that a Hero makes.

- The screens are hview, in `happ/`. What they ask of the service `here` is answered in `here.blood`.
- `start_check.blood`: what this computer needs, and how it gets it. `person.blood`: the key. `ledger.blood` and `heroes.blood`: whose Heroes. `links.blood`: `freeflow:` addresses.
- `window.blood`: the loop. All calls are made beside the drawing.
- It keeps one file, `$PATH_VAR/hfreeflow_ui/kept.json`: who signed in last, and which Heroes were added or taken off here. No secrets.

```
make app                                        # target/hfreeflow_ui
blood test freeflow_ui                          # with a computer and a Hero that are made up
ui/test/window_test.py target/hfreeflow_ui      # on the running service: makes a space test_.. and removes it
target/hfreeflow_ui --list-scenes               # pictures of every screen, without a window:
target/hfreeflow_ui --scene home --theme dark --size 1024x700 --snap home.png
```
