#!/usr/bin/env python3
"""The main work in the window, on the real Freeflow of this Hero, in a window that is not on the screen.

    window_test.py PROGRAM [FOLDER]     FOLDER: where pictures go

It works as a person that does not exist, so nobody signs in and nothing goes to the ledger. It makes a space whose name starts
with test_, uses three components in it, and takes away the space and what it kept of that person.
"""
import json, os, re, subprocess, sys, time

LIB = os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")
sys.path.insert(0, f"{LIB}/testing")
from blood_ui import Ui, Refused

WINDOW, SPACE = "test_freeflow_ui", f"test_window_{os.getpid()}"
PERSON = f"7e57{os.getpid():036x}"
KEPT = os.path.expanduser(os.environ.get("PATH_VAR") or "~/hero/var") + "/hfreeflow_ui/kept.json"


class Window:
    def __init__(self, ui, program, pictures): self.ui, self.program, self.pictures, self.n = ui, program, pictures, 0

    def start(self, *more): self.ui("ui_start", window=WINDOW, command=[self.program, "--light", "--as", PERSON, *more])

    def stop(self): self.ui("ui_stop", window=WINDOW)

    def all(self, find=""): return self.ui("ui_elements", find=find) if find else self.ui("ui_elements")

    def lines(self, role, label): return re.findall(rf'^(\w+)\s+{role} "{re.escape(label)}[^\n]*?"([^\n]*?)  at (-?\d+),(-?\d+) size (\d+)x(\d+)', self.all(label), re.M)

    def until(self, what, why, seconds=20):
        """A Hero answers when it answers: looks again until it is so."""
        end = time.time() + seconds
        while time.time() < end:
            got = what()
            if got: return got
            time.sleep(0.2)
        raise AssertionError(f"{why}\n{self.all()}")

    def find(self, role, label, last=False): return self.until(lambda: self.lines(role, label), f"no {role} {label!r}")[-1 if last else 0]

    def click(self, label, role="button", last=False):
        # What moved between looking and pressing is looked for again.
        for left in (2, 1, 0):
            try: return self.ui("ui_click", on=self.find(role, label, last)[0])
            except Refused:
                if left == 0: raise
                time.sleep(0.5)

    def write(self, label, text):
        self.click(label, "text field")
        self.ui("ui_type", text=text)

    def has(self, text): return not self.all(text).startswith("nothing with")

    def sees(self, *texts):
        for t in texts: self.until(lambda: self.has(t), f"{t!r} is not there", 40)

    def lacks(self, text): self.until(lambda: not self.has(text), f"{text!r} is still there")

    def can(self, label): return any("[disabled]" not in x[1] for x in self.lines("button", label))

    def menu(self, menu, item):
        self.click(menu)
        self.click(item, r"[\w ]+")

    def add(self, name, shows):
        self.click("Add")
        self.sees("Add to the view")
        self.click(name)
        self.lacks("Add to the view")
        self.sees(shows)

    def picture(self, name):
        self.n += 1
        if self.pictures: open(f"{self.pictures}/{self.n:02}_{name}.png", "wb").write(self.ui.picture("ui_screenshot"))


def clipboard(): return subprocess.run(["pbpaste"], capture_output=True, text=True).stdout


def link(w, kind):
    subprocess.run(["pbcopy"], input=b"")
    w.menu("Copy link", kind)
    return w.until(lambda: clipboard() if clipboard().startswith("freeflow:") else "", "no link on the clipboard")


