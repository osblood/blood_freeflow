# Install, and your first space

**You start the window, sign in with your key, add a Hero and make a space.** That takes about five minutes.

## Install and start

You need Linux or macOS, and the folder `blood_freeflow` with `blood_lib` and `blood_oschema` beside it.

```bash
cd ~/hero/code/blood_freeflow
make setup         # looks what is missing, such as Blood itself, and installs it
make run           # builds both apps, puts them in ~/hero/bin, and starts the service
hfreeflow_ui       # opens the window
```

If your computer does not find `hfreeflow_ui`, use the whole path: `~/hero/bin/hfreeflow_ui`.

On a computer that only has to show the window, `make install` is enough.

The window needs two small apps on your computer: Hero Router, which reaches your Heroes and keeps your key, and Hero Proc, which keeps apps running. It looks for them at each start:

- When one is stopped, it is started.
- When one is missing or too old, the window says so. Press **Install** or **Update**.

## Sign in

You are known by a key, and not by an account somewhere. The first time you have two ways:

- **I am new here**: give your name and a password of 12 characters or more. You then see 12 words. **Write them on paper.** They are shown only once, and they are the only way back to your key when this computer is lost.
- **I have a key**: type the 12 words that you have, or choose the key file in your downloads.

After that your password is enough. Nobody can reset it for you.

## 1. Add a Hero

1. Press **Add a Hero**.
2. Paste the link or the key that the owner of the Hero sent you. Or choose a Hero in the list: these are the ones that your computer knows already, such as **This computer**.
3. Press **Add**.

When the Hero says "Freeflow is not on this Hero yet", press **Install**. Only an admin of that Hero sees this button.

## 2. Make a space

1. Press **New space** under your Hero.
2. Give it a **Name**. A **Description** helps when the name does not say it all.
3. Press **Icon and color** to make it easy to find.
4. Under **What it works with**, choose the services. Only those can be put in the space. You can change this later.
5. Press **Make the space**. It opens at once.

<!-- mdbooklet:image width="100%" align="center" caption="A space: its icon, its color, and what it works with." -->
![The screen of a space](img/02_space_edit_theme.png)

## 3. Add components

A new space is empty. Press **Add**, and click what you need. Today each component is the whole page of an app. A service can also offer small forms of it: a card, a row or a column. Then you press the form that you want. None of our services offers them yet.

<!-- mdbooklet:image width="100%" align="center" caption="Add, with examples of components that have small forms. Our services do not have these yet." -->
![The list of components to add](img/03_add_components.png)

## 4. Keep it

Put the components where you want them, and press **Keep as start**. From now on the space opens like this.
