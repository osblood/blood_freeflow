# Overview and Capabilities

Blood FreeFlow is a native workspace environment for working with your Heroes. Instead of hunting through browser tabs or separate dashboards, you open a **space** on any Hero, place live **components** from its services side by side, and move through your work as a sequence of reversible **sessions**.

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hfreeflow` is one of them.

Everything renders natively in Blood using `BloodHeroUI`—no browser engine, no HTML, and no web server overhead. Your Heroes keep every space, session, and component state so you can close the window on one computer and pick up right where you left off on another.

## Core Concepts

FreeFlow is built around five simple concepts that cover every workflow:

<!-- mdbooklet:avoid-break-start -->
| Concept | Role in FreeFlow |
|---|---|
| **Hero** | The node that stores your spaces, runs your services, and executes component actions. |
| **Space** | A named context (such as *Operations* or *House by the lake*) with a description, allowed services, icon/color theme, access list, and starting view. |
| **Session** | One journey through a space—recorded as a timeline of steps with Back, Forward, and resume support. |
| **Component** | Any live UI element provided by a Hero service (a router overview, process monitor, planner, or layout container). |
| **Agent** | A space-aware assistant backed by `hero_reflex` that turns plain-language requests into typed service flows and view updates. |
<!-- mdbooklet:avoid-break-end -->

## Your Home Across Heroes

When you open `hfreeflow_ui`, the home screen groups your spaces under each Hero you have connected. Each Hero card immediately reports its status: ready spaces you can open in one click, a **New space** card, or clear recovery prompts if FreeFlow is not yet installed or the Hero is temporarily unreachable.

<!-- mdbooklet:image width="100%" align="center" caption="The Blood FreeFlow home screen listing spaces across multiple Heroes, including quick creation and install status." -->
![Blood FreeFlow home screen across Heroes](img/01_home_heroes_spaces.png)

<!-- mdbooklet:image width="100%" align="center" caption="Blood FreeFlow home screen in Dark appearance — theme preference is shared across all Hero Blood windows." -->
![Blood FreeFlow home screen in Dark appearance](img/08_home_dark.png)

## Live Multi-Component Workspaces

Inside a space, FreeFlow lets you combine components from different Hero services in a single window without frames or visual clutter. In the example below, the **Free** layout displays live data from `hero_router`, `hero_proc`, and `hero_planner` simultaneously, while the minimal top bar provides navigation (`Back` / `Forward`), **Keep as start**, link sharing, layout switching, and **Add**.

<!-- mdbooklet:image width="100%" align="center" caption="A live Operations space in the Free layout combining Router, Processes, and Planner components side by side." -->
![Live Free layout with three Hero components](img/04_layout_free.png)

## Two Native Programs

Blood FreeFlow separates workspace execution from window rendering into two lightweight binaries:

<!-- mdbooklet:avoid-break-start -->
| Program | Runs On | Responsibility |
|---|---|---|
| `hfreeflow` | Every Hero | Stores spaces and sessions in SQLite, runs views on a server `Stage`, enforces access, and streams updates. |
| `hfreeflow_ui` | Desktop | Signs in via local `hero_router`, displays Heroes and spaces, paints native UI, and sends interactions. |
<!-- mdbooklet:avoid-break-end -->

## Why Native FreeFlow Feels Different

- **App-like focus, not scrolling pages.** The workspace fills the window; long lists scroll inside their own component.
- **Explicit and predictable.** Nothing connects or changes behind your back—you choose your Heroes and services.
- **Server state with local speed.** Typing, scrolling, and drag previews respond immediately while actions sync via the Hero.
- **Portable layouts.** Built-in layouts (`free`, `rows`, `sidebar`) are standard `.hview` happs bundled inside `hfreeflow`.
