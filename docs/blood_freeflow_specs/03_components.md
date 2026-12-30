# Components

Freeflow arranges components. It adds nothing around them.

## One kind

There is one kind of component. A small clock, a list of machines and a whole planner differ only in size. What helps a person to move around in a space, such as a bar or a dock, is a component as well.

A component can change the space it is in: open another component, close one, or go to other ones. All do that in the same way.

## Where they come from

A component is a **happ** of a service: a screen written in hview, which the service carries inside its program. So:

- each service brings its own components. Freeflow holds no list of them
- a service that starts or stops on the Hero shows in what can be added
- a component calls its own service, and stays live by itself
- the same happ opens in the Blood Navigator too

A component in a space is written as an address, the same as the Navigator uses:

| Part | Example |
|---|---|
| the service and its happ | `hero_proc/proc` |
| the place in it, with what it shows | `jobs`, `project?sid=ab12` |

## How they stand

- A component opens at the size of what it shows.
- Components stand beside each other, in rows, until a person moves one.
- A person can move, resize and close each of them.
- There is no frame, card or title bar around a component. What moves and closes it shows when the pointer is on it.
- When a component cannot be shown, its place says why, in one line.
