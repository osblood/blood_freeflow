# What Freeflow Is

Freeflow is the main screen of a Hero. It arranges components in a space, and a person talks to it to get what they want.

You say "show me my machines", and your machines are there. You say "turn off node 4", and it is off and the screen shows it. You never look for the right app: you ask, or you put the component there yourself.

Blood Freeflow is a native program. It draws everything itself, without a browser and without HTML.

## Five words

| Word | Is |
|---|---|
| **Hero** | keeps the spaces, runs the services, and does the work |
| **Space** | a context: its components, how they are arranged at the start, and its members |
| **Session** | one journey through a space, alone or with others. A space has many |
| **Component** | anything that is shown in a space |
| **Conductor** | answers what is asked, and arranges the screen for it |

![What holds what](svg/01_model.svg)

There are no other things. A room is a space. Your own place is a space. A navigation bar, a chat, a calendar and a whole application are components.

## What it has to feel like

- **An app, not a website.** Nothing scrolls off the window. A long component scrolls inside itself.
- **Only what you asked for.** Nothing appears, connects or is chosen by itself.
- **The Hero remembers.** Close the window, take another computer, and the space is as it was.
- **Fast.** A press shows its effect at once.

## Where this comes from

The specification of [hero_freeflow](https://forge.ourworld.tf/lhumina_research/hero_freeflow/src/branch/development/specs/01_freeflow.md) says what Freeflow has to be. This book says the same for a native program, and in which order it is made.
