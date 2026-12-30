# The Conductor

The conductor is what answers when a person asks. It is part of each space and always there. Nobody adds or removes it.

## What it does with an ask

1. It makes a plan: the calls to make, in order. What can be done at the same time is done at the same time.
2. It makes them, and shows the step it is on.
3. It arranges the screen: opens the component that is needed, or changes the one that is there.
4. It answers in a line, when there is something to say.

| A person says | It |
|---|---|
| "show me my machines" | opens the machines |
| "node 1 and 2 side by side" | opens two components |
| "delete the meeting of Tuesday", with the calendar open | deletes it. The calendar stays, and shows it |
| the same, without the calendar | opens the calendar there first |
| "make a new event" | shows the new event with what it knows already, and asks for the rest |

It uses the same calls as a person's window to change a screen. There is no other way in.

## Rules

- **General.** It knows what a service can do from the service itself. Nothing is written for one case.
- **Honest.** It says what failed. It does not say that something is done when it is not.
- **No component for it?** It says so, and asks whether an agent should make one.
- **Never in the way.** While it works, a person can go on typing and asking.

## The models

It asks a model through hero_router of its Hero. Which model that is, is a setting there.
