# Step 1: Heroes, Spaces, Components

The smallest Freeflow: connect to a Hero, open a space, and use what is in it.

![The window with a space open](svg/03_step_1.svg)

## The home screen

It shows the Heroes you are connected to, each with its spaces.

- **Connect** shows the Heroes that hero_router on this computer knows, and this computer's own. You choose one. None is connected by itself.
- **Disconnect** takes it off this screen. Nothing on the Hero changes.
- The window remembers which Heroes you connected.

| The Hero | It shows |
|---|---|
| answers | its spaces, and "New space" |
| has no Freeflow running | "Freeflow does not run on this Hero", and the command that starts it |
| does not answer | "No answer", and "Try again" |
| refuses you | "You have no access to this Hero" |

Making a router know a new Hero is done in the router, not here.

## In a space

- At the top left: the name of the Hero, and that of the space. The Hero goes back to the home screen.
- Below it: the components, and nothing else.
- A component is used as it is in the Navigator: it reads, writes and stays live.
- Moving, resizing and closing one is possible at all times.
- **Add** opens a list of what this Hero has: first the services, then the components of the one you press. A press puts it in the space.
- An empty space says "Nothing here yet", with **Add**.

In this step a space has one arrangement. What you change is what it keeps, and what it opens with next time. This arrangement is what later becomes the start of the space.

## What the Hero keeps

```oschema
Space = {
  sid:         str
  title:       str
  icon:        str
  color:       str
  description: str
  owner:       str        # the person, as hero_router names them
  shown:       [Shown]    # what stands in it, the lowest first
}

Shown = {
  id:     str             # its name within the space
  app:    str             # service and happ: "hero_proc/proc"
  at:     str             # the place in it: "jobs"; "" = where it begins
  placed: bool            # false: Freeflow finds its place and size
  box:    [f64]           # x, y, width, height, as parts of the space from 0 to 1
}
```

## What can be asked of it

| Method | Does |
|---|---|
| `space_list` | the spaces of the caller |
| `space_get` | one space |
| `space_create`, `space_update`, `space_delete` | makes one, changes its name, icon, color or description, removes it |
| `shown_add` | puts a component in a space |
| `shown_place` | moves or resizes one, or puts it on top |
| `shown_remove` | takes one out |
| `space_watch` | a live stream: tells each change of a space |

What can be added is asked of hero_router: it lists the happs of all services that run.

In this step only the owner sees and changes a space.

## Done when

- [ ] with nothing connected, the home screen says so and connects nothing by itself
- [ ] this computer's Hero and one other Hero are connected, and both show their spaces
- [ ] a new space with three components of three services works: each shows live data, and one of them changes something
- [ ] the components stand at their own size without frames, and can be moved, resized and closed
- [ ] the window is closed and opened again, and the service is stopped and started: the space is the same
- [ ] with the same space in two windows, a move in one is in the other within a second
- [ ] a Hero that stops while its space is open says so, and comes back by itself when it answers again
- [ ] a service that stops shows one line in the place of its component. The others go on
- [ ] another person does not see the space
- [ ] it looks right in light and dark, at 1024 by 700 and on a full screen
