# Spaces and Sessions

## A space

A space is a context, such as "Home", "Granite" or "My machines". It has:

| Part | Is |
|---|---|
| **name** | what it is called |
| **description** | what the space is about. People read it, and the agent starts from it |
| **services** | the services of the Hero that this space works with |
| **theme** | how it looks: an icon and a color. More can be added to it |
| **access** | who may do what with the space |
| **start** | the view that a new session begins with |

All of it can be edited at any time. A person has as many spaces as they want. A space lives on one Hero, and that Hero keeps it.

### Its services

The services say what the space can do. They decide:

- which components can be added
- what the agent knows about and works with
- which methods a flow of this space is made from

They give nobody new rights. What a person may do in a service is decided by that service.

### Who has access

Access is a list. Each line names a person, an agent or a group, and what they may do:

| Right | May |
|---|---|
| **read** | open the space, have sessions in it, and use its components |
| **write** | also change its name, description, services, theme and start |
| **admin** | also change the access, and delete the space |

Who makes a space is its first admin. A space always has at least one, and can have more.

## A session

A session is one journey through a space. It begins with the start of the space, and with a fresh agent.

A session has **members**: who is in it. It begins with only the person who opened it, and is private to its members. An admin of the space does not see the sessions of others.

So access belongs to the space, and members belong to the session. In a space that is open to a whole team, a person can have a session alone, one with a colleague, and one with everybody.

## A session is a flow

All that happens in a session is a list of steps. A step is:

1. someone does something in a component: a press, a choice, a form that is sent, an ask
2. the Hero carries it out
3. the view changes, in the way that the component says

Opening an item, moving a component and answering an ask are not special. Each is a step like any other. A component decides what its own step changes: itself, the component beside it, or the whole view.

Pointing, scrolling and typing are not steps. What was typed goes with the step that follows.

## Back and forward

**Back** and **forward** go along the steps, and show the view of each.

They change what is shown, and not what was done. After "delete the meeting", Back shows the earlier view, with the calendar of now: the meeting stays deleted.

A new step after going back begins another way from there. The first way stays in the session.

## The view is data

The view of a step is a tree of components, each with its **state**: the page it is on, what is chosen, what is filled in. What a service answered is not part of it, and is read again. So a view can be kept, sent and opened.

There are two links:

| Link | Holds | Who opens it |
|---|---|---|
| **to a view** | the space and the view itself | gets a new session of their own, which begins with that view |
| **to a session** | the session and the step | looks at that step of that session |

A link gives no access. Who opens it needs the right to read the space, and for a link to a session they have to be a member of it. Passwords and other secrets are never part of a state or a link.

"Keep as start" makes the view of now the start of the space. It needs the right to write.
