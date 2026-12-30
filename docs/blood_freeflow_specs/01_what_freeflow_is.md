# What Freeflow Is

Freeflow is the way a person interfaces with a Hero. It shows components in a space, and a person uses them, or says what they want.

You say "show me my machines", and your machines are there. You say "turn off node 4", and it is off and the screen shows it. You never look for the right app: you ask, or you put the component there yourself.

Blood Freeflow is a native program. Like the Blood Navigator, it draws everything itself, without a browser and without HTML.

## Five words

| Word | Is |
|---|---|
| **Hero** | keeps the spaces, runs the services, and does the work |
| **Space** | a context: what it is about, its services, its start, and who has access |
| **Session** | one journey through a space, alone or with others. A space has many |
| **Component** | anything that is shown, also the layout that holds the others |
| **Agent** | answers what is asked, and changes the screen for it. A space has one, and each session starts it afresh |

![What holds what](svg/01_model.svg)

There are no other things. A room is a space. Your own place is a space. A navigation bar, a sidebar, a chat, a calendar and a whole application are components.

## What it has to feel like

- **An app, not a website.** Nothing scrolls off the window. A long component scrolls inside itself.
- **Only what you asked for.** Nothing appears, connects or is chosen by itself.
- **The Hero remembers.** Close the window, take another computer, and go on where you were.
- **Fast.** A press shows at once that it was felt.

## Where this comes from

The specification of [hero_freeflow](https://forge.ourworld.tf/lhumina_research/hero_freeflow/src/branch/development/specs/01_freeflow.md) says how Freeflow began. Where this book says something else, this book counts.
