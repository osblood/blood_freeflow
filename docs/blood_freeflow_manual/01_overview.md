# What Freeflow is

**In Freeflow you make a space for each thing that you do, and put in it only what you need there.** When you come back, it is as you left it.

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hfreeflow` is one of them.

> **This is the first of four steps.** You make spaces and arrange them by hand. You cannot ask it anything in words yet.

## Why we made it

Say that you repair a house. You need the to-do list and the bills. But the list is in one app, and the bills are in another. Each app opens with all that it has, and you look for your house in both, every time again.

You do not need forty apps. You need two of them, beside each other, each open at the right page. So you make a space for the house, and put those two in it.

## What it does

- **Spaces.** You make one for each thing, with a name, an icon, and the services that it works with.
- **Components.** You put your services in it, each open at the page that you need. Each is live: you read and change things in it.
- **Steps.** Each thing that you do is a step. You go back and forward, and open an earlier session where you left it.
- **Links.** You copy a link to a view or a step, for your other computers.

The first screen shows your Heroes, each with its spaces. Click a space to open it.

<!-- mdbooklet:image width="100%" align="center" caption="The first screen: your Heroes, each with its spaces." -->
![The first screen, with Heroes and their spaces](img/01_home_heroes_spaces.png)

<!-- mdbooklet:image width="100%" align="center" caption="The same screen, dark." -->
![The first screen, dark](img/08_home_dark.png)

In a space the components stand beside each other. At the top is a small bar, and nothing else.

<!-- mdbooklet:image width="100%" align="center" caption="A space with three components of three services." -->
![A space with three components](img/04_layout_free.png)

These words come back in the whole book:

<!-- mdbooklet:avoid-break-start -->
| Word | What it is |
|---|---|
| **Hero** | a computer that keeps your spaces and runs your services. It can be the one in front of you, or another |
| **Service** | an app that runs on a Hero, such as the planner |
| **Space** | a place for one thing that you do, with a name, an icon, and the services that it works with |
| **Component** | a part of a service that you put in a space, such as a list or a board |
| **Session** | one visit to a space. Each thing that you do in it is a step, and you can go back |
<!-- mdbooklet:avoid-break-end -->

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="The window shows a space. Your Hero keeps it, and runs what is in it" -->
![The window, the routers, Freeflow, and the services behind each component](svg/parts.svg)

There are two apps: `hfreeflow_ui` is the window on your computer, and `hfreeflow` runs on each Hero.

1. You press something in the window. It goes to Hero Router on your computer, which keeps your key and knows where your Heroes are.
2. The router on your Hero says who is calling. Freeflow then decides whether you may do this.
3. Freeflow runs the component. It asks the service behind it, such as the planner, and keeps the step.
4. Every window that shows this session gets what changed.

All is kept on the Hero, and not in the window. So you can close the window here, and go on at another computer. More in [How it works](04_how_it_works.md).

## What makes it different

- **Built from what you have.** The components come from the services on your Hero. There is nothing to copy from one app to another.
- **Your Hero remembers, and not the window.** So another computer of yours goes on where you were.
- **You can go back in what you saw.** When you go back and do something else, the first way is kept too.
- **A component reaches only what you chose.** When a space works with the planner only, nothing in it can call your other services.

Others do other things better. The app of a service can show more than its component does. And when you want to work in one space with other people, you need something else for now.

## How far it is

- **It works:** spaces, components of several services, three layouts, steps, earlier sessions and links.
- **Still open:** the list of what must be true before this first step is done.
- **No small parts yet.** A service can offer a component as a card, a row, a column or a page. None of our services offers the small ones yet, so what you add is the whole page of an app.
- **Missing:** asking in words, letting others in, things of several Heroes in one space, and your voice.
- **Only for admins of a Hero.** Others are refused.

All of it is in [What is not ready](07_what_is_not_ready.md).

## Where to go

| You want to | Read |
|---|---|
| install it, and make your first space | [Install, and your first space](02_getting_started.md) |
| arrange a space, go back, or use a link | [Working in a space](03_feature_guides.md) |
| know what happens when you press something, and what is kept where | [How it works](04_how_it_works.md) |
| start it from a terminal | [Commands](05_commands.md) |
| solve a problem | [When it fails](06_when_it_fails.md) |
