# The Two Programs

| Program | Runs | Does |
|---|---|---|
| `hfreeflow` | on every Hero that has Freeflow | keeps the spaces and sessions, runs the components and the agent, and tells all windows what to draw |
| `hfreeflow_ui` | on the computer of the person | the window. It draws, and sends what a person does |

The service is called `blood_freeflow`, so that it can run beside `hero_freeflow`.

![How the window reaches a Hero](svg/02_connection.svg)

## It makes sure that it has what it needs

The window needs hero_router and hero_proc on its own computer. Each time it starts, it looks first:

| It finds | It does |
|---|---|
| all is there | goes on, and shows nothing of this |
| something is not installed | says what, and installs it after one press |
| something is stopped | starts it |
| something is too old for it | says so, and updates it after one press |
| something does not work after that | says what and why, with "Try again" |

So the window is the only thing that a person has to download. The rest it brings and repairs itself. `hfreeflow` does the same on a Hero for what it needs there, such as hero_reflex.

## Signing in

A person signs in with their **master key**, as in the Navigator:

- a new person makes one, with a password, and is shown the 12 words once
- who has one brings it with the 12 words or a key file
- after that, the password is enough on this computer

The master key stays with hero_router of this computer. The window never sees it.

hero_ledger keeps, under the key of each person, which Heroes are theirs and which one is the main one. So on any computer, after signing in, there are your Heroes, with their spaces. A Hero that you add is written there, signed by you.

There is nothing else to look after: no desktop, no list of apps, no admin screens. What a person wants beyond that is a component in a space.

## How the window reaches a Hero

The window calls hero_router on its own computer. That router knows the other Heroes and reaches them. It has no other way to a Hero.

The Hero decides who the caller is and what they may do. The window only shows the answer.

## The view is made on the Hero

1. The window sends what was done: the component, the action, and what was filled in.
2. The Hero carries it out for that person, and adds the step to the session.
3. It sends what changed in the view to every window in the session.
4. The windows draw it.

A flow changes the view with calls to the same `hfreeflow`. So a person, the agent and another member do it in one way, all windows show the same, and a service is never called by a window.

The Hero sends elements, such as "a table with these rows", and not a picture. The window decides how they are drawn.

The window does by itself what cannot wait for the way to the Hero and back: it marks a press, scrolls, shows what is typed, and moves what is dragged.

## What it is made of

| For | Uses |
|---|---|
| running a component, on the Hero | the half of `happ` that reads and runs a description |
| drawing elements, in the window | the half of `happ` that draws, with BloodHeroUI and the theme of the Navigator |
| what the agent does | hero_reflex, which finds the methods of Freeflow as those of any service |
| calls and live changes | `rpcbin` |
| keeping spaces and sessions | `store`: rows in SQLite |

`happ` is a copy of the engine of the Blood Navigator, in this repo and in two halves. Freeflow changes its copy freely. The Navigator and `blood_lib` stay as they are.
