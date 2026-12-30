# The Agent

Every space has an agent. It is what answers when somebody asks. It is always there, and nobody has to add it.

## What it starts with

Each session starts the agent afresh. It knows what the space gives it:

- the name and the description of the space
- the services of the space, and what each can do
- the components that can be shown
- the view that the session begins with

This is its first prompt. To change what the agent knows, change the space: a better description or another service is there in the next session.

During the session it also knows the steps, so "the second one" and "do that again" have a meaning. It knows nothing of other sessions.

A session has one agent, for all its members. A person, another person and a coding agent ask the same one, and each can go on from what the others asked.

## From words to a flow

The agent does its work through **hero_reflex**, the service that makes a flow from an intention and runs it.

![From words to a flow](svg/05_ask.svg)

1. **It reads what was said.** There can be no intention in it, or one, or several. To "hi" it just says hi.
2. **It gives each intention to hero_reflex**, with the services that the space allows, what the space is about, and what is on the screen. Intentions that do not wait for each other go at the same time.
3. **hero_reflex makes a flow and runs it.** The agent shows where it is.
4. **It answers in a line**, from what came out, when there is something to say.

A flow that did well is kept by hero_reflex, and serves the next ask like it without being made again.

## When the view changes too

The agent judges whether the person also wants to see something. If so, that is part of the intention, and the flow calls Freeflow like any other service: it sets, adds, replaces or removes a component in this session.

| Said | The intention | The view |
|---|---|---|
| "hi" | none | stays |
| "turn off node 4", with the machines open | turn off node 4 | stays. The machines show it by themselves |
| "show me my machines" | show the machines | the flow puts them there |
| "node 1 and 2 side by side" | show node 1 and node 2 beside each other | the flow puts two components in a layout that fits |
| "make a meeting with Sacha and turn off node 4" | two, at the same time | shows the new meeting |
| "what does each machine cost me per day?" | work out the costs, and show them | the flow adds a component that the agent wrote for it |
| "do this every morning" | plan this flow | stays |
| "ask Sacha to look at this" | add Sacha to the session | stays |

All that a flow changes in the view belongs to one step of the session: the ask.

## Rules

- **Only the services of the space.** When another one is needed, it says which.
- **General.** What a service can do comes from the service itself. Nothing is written for one case.
- **Honest.** When a flow fails, it says at what. It does not say that something is done when it is not.
- **Never in the way.** While a flow runs, everybody can go on, and ask the next thing.
