# What the parts agree on

Three parts, each with its own folder. What stands here is the border between them.

| Part | Where | Does |
|---|---|---|
| the engine | `blood_lib/lib/happ` and `blood_lib/lib/happ_draw` | runs happs without a window, and draws them in one |
| the backend | `server/`, program `hfreeflow`, service `blood_freeflow` | spaces, sessions, steps; runs the components of each session |
| the window | `ui/`, program `hfreeflow_ui` | signs in, lists Heroes and spaces, shows a session |

The methods are in `services/blood_freeflow/oschemas/`.

## The engine

`happ` (namespace `happ`) has no window in it: `Folder`, `Prog`, `Rt`, and all that runs. `happ_draw` (namespace `happ_draw`) has `App` and all that draws. The Navigator uses both in one program, Freeflow has them in two.

```blood
/// What a tree of nodes looks like now: all that `happ_draw` needs, and nothing of the program behind it.
pub struct Picture { .. }
pub fn Picture.encode(p: Picture) -> str          // text for an event
pub fn Picture.decode(s: str) -> Picture fails { std.Malformed }
/// What changed from `a` to `b`, small when little changed.
pub fn change(a: Picture, b: Picture) -> str
pub fn Picture.apply(mut p: Picture, change: str) fails { std.Malformed }

/// What a person did, as the engine takes it: an act with what it brings, a menu, a table, the size of a place.
pub enum Deed { .. }
pub fn Deed.encode(d: Deed) -> str
pub fn Deed.decode(s: str) -> Deed fails { std.Malformed }

/// One component that runs on a stage.
pub struct Piece { pub id: str, pub place: str, pub form: str, pub title: str, pub rt: Rt, pub inside: Vec<str> }

/// A tree of components that is drawn as one picture.
pub struct Stage { .. }
pub fn Stage.new(now: i64) -> Stage
pub fn Stage.put(mut s: Stage, id: str, move f: Folder, service: str, state: str, place: str, form: str)   // "" as state: as it begins
pub fn Stage.tree(mut s: Stage, top: str, inside: Map<str, Vec<str>>)                                      // who stands in whom, in order
pub fn Stage.drop(mut s: Stage, id: str)
pub fn Stage.deed(mut s: Stage, d: Deed) -> Option<str>      // the component it was in
pub fn Stage.state(s: Stage, id: str) -> str                 // JSON: the page and the states, without what services answered and without secrets
pub fn Stage.wants(mut s: Stage) -> Vec<(str, Want)>         // calls and streams, each with its component
pub fn Stage.reply(mut s: Stage, id: u64, body: std.Result<str, str>)
pub fn Stage.heard / stream_open / stream_end                // as those of Rt
pub fn Stage.tick(mut s: Stage, now: i64) -> bool
pub fn Stage.picture(mut s: Stage) -> Picture
```

Ids of calls, acts and nodes of different components never collide: each is mixed with the id of its component.

`happ_draw.App.over(picture, theme)` draws a picture that came from elsewhere. Its `on(msg)` gives deeds instead of doing them. What needs no answer it does itself: the list of a picker, a text while it is typed, a tip, the middle of a graph. An `App` with an `Rt` of its own does the deeds at once, so there is one way for both.

## Components in each other

One element is new in hview:

```hview
for c in ui.inside key c.id
    Inside c.id width=.. height=.. movable=true resizable=true closable=true
        on moved: ..      # x, y, width, height: parts of the layout, 0 to 1
        on closed: ..
```

- `ui.inside` is a list of `{id, place, form, title, forms}`: what stands in this component, in order.
- `Inside` draws the component with that id. The window tells the engine how large it became, and that component sees it as `ui.width` and `ui.height`; its form is `ui.form`.
- An `Inside` with an id that is not there, or whose component cannot run, shows one line that says why.
- What moves and closes it shows only while the pointer is on it.

A component knows its session as `ui.session` and its own id as `ui.component`. It changes the view with `blood_freeflow.session.view_*`, as every action calls a service.

`happ.otoml` names the forms and whether it is a layout:

```toml
layout = true

[forms.card]
width  = [240, 420]
height = [140, 260]
```

## The stream of a session

| Event | Data |
|---|---|
| `view.whole` | `{"nr": n, "picture": Picture.encode}` first, and when a window asks again |
| `view.change` | `{"nr": n, "change": change}`. A window that misses a number opens the stream again |
| `session.moved` | `{"now": step, "back": bool, "forward": bool, "differs": bool}`: what Back, Forward and Keep as start show |
| `session.over` | `{"why": ".."}` |

## The window is a happ too

The screens of `hfreeflow_ui` are hview, in `ui/happ/`. The window runs them itself, and `Inside "session"` is where the picture of the Hero goes. So there is one way to draw. What these screens ask of the service `here` is answered by the window: what is installed, signing in, the list of Heroes, links.
