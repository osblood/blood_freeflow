# Working in a space

**In a space you use the components, arrange them, and go back and forward along your steps.**

## The bar at the top

| Button | What it does |
|---|---|
| The name of the Hero | goes back to your Heroes |
| The arrows | one step back or forward |
| **Keep as start** | makes this view the one with which the space opens. You see it only when something is different |
| The link | copies a link to this view, or to this step |
| The squares | chooses the layout |
| **Add** | puts a component in the view |

There are three keys. On a Mac use Cmd, on Linux Ctrl:

| Key | What it does |
|---|---|
| `Cmd+[`, `Cmd+]` | one step back, one step forward |
| `Cmd+K` | add a component |

## Layouts

A layout says how the components stand. You can change it at any moment, and nothing is lost.

<!-- mdbooklet:avoid-break-start -->
| Layout | How they stand | Good for |
|---|---|---|
| **Free** | where you put them | a desk of your own |
| **Sidebar** | one at the left, the others beside it | a list with its content |
| **Rows** | below each other, over the whole width | wide tables and long lists |
<!-- mdbooklet:avoid-break-end -->

In **Free**, go with the mouse to the edge of a component. Then you can move it, make it larger or smaller, or close it. It jumps to lines, so that things stand straight. In the other two you can only close it.

When the window is narrow, the components stand below each other.

<!-- mdbooklet:image width="100%" align="center" caption="Sidebar: one component at the left, the other beside it." -->
![The layout Sidebar](img/05_layout_sidebar.png)

<!-- mdbooklet:image width="100%" align="center" caption="Rows: each component over the whole width." -->
![The layout Rows](img/06_layout_rows.png)

## Steps, back and forward

Each time you open a space, a new session begins. Each thing that you do is a step: you add a component, open a page in it, or press a button that changes the view.

- **Back changes what you see, and not what you did.** When you deleted something in a service, it stays deleted.
- When you go back and then do something else, you get a second way. The first one is kept.
- Scrolling, menus and typing are not steps. What you typed goes along with the next step.

## Go on with an earlier session

1. On the first screen, press the three dots on a space, and **Earlier sessions**.
2. Click a session. It opens where you left it.

With the bin you delete a session. What you did in the services stays.

<!-- mdbooklet:image width="100%" align="center" caption="Earlier sessions: what you did last, when, and how many steps." -->
![The earlier sessions of a space](img/07_earlier_sessions.png)

## Links

| Link | What it opens |
|---|---|
| **Link to this view** | a new session that begins with this view |
| **Link to this step** | this step of this session |

To open one, press the three dots on the first screen, and **Open a link**. Or start the window with it:

```bash
hfreeflow_ui "freeflow://..."
```

A link gives nobody a right, and there is no password in it. The Hero decides who may open it. For now that is only you, so a link is for your other computers.

## Change or delete a space

Press the three dots on a space:

- **Edit** changes the name, the icon, and what it works with.
- **Delete** takes away the space and all its sessions. What you made in the planner and the other services stays.

To take a Hero off your list, press the three dots beside it, and **Remove from the list**. Nothing on the Hero changes.
