# What the parts agree on

Three parts, each with its own folder. What stands here is the border between them.

| Part | Where | Does |
|---|---|---|
| the engine | `lib/happ` and `lib/happ_draw` | runs happs without a window, and draws them in one |
| the backend | `server/`, program `hfreeflow`, service `blood_freeflow` | spaces, sessions, steps; runs the components of each session |
| the window | `ui/`, program `hfreeflow_ui` | signs in, lists Heroes and spaces, shows a session |

The methods are in `services/blood_freeflow/oschemas/`.

## The engine

`happ` (namespace `happ`) has no window in it: `Folder`, `Prog`, `Rt`, and all that runs. `happ_draw` (namespace `happ_draw`) has `App` and all that draws. The Navigator uses both in one program, Freeflow has them in two.

Both began as a copy of the engine of the Navigator and are Freeflow's own now: they are in Git here, `lib.own` names them, and `make libs` leaves them alone. `happ_draw` also needs `lib/hero_core`, `lib/hero_theme`, `lib/hero` and `lib/hero_scene`, which `make libs` brings. As a dependency: `Dep { name: "happ", caps: [.Fs] }`, `Dep { name: "happ_draw", caps: [.Fs] }`.

```blood
/// What is drawn: a tree of nodes with what they say, and nothing of the program behind it.
pub struct Picture { .. }
pub fn Picture.new() -> Picture                                    // an empty page
pub fn Picture.encode(p: Picture) -> str                           // text for an event
pub fn Picture.decode(s: str) -> Picture fails { std.Malformed }
pub fn change(a: Picture, b: Picture) -> str                       // from a to b; "" when nothing changed: send nothing
pub fn Picture.apply(mut p: Picture, change: str) fails { std.Malformed }   // fails when it was made from another picture

/// What a person did: a press with what it brings, a value, a typed text, a menu, the size of a place ..
pub enum Deed { .. }
pub fn Deed.encode(d: Deed) -> str                                 // JSON
pub fn Deed.decode(s: str) -> Deed fails { std.Malformed }
pub fn Deed.is_step(d: Deed) -> bool                               // typing, scrolling, sizes and open menus are no steps
pub fn Deed.is_typing(d: Deed) -> bool

/// One component that runs on a stage.
pub struct Piece { pub id: str, pub place: str, pub form: str, pub title: str, pub rt: Rt, pub inside: Vec<str>, .. }

/// A tree of components that is drawn as one picture.
pub struct Stage { pub session: str, pub offset: i64, pub wide: i64, pub tall: i64, .. }
pub fn Stage.new(now: i64) -> Stage                                // all times: milliseconds since 1970
pub fn Stage.put(mut s: Stage, id: str, move f: Folder, service: str, state: str, place: str, form: str)   // "" as state: as it begins
pub fn Stage.missing(mut s: Stage, id: str, why: str, place: str, form: str)   // one that cannot be shown: its place says why
pub fn Stage.place(mut s: Stage, id: str, place: str, form: str)   // another place or form, it goes on running
pub fn Stage.tree(mut s: Stage, top: str, inside: Map<str, Vec<str>>)      // who stands in whom, in order
pub fn Stage.drop(mut s: Stage, id: str)
pub fn Stage.words(s: Stage, d: Deed) -> str                       // what this does, for the name of the step: "Save". Ask before `deed`
pub fn Stage.deed(mut s: Stage, d: Deed) -> Option<str>            // does it; the component it was in, .None when that is gone
pub fn Stage.state(mut s: Stage, id: str) -> str                   // JSON: the page and the states, without what services answered and without secrets
pub fn Stage.restore(mut s: Stage, id: str, state: str)            // back to such a state, without losing what is known
pub fn Stage.wants(mut s: Stage) -> Vec<(str, Want)>               // calls and streams, each with its component
pub fn Stage.reply(mut s: Stage, id: u64, body: std.Result<str, str>)
pub fn Stage.heard(mut s: Stage, id: u64, event: str, data: str)
pub fn Stage.stream_open(mut s: Stage, id: u64)
pub fn Stage.stream_end(mut s: Stage, id: u64, why: str)
pub fn Stage.tick(mut s: Stage, now: i64) -> bool                  // whether there is another picture. A few times in a second
pub fn Stage.dirty(s: Stage) -> bool                               // the same question, without time that passes: after `deed` or `reply`
pub fn Stage.picture(mut s: Stage) -> Picture
pub fn Stage.by_action(s: Stage, id: u64) -> bool                  // whether the call `id` came from an action, and not from a query
pub fn Stage.notify(mut s: Stage, text: str, tone: str)            // a notice: ok, info, warning, danger
```

