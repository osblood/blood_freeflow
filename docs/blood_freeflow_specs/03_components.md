# Components

A component is anything that is shown. A clock, a list of machines, a whole planner and a layout are the same kind of thing.

## A tree

Components stand in each other. The top one is the view.

![A view as a tree](svg/04_tree.svg)

A **layout** is a component with places for other components. It alone decides how they stand: one in the middle, many in rows, a sidebar with the rest beside it, or freely where a person puts them. Whether they can be moved and resized is also up to the layout.

Freeflow has no arrangement of its own. The space chooses a layout as it chooses any component. Another layout can stand inside a place of the first.

Freeflow adds no frame, card or title bar around a component. When one cannot be shown, its place says why, in one line.

## Described, not programmed

A component is a description in hview, the language of the happs. It is made from elements that Freeflow draws: text, buttons, tables, forms, charts. The description is read while the program runs. So:

- a service brings its own components, as happs inside its program. Freeflow holds no list of them
- an agent can write a new one while you wait, and it is shown at once
- a component that was made this way can be kept in the space, and changed later
- a happ opens in the Blood Navigator too

A description is checked before it is shown. It can call only the services of the space.

## The sizes it looks good at

A component says at which sizes it looks good. One description can have several, each with a name:

| Form | Such as |
|---|---|
| **card** | a small block, with the main thing in it |
| **row** | wide and low, one among others in a list |
| **column** | narrow and high, at the side |
| **page** | the whole view |

```toml
[forms.card]
width  = [240, 420]     # from, to
height = [140, 260]

[forms.row]
width  = [480, 1600]
height = [48, 72]
```

The component draws itself for the size that it gets. So the same machine is a card on one view, and a page on the next.

A layout and the agent use the forms to choose well. They may also give another size.

## What a component can do

Every component can offer actions. An action calls a service, changes the view, or both. To change the view it can:

| Change | Does |
|---|---|
| **set** | change the state of a component |
| **add** | put a component in a place |
| **replace** | put another component where one stands |
| **remove** | take one away |

A press of a person, a flow of the agent and a move with the mouse all use these four.

## How one is named

| Part | Example |
|---|---|
| a happ of a service, and the page in it | `hero_proc/proc` and `jobs` |
| a component that was made in this space | `space/machine_costs` |

With its state and what stands inside it, that is all that a view keeps of a component.

## Larger elements

Tables and buttons are not enough for everything. A rack of machines, a map or a timeline can be one large element, with its own drawing.

Such elements come in **element libraries**. A library adds elements to those that Freeflow has. An element of a library is used like a built-in one: it has a name, properties, actions, and places for others when it needs them.

```hview
use elements machine

machine.Rack nodes=q.nodes selected<=>node
    on press: open_node(node)
```

So a small component that an agent writes can hold a large element that a team has made, and nothing in the space has to know the difference.

- A library is written in Blood, and built into the window.
- It says which elements it has and what each takes. The checker and the agent read that.
- It uses the theme that it is given, so that it fits with the rest.
- A window without the library says so in the place of the element.
