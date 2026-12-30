# The Agent

Every space has an agent. It is what answers when a person asks. It is always there, and nobody has to add it.

## What it starts with

Each session starts the agent afresh. It knows what the space gives it:

- the name and the description of the space
- the services of the space, and what each can do
- the components that can be shown
- the view that the session begins with

This is its first prompt. To change what the agent knows, change the space: a better description or another service is there in the next session.

During the session it also knows the steps, so "the second one" and "do that again" have a meaning. It knows nothing of other sessions.

## What it does with an ask

1. It makes a plan: the calls to make, in order. What can be done at the same time is done at the same time.
2. It makes them, and shows what it is doing.
3. It changes the view: shows the component that is needed, or changes the one that is there.
4. It answers in a line, when there is something to say.

| A person says | It |
|---|---|
| "show me my machines" | shows the machines |
| "node 1 and 2 side by side" | shows two components, in a layout that fits |
| "delete the meeting of Tuesday", with the calendar open | deletes it. The calendar stays, and shows it |
| "make a new event" | shows the new event with what it knows already, and asks for the rest |
| "what does each machine cost me per day?" | writes a component for it, when there is none |
| "do this every morning" | makes a flow of it, for hero_reflex |
| "ask Sacha to look at this" | adds Sacha to the session |

What it does is a step of the session, like a press of a person. There is no other way in.

## Rules

- **Only the services of the space.** Plans and flows are made from their methods. When another service is needed, it says which one.
- **With the rights of who asked.** It can do nothing that this person could not do.
- **General.** It knows what a service can do from the service itself. Nothing is written for one case.
- **Honest.** It says what failed. It does not say that something is done when it is not.
- **Never in the way.** While it works, a person can go on.

It asks a model through hero_router of its Hero. Which model that is, is a setting there.