And for one happ alone, without a stage: `Rt.picture`, `Rt.deed`, `Rt.state`, `Rt.restore`, `Rt.forget`.

Ids of calls, acts and nodes of different components never collide: each is mixed with the id of its component.

```blood
pub fn happ_draw.App.new_themed(move f: Folder, address: str, now: i64, dark: bool, theme) -> App   // a happ that runs in the window
pub fn happ_draw.App.over(move p: Picture, now: i64, theme: hero.theme.Theme) -> App                // or a picture that came from elsewhere
pub fn App.show(mut a: App, id: str, move p: Picture)              // what `Inside id` draws, here or in the happ of the window. "": the whole page of `over`
pub fn App.changed(mut a: App, id: str, change: str) fails { std.Malformed }   // only what changed in it
pub fn App.unshow(mut a: App, id: str)
pub fn App.on(mut a: App, move msg: Msg, mut cmds: ui.Cmds<Msg>)
pub fn App.tick(mut a: App, now: i64) -> bool                      // whether to draw again. A few times in a second
pub fn App.deeds(mut a: App) -> Vec<(str, Deed)>                   // what a person did in a picture from elsewhere, with its id. Take them after `on` and after `tick`, in order
pub fn App.forget(mut a: App)                                      // the states, arguments and answers of views that are not shown go, also those that Back keeps
pub fn App.focus(mut a: App) -> Option<ui.Input>                   // the field with `focus=true` of a page that just opened. Ask after `tick`: `ui_debug.Turn { changed, then: a.focus() }`
App.inset: ui.Insets                                               // the room that `draw` leaves around the page: 28 at the top on macOS
pub fn happ_draw.draw(a: App, mut v: ui.View<Msg>)
```

What is done in a picture from elsewhere comes out of `deeds`. What needs no answer the App does itself: the list of a picker, a text while it is typed, a tip, the middle of a graph, where a log stands, a drag until it is dropped. A press that is not answered soon is marked as busy until the next change. What is done in the happ of the window itself, it does at once.

A menu that is open in a session shows only in the window where it was opened. Drawers, dialogs and notices show in all. Light and dark are of the window: what a component says about them on a stage is left aside.

The size that `Inside id` gets is a deed for that picture too, `Deed.Size` with key 0: the engine that made it hears how large it is. After `App.show` all sizes are told again, as who sent the picture may be new.

A typed text shows at once, and is not written over by an older picture: each text has a number, and the picture says which one it has.

What a happ asks of the computer of the person (`Want.Copy`, `Paste`, `Save`, `Open`, `Launch`, `Read`) comes out of `Stage.wants` too. On a Hero it has to go on to the window in which it was asked: see `window.do` below. `App.rt.want` has those that come from the window itself, such as copying the lines of a log. The answer to `Read` and `Paste` is a deed: `Deed.File`, and `App.pasted(key, bytes)`, which makes a `Deed.Keys`.

## Components in each other

One element is new in hview:

```hview
for c in ui.inside key c.id
    Inside c.id width=.. height=.. movable=true resizable=true closable=true
        on moved: ..      # x, y, width, height: parts of the layout, 0 to 1
        on closed: ..
```

- `ui.inside` is a list of `{id, place, form, title, forms}`: what stands in this component, in order. `forms` are the names of the forms that it has.
- `Inside` draws the component with that id. The window tells the engine how large it became, and that component sees it as `ui.width` and `ui.height`; its form is `ui.form`. Without `height` it is as high as what is in it, and sees the height of the place around.
- An `Inside` with an id that is not there, or whose component cannot run, shows one line that says why.
- What moves and closes it shows only while the pointer is on it: a rim, 8 points from it, and a small bar above it. They stand in 16 points around the component, so they lie on nothing in it. In a `Stack`, leave these 16 points free around it. Where there is no such room, and everywhere outside a `Stack`, the component gives them from its own height: 16 above when it can be moved or closed, 16 below when it can be resized. So make the gap above such a component 16 smaller. At the sides the rim then lies on its edge: leave a little room there.
- `movable` and `resizable` are for an `Inside` in a `Stack` with `x=` and `y=`. While it is carried, nothing is said; `moved` comes when it is dropped. It stays there until the layout gives it another place, at most three seconds.
- `x`, `y`, `width`, `height` of `moved` are parts of the whole component that has the layout in it: times `ui.width` and `ui.height` they are points.
- An `Inside` of the window itself, for which `App.show` was not called yet, draws nothing.
- In a `Stack`, `x=` and `y=` put an element at that point, as `width=` in points: a layout where things stand freely.

