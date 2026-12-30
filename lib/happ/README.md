# happ

Runs a happ: a folder with `happ.otoml`, `views/*.hview` and `widgets/*.hview`. It began as a copy of the engine of the Navigator (blood_navigator e727b7c), and is Freeflow's own now.

| Package | Is | Has a window |
|---|---|---|
| `happ` | reads the files, holds the states, asks services, and makes the tree that is drawn | no |
| `happ_draw` | draws that tree with the native controls, and takes what a person does | yes |

`happ_scenes` is a program that draws components in a layout as PNG files, to look at.

A server that runs happs takes `happ` alone. `happ_draw` needs the packages of poraui: `hero`, `hero.core`, `hero.theme`, `hero.scene`.

A happ in the window itself:

```blood
let folder = happ.open_folder(dir)?               // or happ.open_texts([...]), out of a program
let app = happ_draw.App.new(move folder, "main", now, dark)
// draw:  happ_draw.draw(app, mut v)              on a message:  app.on(move msg, mut cmds)
// every turn: app.tick(now), then carry out what is in app.rt.want, and give the answers to app.reply(id, body)
```

Happs that run somewhere else, many as one page:

```blood
let s = happ.Stage.new(now)                       // there: s.put(..), s.tree(..), and every turn s.tick(now) and s.wants()
let text = s.picture().encode()                   // and after each change happ.change(before, s.picture())
let app = happ_draw.App.over(happ.Picture.decode(text)?, now, theme)   // here
// app.changed("", change)?                       for (_, deed) in app.deeds() { .. deed.encode() .. }, there s.deed(Deed.decode(..)?)
```

| File | Has |
|---|---|
| `picture.blood` | what is drawn, as text, and what changed in it |
| `deed.blood` | what a person did |
| `stage.blood` | many components in each other |
| `state.blood` | the page and the states of a component, to keep and to go back to |
| `term.blood` | the shells in a page |

More: `docs/contracts.md`.
