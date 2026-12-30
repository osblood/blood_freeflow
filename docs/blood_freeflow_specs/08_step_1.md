# Step 1: Spaces

Sign in, see your Heroes, open a space, and use what is in it.

![The window with a space open](svg/03_step_1.svg)

## The first start

1. The window looks for what it needs on this computer, and installs what is missing after one press.
2. The person signs in: with a new master key, or with the one they have.
3. The home screen opens.

From then on the window opens at the home screen, after the password when the key is locked.

## The home screen

It shows your Heroes, each with its spaces: those that hero_ledger has under your key, and those that you added on this computer.

- **Add a Hero** takes its link, or its key and pairing secret. The Hero on this computer, and those that its hero_router knows already, are offered there as well. None is added by itself.
- A Hero that you add is written on hero_ledger too. When that is not possible yet, it says why, and the Hero stays on this computer.
- **Remove** takes it off both lists. Nothing on the Hero changes.

| The Hero | It shows |
|---|---|
| answers | its spaces, and "New space" |
| has no Freeflow | "Freeflow is not on this Hero yet", and "Install" for its admin |
| does not answer | "No answer", and "Try again" |
| refuses you | "You have no access to this Hero" |

## A space

**New space** asks for a name, a description and the services. Only the name is needed. **Edit** on a space changes these, and its theme.

Opening a space begins a new session, at the start of the space. A space also lists its earlier sessions, the last one first. Opening one goes on where it was.

## In a session

- At the top left: the name of the Hero, and that of the space. The Hero goes back to the home screen.
- Beside it: **Back** and **Forward**, along the steps of the session.
- Below it: the view, and nothing else.
- A component is used as it is in the Navigator: it reads, writes and stays live.
- **Add** opens a list of the components of the services of this space, with the forms that each has. A press puts one in the view.
- **Layout** changes how they stand: *free*, *rows* or *sidebar*. In *free*, components can be moved and resized. In all three they can be closed.
- **Copy link** copies a link to this view, or to this step of this session.
- **Keep as start** shows when the view differs from the start.
- An empty view says "Nothing here yet", with **Add**. A space without services says so, with **Edit**.

The three layouts are happs of `hfreeflow` itself. A happ that names no forms counts as a page.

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
  form:   str               # card, row, column, page; "" = the layout chooses
  state:  str               # JSON: its page, and what is chosen and filled in
  inside: [Component]
}

Session = {
  sid:     str
  space:   str
  members: [str]            # in this step one: who opened it
  steps:   [Step]
  now:     str              # the id of the step that is shown
}

Step = {
  id:        str
  after:     str            # the step before it: a session can go more than one way
  at:        otime
  who:       str
  component: str            # the id of the component in which it was done
  action:    str
  view:      Component      # the view after it
}
```

## What can be asked of it

| Method | Does |
|---|---|
| `space_list`, `space_get` | the spaces that the caller may read |
| `space_create`, `space_update`, `space_delete` | makes, changes or removes one |
| `session_begin` | a new session in a space, from its start or from the view of a link |
| `session_list`, `session_get` | the sessions of the caller |
| `session_act` | does an action in a component. Adding, moving and closing are actions of the layout |
| `session_go` | shows another step: back, forward, or that of a link |
| `view_set`, `view_add`, `view_replace`, `view_remove` | change the view of a session. Components use them, and later the flows of the agent |
| `session_keep` | makes the view of now the start of the space |
| `session_watch` | a live stream: first the whole view to draw, then each change |

What a space can choose from is asked of hero_router: it lists the services that run, with their happs.

Each method says in plain words what it is for, as hero_reflex needs it to make a flow.

## Done when

- [ ] on a computer without any Hero program, the window installs what it needs and gets to the home screen
- [ ] with hero_router stopped, the window starts it and goes on
- [ ] a new person makes a key and signs in, and one who has a key signs in with it
- [ ] with no Hero added, the home screen says so, and adds none by itself
- [ ] this computer's Hero and one other Hero are added, and both show their spaces
- [ ] a Hero that hero_ledger has under the person's key is there after signing in, without adding it
- [ ] a new space with three components of three services works: each shows live data, and one of them changes something
- [ ] only components of the services of the space can be added
- [ ] one component is shown as a card, a row and a page, and looks right in each
- [ ] the same three components stand well in each of the three layouts, without frames
- [ ] Back and Forward show each step of a session with ten steps, and a new step after Back begins another way
- [ ] a link to a view opens a new session that looks the same, and a link to a session opens that step
- [ ] "Keep as start", then opening the space again, shows that view
- [ ] the window is closed, the service is stopped and started, and the earlier session opens with the same choices
- [ ] with the same session in two windows, a press in one shows in the other within a second
- [ ] a press on a Hero in this network shows its result within 100 ms, without the time of the service itself
- [ ] a Hero that stops while its space is open says so, and comes back by itself when it answers again
- [ ] a service that stops shows one line in the place of its component. The others go on
- [ ] another person sees neither the space nor the session, and who is no admin of the Hero is refused
- [ ] it looks right in light and dark, at 1024 by 700 and on a full screen