def use(w):
    # A person without a Hero adds the one on this computer. Nothing was added by itself.
    w.start()
    w.sees("No Heroes yet")
    w.picture("no_heroes")
    w.click("Add a Hero")
    w.click("This computer")
    w.sees("New space")
    w.click("New space")
    w.write("What is it about?", SPACE)
    for s in ("Router", "Proc", "Blood planner"): w.click(s)
    w.picture("new_space")
    w.click("Make the space")
    w.sees("Nothing here yet")
    assert not w.can("Back") and not w.can("Forward")
    # Three components, and each is a step.
    w.add("Planner", "Plan")
    w.until(lambda: w.can("Back"), "no step was made")
    w.add("Processes", "Services running")
    w.add("Router", "Peers")
    w.picture("three")
    # A press goes to the Hero, and is a step too.
    w.menu("Layout", "Sidebar")
    w.menu("Layout", "Rows")
    w.click("To-dos")
    w.sees("What has to be done?")
    w.picture("rows")
    w.click("Back")
    w.lacks("What has to be done?")
    assert w.can("Forward")
    w.click("Forward")
    w.sees("What has to be done?")
    w.until(lambda: not w.can("Forward"), "Forward did not go forward")
    # Typing shows at once, and the Hero follows.
    w.click("Search ⌘K")
    w.ui("ui_type", text="abc def")
    w.sees("abc def")
    w.picture("typed")
    w.ui("ui_key", keys=["Escape"])
    w.lacks("Type a command")
    view, step = link(w, "Link to this view"), link(w, "Link to this step")
    for l in (view, step): assert "secret" not in l and PERSON not in l
    # Kept: the next session begins like this one.
    w.click("Keep as start")
    w.until(lambda: not w.lines("button", "Keep as start"), "Keep as start is still offered")
    w.click("This computer")
    w.click(SPACE)
    w.sees("Services running", "Peers")
    assert not w.lines("button", "Keep as start"), "a new session differs from the start"
    w.click("This computer")
    # The earlier ones are there, and go on where they were.
    w.menu(f"More about {SPACE}", "Earlier sessions")
    w.sees("Earlier sessions", "ago")
    w.picture("earlier")
    w.ui("ui_click", on=re.search(r'^(\w+)\s+button "[^\n]* steps', w.all(" steps"), re.M)[1])
    w.until(lambda: w.can("Back"), "the earlier session has no steps")
    w.click("This computer")
    # Changed.
    w.menu(f"More about {SPACE}", "Edit")
    w.write("In a sentence or two", "Made by a test")
    w.click("Save")
    w.sees("Made by a test")
    w.picture("home")
    # A link, pasted.
    w.menu("More", "Open a link")
    w.write("Paste it here", "freeflow:nonsense")
    w.click("Open")
    w.picture("wrong_link")
    w.click("Your Heroes")
    w.menu("More", "Open a link")
    w.write("Paste it here", view)
    w.click("Open")
    w.sees("Services running", "Peers")
    # A link, as the argument with which the program is opened.
    w.stop()
    w.start(step)
    w.sees(SPACE, "Services running")
    w.until(lambda: w.can("Back"), "the step is not in its session")
    w.picture("from_link")
    print(w.ui("ui_check"))
    w.click("This computer")
    remove(w)
    # And the Hero goes off the list.
    w.menu("More about This computer", "Remove from the list")
    w.click("Remove", last=True)
    w.sees("No Heroes yet")


def remove(w):
    w.menu(f"More about {SPACE}", "Delete")
    w.picture("sure")
    w.click("Delete", last=True)
    w.lacks(SPACE)


def clean(w):
    """Takes away the space that a test that failed left."""
    w.start()
    w.sees("Test")
    time.sleep(3)
    if w.has(SPACE): remove(w)


def forget():
    """Takes the made-up person out of what the window keeps on this computer."""
    if not os.path.exists(KEPT): return
    kept = json.load(open(KEPT))
    kept["people"] = [p for p in kept["people"] if p["key"] != PERSON]
    if kept["people"] or kept["last"]:
        open(KEPT + ".new", "w").write(json.dumps(kept))
        os.replace(KEPT + ".new", KEPT)
    else: os.remove(KEPT)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    before = subprocess.run(["pbpaste"], capture_output=True).stdout
    with Ui() as ui:
        w = Window(ui, os.path.abspath(sys.argv[1]), sys.argv[2] if len(sys.argv) == 3 else "")
        try: use(w)
        except BaseException:
            try: w.picture("failed"); w.stop()
            except Exception: pass
            clean(w)
            raise
        finally:
            try: w.stop()
            except Exception: pass
            subprocess.run(["pbcopy"], input=before)
            forget()
    print("ok: Freeflow in its window")