A component knows its session as `ui.session` and its own id as `ui.component`. It changes the view with `blood_freeflow.session.view_*`, as every action calls a service.

`happ.otoml` names the forms and whether it is a layout:

```toml
layout = true

[forms.card]
width  = [240, 420]
height = [140, 260]
```

`About.layout: bool` and `About.forms: Vec<Form>` have them, with `Form { name: str, width: (u64, u64), height: (u64, u64) }`.

## The state of a component

`Stage.state` gives, and `Stage.put` and `Stage.restore` take:

```json
{"page": "jobs", "states": {"phase": "failed"}, "parts": {}, "tables": {}}
```

`page` and `states` are those of the view, by their names; that is all that needs to be written by hand. `parts` and `tables` are of the components and tables in it, by numbers that only the engine reads. States that a password is typed in are left out, and so is what a service answered and what is larger than 32 KB.

In what the engine writes, `"-"` in a record names the states that are nothing, and `"+"` those that were left out. A state that was left out keeps its value when one goes back in the same component, and begins as usual in a new one.

## The stream of a session

| Event | Data |
|---|---|
| `view.whole` | `{"nr": n, "picture": Picture.encode}` first, and when a window asks again |
| `view.change` | `{"nr": n, "change": change}`. A window that misses a number opens the stream again |
| `session.moved` | `{"now": step, "back": bool, "forward": bool, "differs": bool}`: what Back, Forward and Keep as start show |
| `session.over` | `{"why": ".."}` |
| `window.do` | `{"do": "copy", "text": ".."}`, `{"do": "save", "name": "..", "text": "..", "base64": bool}`, `{"do": "open", "address": "https://.."}`: what only the computer of the person can do. It goes to the windows of who did it |

`picture` and `change` are texts, not JSON objects: give them to `Picture.decode` and `Picture.apply` as they are.

Each window has a stream of its own, and its numbers begin at 1. To open it again: a new `session_watch`, without the id of a last event. `lagged` means the same as a missed number.

## What the schemas say, and why

- `Space` and `Session` are not `[rootobject]`: their generated methods (`space_set`, `session_list_full`, ..) would go around the access. So the types have `sid`, and there is only what stands in `90_rpc.oschema`.
- A person is named by their user_key, this Hero itself by `box`, and an admin without a user_key by the key of their router.
- Another layout is `view_set` with `is` on the top component: its id, and what stands in it, stay. `view_add` with `into: ""` on a view whose top is no layout puts both in a new *free* one.
- A new space begins with one empty layout: `{id: "top", is: "blood_freeflow/free"}`. An empty layout says "Nothing here yet".
- `place` is in the words of the layout: *free* has `x y width height`, parts of the layout from 0 to 1, with spaces between. *rows* has a number: the lowest stands at the top. *sidebar* has `side` or `main`. A place in the words of another layout counts as none, so nothing is lost when the layout changes and changes back.

## What a component may do

- It calls the services of its space, and nothing else. Two are always there: `blood_freeflow`, and of hero_router the questions about which services there are (`services.service_list`, `happ_list` and others like it, never keys, secrets or users). Anything else is answered with a line that says why.
- Of Freeflow it may read the spaces and its own session, and change only the view it stands in: `view_set`, `view_add`, `view_replace`, `view_remove`, `session_go`, `session_keep`. Not which services a space has: that decides what components may call, so it is for the window and for who calls the service.
- Only an action can change the view, not a query.
- It cannot follow the stream of Freeflow itself.
- `launch` puts the other happ in the view, at that page, when the space has its service. Else a notice says why.

## When a deed is a step

