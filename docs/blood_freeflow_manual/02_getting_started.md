<!-- mdbooklet:page-break -->

# Getting Started and 5-Minute Walkthrough

You can go from a fresh install to a live multi-service workspace in under five minutes. This walkthrough guides you through launching `hfreeflow_ui`, connecting a Hero, creating your first space, adding components, and saving your layout as the space's default start view.

## Prerequisites and First Launch

Blood FreeFlow requires `hero_router` and `hero_proc` on your computer and the `blood_freeflow` service (`hfreeflow`) on the Hero you want to open. When `hfreeflow_ui` starts, it checks your local environment automatically:

- If `hero_router` or `hero_proc` is stopped, FreeFlow starts it for you.
- If a required local component is missing or outdated, FreeFlow explains why and offers a single **Install** or **Update** button.
- On first sign-in, choose **I am new here** to generate a 12-word master key with a password, or **I have a key** to import an existing 12-word phrase or `.key` file. Your master key stays protected inside `hero_router`—the window never reads it directly.

To build and launch both the local service and window from a repository checkout:

```bash
cd ~/hero/code/blood_freeflow
make run       # builds, installs, and restarts hfreeflow via hero_proc
make app-run   # builds and opens the native hfreeflow_ui window
```

## Step 1: Connect a Hero

After signing in, your home screen displays Heroes synced from `hero_ledger` as well as any Heroes you add locally.

1. Click **Add a Hero** in the top-right corner of the home screen.
2. Either paste a pairing link or key from a Hero owner, or pick a Hero already known to your local `hero_router` (such as **This computer**).
3. Click **Add** beside the Hero you want to appear on your home screen.

Nothing is added automatically—removing a Hero later only removes it from your list and never deletes data on the Hero.

## Step 2: Create and Style a Space

Each space defines a focused context and limits which services its components may call.

1. Under your Hero on the home screen, click **+ New space**.
2. Enter a **Name** (for example, `House by the lake` or `Operations`) and a concise **Description** explaining what the space is for.
3. Click **Icon and color** to assign a distinctive icon and accent color so the space stands out on your home screen.
4. Under **What it works with**, select the Hero services you want available in this space (for example, `Hero Planner`, `Hero Proc`, and `Hero Router`). Use the search field when a Hero runs many services.
5. Click **Make the space** (or **Save** when editing an existing space).

<!-- mdbooklet:image width="100%" align="center" caption="Editing a space: icon and color picker, description, and the services authorized for the space." -->
![Space editor with icon, color, and service selector](img/02_space_edit_theme.png)

## Step 3: Add Components to the View

A new space starts with an empty **Free** layout displaying *"Nothing here yet — Add a component to begin."*

1. Click **+ Add** in the top-right session bar.
2. Browse or search the **Add to the view** picker. Only components belonging to the services enabled on this space are offered, along with the adaptive forms each component supports (`Card`, `Row`, `Column`, `Page`).
3. Click a component to place it directly into the active layout. Repeat to bring two or three components onto the screen together.

<!-- mdbooklet:image width="100%" align="center" caption="The Add to the view modal listing components from the space's authorized services and their supported display forms." -->
![Add to the view component picker](img/03_add_components.png)

## Step 4: Arrange Layouts and Save as Start

Once your components are open, shape the workspace to match your task:

1. Click the **Layout** button in the top-right bar to switch between **Free**, **Sidebar**, and **Rows**.
2. In **Free** mode, hover near any component edge to drag, resize (48×32 snap grid), or close it.
3. Use **Back** and **Forward** in the top bar to step through every change made in the session.
4. Click **Keep as start** to save the current view as the space's default opening layout.

## Opening Built-In Layout Happs in Hero Navigator

FreeFlow's three layout happs (`free`, `rows`, `sidebar`) under `services/blood_freeflow/happs2/` can also be opened standalone in `hnav` (rendering their empty state when no session components are attached):

```bash
hnav --app services/blood_freeflow/happs2/free --light
hnav --app services/blood_freeflow/happs2/rows --light
hnav --app services/blood_freeflow/happs2/sidebar --light
```
