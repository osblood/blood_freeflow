# The Two Programs

| Program | Runs | Does |
|---|---|---|
| `hfreeflow` | on every Hero that has Freeflow | keeps the spaces and sessions, runs the components and the agent, and tells all windows what to draw |
| `hfreeflow_ui` | on the computer of the person | the window. It draws, and sends what a person does |

The service is called `blood_freeflow`, so that it can run beside `hero_freeflow`.

![How the window reaches a Hero](svg/02_connection.svg)

## How the window reaches a Hero

The window calls hero_router on its own computer. That router knows the other Heroes and reaches them. The window has no keys and no other way to a Hero.

The Hero decides who the caller is and what they may do. The window only shows the answer.

## The view is made on the Hero

1. The window sends what was done: the component, the action, and what was filled in.
2. The Hero carries it out, with the rights of that person, and adds the step to the session.
3. It sends what changed in the view to every window in the session.
4. The windows draw it.

So a person, the agent and another member change the view in the same way, all windows show the same, and a service is never called by a window.

The Hero sends elements, such as "a table with these rows", and not a picture. The window decides how they are drawn.

The window does by itself what cannot wait for the way to the Hero and back: it marks a press, scrolls, shows what is typed, and moves what is dragged.

## What it is made of

| For | Uses |
|---|---|
| running a component, on the Hero | the half of `happ` that reads and runs a description |
| drawing elements, in the window | the half of `happ` that draws, with BloodHeroUI and the theme of the Navigator |
| calls and live changes | `rpcbin` |
| keeping spaces and sessions | `store`: rows in SQLite |

`happ` is the engine of the Blood Navigator. It moves to `blood_lib` as these two halves. The Navigator uses both in one program.