- When the kept view, so the tree and the states, is another one after it, or after the answer to a call that it made. What still changes until two seconds after its last call belongs to the same step.
- A deed that leaves the view as it was is none, also when it did something at a service: one that only fetches again, or a "Save" after which the page is the same. That is seen in the view, not in a list of names.
- What nobody did is none: a timer, a stream, the answer to a query. Typing, scrolling, sizes and menus alone are none either. What these changed goes with the next step.
- What was typed and is in no step is kept with the session when it is put down, and when the service stops. It is there again until somebody goes to another step. When the program crashes, only the steps are there.
- A state that is as the component begins is kept as `""`.
- What a state left out (`"+"`: what a service answered, or what is large) is not compared, neither for a step nor for `differs`. A new session begins without it, and nobody did anything.
- A session that no window follows is put down after a minute. It comes back from the step that is shown.
- In `session_mine`, `last` is what the last step with words did. When more sessions of the list have the same words, all but the oldest get a number: `Opened Garden (2)`.

## Two windows of different size

- One session has one stage, and that has one size: the last one that came, also when another window is used after that.
- The cheapest right behaviour: the window that somebody uses gives the size. For that a window sends its `Size` deeds again when it comes to the front, or is used after it was not. The service needs nothing for it.
- Both at their own size at the same time needs a stage for each size, with the same states. That is for step 3.

## When a component crashes

- A trap in Blood, such as an index out of bounds, ends the whole program, also when it is in a task of its own. `catch` does not see it. A happ that is wrong gives a line that says so. A trap is a mistake in our own code, which an odd happ or answer can bring out.
- hero_proc starts the program again after a second. Windows open their stream again and get the session at its last step. It gives up after 10 times in a row in which the program did not run for 30 seconds.
- After the second crash with the same session at work, that session is not opened by itself any more; the others go on. It stays in `session_mine` with its steps, and `session_read` gives them. A normal stop is never counted.
- The window gets that on the stream, as its first and last event: `session.over` with `{"why": "…", "crashed": true, "back": true}`. `why` is the text to show. `crashed` is only there in this case. `back`: there is a step before the one of now. A deed gets the same text as an error, with code -32061.
- What a window can offer: "One step back" is `session_go` with `where: "back"`, then open the stream again; only when `back` is true. "Begin a new session" is `session_begin`. "Try again" is `session_go` with the id of the step of now. Each `session_go` to a step, and each `view_*`, lets the closed session try again, and its count begins at 0.
- Which session was at work stands in a small file beside the database (`….sqlite.running`). When a crash was in no session, each that ran counts; for two of such crashes to close one, the second has to come within a minute after a start.

## Asked of the engine

All of it is there, under these names:

| Asked | Is |
|---|---|
| `Stage.session` | that |
| `Stage.move(id, place, form)` | `Stage.place(id, place, form)`: `move` is a word of the language |
| `Deed.is_typing`, `Stage.words`, `Stage.by_action`, `About.layout`, `About.forms` | those |
| a page in the state that `put` takes | a state that does not begin with `{` is an address: `jobs?phase=failed` |
| `App.show`, `App.unshow`, `App.changed`, `App.deeds`, `App.inset`, `App.forget` | those |
| what was pressed is marked as busy until the next change | by itself, after 0.2 s without one |
| `router_client.call` and `follow` with the name of another Hero | not of the engine |

By the window, later. These are there too:

| Asked | Is |
|---|---|
| `bg`, `color` and `border` take a color of one's own | `#rgb`, `#rrggbb` and `#rrggbbaa`, the same by day and by night |
| `focus=true` on a field of a page, also on `SecretInput` | `App.focus`, see above. Only of the happ of the window: a component in a session takes no keys away |
| `Inside` with an id that is only shown later | draws nothing until `App.show` |
| a `Button` with `full=true` | as wide as the column by itself |
| `Inside` with `height="fill"` tells the size that it has | its real height, also with other things above, under and beside it. The window needs no number |
| `Stage.words` of closing a dialog or a palette says that | "Closed New project"; without a title "Closed a dialog", "Closed a panel" or "Closed the search". "Closed Jobs" and "Moved Jobs" for a component. A row is called by what stands first in it. What would only be a value (on, a number, an id) gives "" |
| a `Button` is as wide as its text needs, also at a part of a point | yes, in each size; in a row that is too full the others give |
| `label=` on a `Row` or `Box` that can be pressed is its name for a screen reader, also when there are texts in it | yes, and on a `Column` and a `Text` |

## The window is a happ too

The screens of `hfreeflow_ui` are hview, in `ui/happ/`. The window runs them itself, and `Inside "session"` is where the picture of the Hero goes. So there is one way to draw. What these screens ask of the service `here` is answered by the window: what is installed, signing in, the list of Heroes, links.

