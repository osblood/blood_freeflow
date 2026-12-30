# Blood Freeflow

Freeflow is the way a person interfaces with a Hero: it shows components in a space, and the person uses them or says what they want.
This is [hero_freeflow](https://forge.ourworld.tf/lhumina_research/hero_freeflow) as a native program in the language Blood.

It is made in steps. Each step is something a person can use. The first one is under way.

| Program | Where | |
|---|---|---|
| `hfreeflow` | `server/` | the service `blood_freeflow` on a Hero: spaces, sessions, and the components that run in them |
| `hfreeflow_ui` | `ui/` | the window |

```bash
make run               # build and install hfreeflow, and start it under hero_proc
make test              # unit tests
make test-integration  # the service that runs here, with components of hero_proc and of its planner
make app-run           # build and open the window
```

| Read | For |
|---|---|
| [What Freeflow is](docs/blood_freeflow_specs/01_what_freeflow_is.md) | the idea and the words |
| [The steps](docs/blood_freeflow_specs/07_the_steps.md) | what comes in which order |
| [Step 1](docs/blood_freeflow_specs/08_step_1.md) | the first program, in detail |
| [What the parts agree on](docs/contracts.md) | the engine, the service and the window: who does what |
| [Open questions](docs/blood_freeflow_specs/09_open_questions.md) | what has to be answered |

Work happens on the branch `development`.
