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

## A space

**New space** asks for a name, a description and the services. Only the name is needed. **Edit** on a space changes these, and its theme.

Opening a space begins a new session, at the start of the space. **Continue** goes on with your last session in it.

## In a session

- At the top left: the name of the Hero, and that of the space. The Hero goes back to the home screen.
- Below it: the view, and nothing else.
- A component is used as it is in the Navigator: it reads, writes and stays live.
- **Add** opens a list of the components of the services of this space. A press puts one in the view.
- **Layout** changes how they stand: *free*, *rows* or *sidebar*. In *free*, components can be moved and resized. In all three they can be closed.
- **Keep as start** shows when the view differs from the start.
- An empty view says "Nothing here yet", with **Add**. A space without services says so, with **Edit**.

The three layouts are happs of `hfreeflow` itself.

## What the Hero keeps

```oschema
Space = {
  sid:         str
  name:        str
  description: str
  services:    [str]
  theme:       Theme
  access:      [Access]     # in this step one line: who made it, as admin
  start:       Component
}

Theme = {
  icon:  str
  color: str
}

Access = {
  who:   str                # a person, an agent or a group
  right: str                # read | write | admin
}

Component = {
  id:     str               # its name within the view
  is:     str               # what it is: "hero_proc/proc"
  place:  str               # where in the layout around it, in the words of that layout
  state:  str               # JSON: its page, and what is chosen and filled in
  inside: [Component]
}

Session = {
  sid:     str
  space:   str
  members: [str]            # in this step one: who opened it
  steps:   [Step]
}

Step = {
  at:        otime
  who:       str
  component: str            # the id of the component in which it was done
  action:    str
  view:      Component      # the view after it
}
```

The steps are kept from the beginning. Going along them comes in step 2.

## What can be asked of it

| Method | Does |
|---|---|
| `space_list`, `space_get` | the spaces that the caller may read |
| `space_create`, `space_update`, `space_delete` | makes, changes or removes one |
| `session_begin` | a new session in a space |
| `session_list`, `session_get` | the sessions of the caller |
| `session_act` | does an action in a component. Adding, moving and closing are actions of the layout |
| `session_keep` | makes the view of now the start of the space |
| `session_watch` | a live stream: first the whole view to draw, then each change |

What a space can choose from is asked of hero_router: it lists the services that run, with their happs.

## Done when

- [ ] with nothing connected, the home screen says so and connects nothing by itself
- [ ] this computer's Hero and one other Hero are connected, and both show their spaces
- [ ] a new space with three components of three services works: each shows live data, and one of them changes something
- [ ] only components of the services of the space can be added
- [ ] the same three components stand well in each of the three layouts, without frames
- [ ] "Keep as start", then opening the space again, shows that view
- [ ] the window is closed, the service is stopped and started, and "Continue" shows the same view with the same choices
- [ ] with the same session in two windows, a press in one shows in the other within a second
- [ ] a press on a Hero in this network shows its result within 100 ms, without the time of the service itself
- [ ] a Hero that stops while its space is open says so, and comes back by itself when it answers again
- [ ] a service that stops shows one line in the place of its component. The others go on
- [ ] another person sees neither the space nor the session
- [ ] it looks right in light and dark, at 1024 by 700 and on a full screen