## The look (step 1b)

What it does for a person: `blood_freeflow_specs/10_the_look.md`.

### New in hview, made by the engine

| Written | Does |
|---|---|
| `Ground kind="currents" tone="jade"` | the living background. As large as its place, takes no press, stands still with "reduce motion" and when the window is hidden. `kind`: currents, stream, none. `quiet=true`: weaker, behind a screen with much on it. `points=[{x, y}]`: where the lines of the stream run through, in points |
| `accent="ember"` on a container | everything in it has this accent, also what stands in an `Inside` |
| a tone as a color | `jade`, `amethyst`, `ember`, `ice`, `rose`, and each with `_soft`, `_line`, `_ink`: right by day and by night. `bg`, `color`, `border` and `tone` of `Icon` take them. Unknown ones are the accent |
| `Disc tone="jade" strong=true` | a circle as wide as its place, clear in the middle and fuller to its rim. `strong`: the one in the middle. `on click`. Where circles overlap, the press and the pointer mean the one whose middle is nearest, as a part of its size |
| `glide=true` on a child of a `Stack` with `x= y=` | with a new place or size it moves there in half a second. A new one comes in, and one that goes fades. It is the same one when its `key` is the same |
| `surface="glass"` | the glass of the input: light through it, and a soft shadow |
| `movable`, `resizable`, `closable` on any child of a `Stack` | as on `Inside`, with the same events |
| `carry="hero_planner/board"` on a `Box` or `Row` | it can be dragged away. `carry_name=` and `carry_icon=`: what hangs on the pointer |
| `on dropped:` on a `Stack`, `Box` or `Inside` | `what`, and `x`, `y` as parts of it, 0 to 1. While something is carried over it, it shows a fine grid |
| `raisable=true` on `Inside`, with `on raised:` | the small bar above it has a button to bring it to the front |

Colors, letters, distances and shadows are those of the design page. They stand in one place, `happ_draw` for what the engine draws and `ui/look.blood` for the theme.

### New in the service

- `Theme` has `ground: str` (currents, stream, "" is currents), and `color` may be the name of a tone.
- `Space` has `root: bool`. `space_root() -> Space` gives the directory, and makes it at the first call. `space_mine` leaves it out. Every admin of the Hero is admin of it.
- `SpaceCreateReq` has `access?` and `start?`, `SpaceUpdateReq` has `access?` (needs admin) and `start?`. There is always an admin left.
- Layouts: `blood_freeflow/side`, `stage`, `top`, `even`, `free`. `rows` and `sidebar` go on working and are not offered. In all of them the order in which things stand counts. A place in the words of *free* stays kept when the layout changes.
- `blood_freeflow/spaces` and `blood_freeflow/heroes` are components of every space, without a choice of services.
- A component leads the window somewhere with `open "freeflow:go/.."`: `space/<sid>`, `hero/<key>`, `new`, `me`, and `earlier/<sid>`, `edit/<sid>`. It goes the way of `window.do` with `open`. The window accepts these from a session, and nothing else that begins with `freeflow:`.

Domain `hero`:

```
HeroPeer = { key: str, name: str, description: str, may: str }   # may: what this Hero may do there: admin | use | none | ""
HeroCard = { key: str, name: str, description: str, icon: str, color: str
             shows: str                # nobody | members | everyone
             open: bool                # whether the caller may open the directory
             listed: bool              # whether `heroes` may be seen by the caller
             heroes: [HeroPeer] }
hero_card()                  -> HeroCard   @readonly
hero_look(path: [str])       -> HeroCard   @readonly   # the card of the last key, asked from Hero to Hero, each time only what is shown to everyone. At most 6
hero_change(shows: str)      -> HeroCard              # needs admin
```

`hero_card` and `hero_look` answer everybody who gets as far as this service; all else stays for the admins of the Hero. To someone who may not open the directory, `hero_card` gives only the key, unless `shows` is everyone.

### The window

- `here.heroes.around(path)` gives what lies around the one in the middle. It asks that Hero itself when this computer knows it, else through the way that one came, with `hero_look`. Only `Visit` puts a Hero in the list of this computer.
- More than eight around one: seven, and a petal that shows the next ones.
- The geometry of the flower is one table for one to eight petals, the same in the window and in `blood_freeflow/heroes`.
