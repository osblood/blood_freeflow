# The Two Programs

| Program | Runs | Does |
|---|---|---|
| `hfreeflow` | on every Hero that has Freeflow | keeps the spaces and sessions, tells all windows what changed, and runs the conductor |
| `hfreeflow_ui` | on the computer of the person | the window. It keeps no spaces |

The service is called `blood_freeflow`, so that it can run beside `hero_freeflow`.

![How the window reaches a Hero](svg/02_connection.svg)

## How the window reaches a Hero

The window calls hero_router on its own computer. That router knows the other Heroes and reaches them. The window has no keys and no other way to a Hero.

The Hero decides who the caller is and what they may do. The window only shows the answer.

## Who changes the screen

The Hero keeps the screen, and every change is a call to it: from a person, from the conductor or from an agent. The Hero then tells all windows in that session. So all of them show the same, and none has to be told how it came about.

While a component is dragged, the window shows it at once, and sends where it ends.

## What it is made of

| For | Uses |
|---|---|
| the window | BloodHeroUI, and the theme of the Blood Navigator |
| drawing a component | `happ`, the engine that the Navigator has. It moves to `blood_lib`, so that both use one |
| calls and live changes | `rpcbin` |
| keeping spaces | `store`: rows in SQLite |

What both programs and the Navigator need is in `blood_lib` and not copied here.
