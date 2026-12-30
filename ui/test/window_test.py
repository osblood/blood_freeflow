#!/usr/bin/env python3
"""The main work in the window, on the real Freeflow of a Hero, in a window that is not on the screen.

    window_test.py PROGRAM [FOLDER] [--hero NAME]     FOLDER: where pictures go. NAME: as hero_router of this computer calls
                                                      another Hero, on which this one may do everything. Else this computer

It works as a person that does not exist, so nobody signs in and nothing goes to the ledger. It makes a space whose name starts
with test_, uses three components in it, and takes away the space and what it kept of that person.
"""
import http.client, json, os, re, signal, socket, subprocess, sys, time

LIB = os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")
sys.path.insert(0, f"{LIB}/testing")
from blood_ui import Ui, Refused

WINDOW, SPACE = "test_freeflow_ui", f"test_window_{os.getpid()}"
PERSON = f"7e57{os.getpid():036x}"
# The Hero: how it stands in a path, and in the window. What the page To-dos of its planner says, the one in Blood or the older one.
HERO, TITLE, TODOS = "local", "This computer", "What has to be done?"
KEPT = os.path.expanduser(os.environ.get("PATH_VAR") or "~/hero/var") + "/hfreeflow_ui/kept.json"


class Window:
    def __init__(self, ui, program, pictures): self.ui, self.program, self.pictures, self.n = ui, program, pictures, 0

    def start(self, *more): self.ui("ui_start", window=WINDOW, command=[self.program, "--light", "--as", PERSON, *more])

    def stop(self): self.ui("ui_stop", window=WINDOW)

    def all(self, find=""): return self.ui("ui_elements", find=find) if find else self.ui("ui_elements")

    def lines(self, role, label):
        """What has this name, or else what begins with it."""
        for more in ("", r"[^\n]*?"):
            got = re.findall(rf'^(\w+)\s+{role} "{re.escape(label)}{more}"([^\n]*?)  at (-?\d+),(-?\d+) size (\d+)x(\d+)', self.all(label), re.M)
            if got: return got
        return []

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
        self.click(f"Add {name}")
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
    if HERO != "local":
        w.write("Find one of", TITLE)
        # The list follows the text a moment later.
        w.lacks("The Hero that runs here")
    w.click(f"Add {TITLE}")
    w.sees("New space")
    w.click("New space")
    w.write("What is it about?", SPACE)
    for s in ("Router", "Processes", "Planner"):
        # A Hero with many services shows only the first ones.
        if w.lines("text field", "Find one of"):
            w.click("Find one of", "text field")
            w.ui("ui_key", keys=["cmd+a"])
            w.ui("ui_type", text=s)
        w.click(s)
    w.picture("new_space")
    w.click("Make the space")
    w.sees("Nothing here yet")
    assert not w.can("Back") and not w.can("Forward")
    # Three components, and each is a step.
    w.add("Planner", "Plan")
    w.until(lambda: w.can("Back"), "no step was made")
    w.add("Processes", "Services running")
    w.add("Router", "Peers")
    # The dialog fades.
    time.sleep(0.6)
    w.picture("three")
    # A press goes to the Hero, and is a step too.
    w.menu("Layout", "Sidebar")
    w.menu("Layout", "Rows")
    w.click("To-dos")
    w.sees(TODOS)
    w.picture("rows")
    w.click("Back")
    w.lacks(TODOS)
    assert w.can("Forward")
    w.click("Forward")
    w.sees(TODOS)
    w.until(lambda: not w.can("Forward"), "Forward did not go forward")
    # Typing shows at once, and the Hero follows.
    w.click("Search")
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
    w.click("Back to your Heroes")
    w.click(SPACE)
    w.sees("Services running", "Peers")
    assert not w.lines("button", "Keep as start"), "a new session differs from the start"
    w.click("Back to your Heroes")
    # The earlier ones are there, and go on where they were.
    w.menu(f"More about {SPACE}", "Earlier sessions")
    w.sees("Earlier sessions", "ago")
    w.picture("earlier")
    w.ui("ui_click", on=re.search(r'^(\w+)\s+button "Go on: [^\n]* steps"', w.all("Go on: "), re.M)[1])
    w.until(lambda: w.can("Back"), "the earlier session has no steps")
    w.click("Back to your Heroes")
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
    w.click("Back to your Heroes")
    remove(w)
    # And the Hero goes off the list.
    w.menu(f"More about {TITLE}", "Remove from the list")
    w.click("Remove", last=True)
    w.sees("No Heroes yet")


def remove(w):
    w.menu(f"More about {SPACE}", "Delete")
    w.picture("sure")
    w.click("Delete", last=True)
    w.lacks(SPACE)


class Router(http.client.HTTPConnection):
    """hero_router of this computer, on its socket."""
    def __init__(self): super().__init__("local", timeout=20)

    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.settimeout(self.timeout)
        self.sock.connect(os.path.expanduser(os.environ.get("PATH_SOCKETS") or "~/hero/var/sockets") + "/local/hero_router/rpc.sock")


def ask(method, service="blood_freeflow", domain="space", **params):
    c = Router()
    c.request("POST", f"/{HERO}/{service}/api/{domain}/rpc", json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}), {"Content-Type": "application/json"})
    answer = json.loads(c.getresponse().read())
    c.close()
    if "result" not in answer: raise RuntimeError(f"{method}: {answer.get('error')}")
    return answer["result"]


def sweep():
    """Takes away every space of this test, also of one that was broken off, without the window. The service may be on its way back."""
    end = time.time() + 30
    while True:
        try: return sweep_once()
        except (RuntimeError, OSError, ValueError):
            if time.time() > end: raise
            time.sleep(1)


def sweep_once():
    for s in ask("space_mine"):
        if s["name"].startswith("test_window_"): ask("space_drop", sid=s["sid"])
    left = [s["name"] for s in ask("space_mine") if s["name"].startswith("test_window_")]
    assert not left, f"these spaces are still there: {left}"


def forget():
    """Takes the made-up person out of what the window keeps on this computer."""
    if not os.path.exists(KEPT): return
    kept = json.load(open(KEPT))
    kept["people"] = [p for p in kept["people"] if not p["key"].startswith("7e57" + "0" * 20)]
    if kept["people"] or kept["last"]:
        open(KEPT + ".new", "w").write(json.dumps(kept))
        os.replace(KEPT + ".new", KEPT)
    else: os.remove(KEPT)


if __name__ == "__main__":
    if "--hero" in sys.argv:
        at = sys.argv.index("--hero")
        name = sys.argv[at + 1]
        del sys.argv[at:at + 2]
        TITLE = next((r["remote"].get("label") or name for r in ask("remote_view_list", "hero_router", "remoting") if r["remote"]["name"] == name), "")
        if not TITLE: sys.exit(f"hero_router of this computer knows no Hero {name}")
        HERO = name
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    # Broken off from outside, it cleans up too.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit("broken off"))
    before, began = subprocess.run(["pbpaste"], capture_output=True).stdout, time.time()
    sweep()
    if "blood_planner" not in ask("space_services"): TODOS = "All to-dos"
    try:
        with Ui() as ui:
            w = Window(ui, os.path.abspath(sys.argv[1]), sys.argv[2] if len(sys.argv) == 3 else "")
            try: use(w)
            except Exception:
                try: w.picture("failed")
                except Exception: pass
                raise
            finally:
                try: w.stop()
                except Exception: pass
    finally:
        subprocess.run(["pbcopy"], input=before)
        forget()
        sweep()
    print(f"ok: Freeflow in its window, {time.time() - began:.0f} seconds")
