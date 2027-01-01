# How it works

**The window only draws: everything that you see is made and kept on your Hero.**

![The window, the routers, and the Hero that does the work](svg/01_how_it_works.svg)

1. **You press something.** The window tells Hero Router on your own computer. That one knows where your Heroes are, and it keeps your key. The window never sees the key.
2. **It goes to the Hero.** The router there says who is calling. Then Freeflow decides whether you may do this.
3. **Freeflow does it there.** It asks the service, such as the planner, and notes the step. Then it sends what changed to each window that shows this session.

## What you notice of this

- **You can close the window at any moment.** Nothing is lost, because nothing is in the window.
- **Two windows show the same.** What you press in one, you also see in the other.
- **When a Hero is away, the view stays.** The window asks again by itself every few seconds, and goes on when the Hero is there again.
- **When one service stops, the others go on.** Only its own component says that something is wrong.

## What a component may do

A component can only call the services that you chose for the space. So when you put only the planner in a space, nothing in it can reach your other services.

## When a component makes Freeflow stop

Freeflow starts again by itself, and the window goes on. When the same session makes it stop a second time, Freeflow does not open that session any more by itself. You can then go one step back, try again, or begin a new session. All steps are kept.

## What is kept where

| What | Where |
|---|---|
| Your spaces, sessions and steps | on the Hero, in `~/hero/var/blood_freeflow/blood_freeflow.sqlite` |
| The list of your Heroes | on your computer, in `~/hero/var/hfreeflow_ui/kept.json`, and on the ledger when it can be reached |
| Your key | on your computer, with Hero Router, behind your password |

Who wants to know more, such as the methods of the service and the tests, finds it in the book *Blood Freeflow*, with the specifications.
