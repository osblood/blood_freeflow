#!/usr/bin/env python3
"""The sign-in screens with a real key in the hero_router of this computer: made here, used, and thrown away.

    key_test.py PROGRAM

By hand, not with every change: hero_router keeps lines about it in its audit log, and what it noted when the key of this computer
was made. Nothing goes to the ledger, nobody else's key is used, and the 12 words and passwords are in no picture, no file of ours
and nothing that is printed. The key file that it makes in the downloads is removed.
"""
import os, re, secrets, sys, time
sys.dont_write_bytecode = True
import window_test as t
from blood_ui import Ui

NAME = f"test_key_{os.getpid()}"
FILE = os.path.expanduser("~/Downloads")


class Failed(Exception): pass


class Window(t.Window):
    """As the other test, but a failure says only what was awaited: the screen can have the words on it."""
    def start(self): self.ui("ui_start", window=t.WINDOW, command=[self.program, "--light"])

    def until(self, what, why, seconds=30):
        end = time.time() + seconds
        while time.time() < end:
            got = what()
            if got: return got
            time.sleep(0.2)
        raise Failed(why.split("\n")[0])

    def secret(self, label, text):
        # An empty one has its name on the group around it.
        at = self.until(lambda: re.search(rf'^(\w+)\s+(?:group|text field) "{label}"', self.all(label), re.M), f"no field {label}")
        self.ui("ui_click", on=at[1])
        self.ui("ui_key", keys=["cmd+a"])
        self.ui("ui_type", text=text)


def signing(method, **params): return t.ask(method, "hero_router", "signing", **params)


def standing():
    """All keys that the router has, without what is secret or passes by itself."""
    return (sorted((m["id"], m["status"], m["label"]) for m in signing("master_list")),
            sorted((w["id"], w["status"], w["label"], w["is_default"]) for w in signing("working_list", master_id="")),
            sorted(r["fingerprint"].lower() for r in signing("remote_master_list")))


MADE = set()


def mine():
    """The key of this test: by its name, and then by itself, for it comes back from a file without a name."""
    all = signing("master_list")
    MADE.update(m["public_fingerprint"] for m in all if m["label"] == NAME)
    return [m for m in all if m["public_fingerprint"] in MADE]


def device_keys(key): return [w for w in signing("working_list", master_id=f"remote:{key.lower()}") if w["status"] == "active"]


def throw_away(before):
    """Only the key of this test, and never one that was here before."""
    for m in mine():
        if m["id"] in [x[0] for x in before[0]]: raise Failed("a key of this name was here before")
        if m["status"] != "pending_purge": signing("master_delete", id=m["id"])
        signing("master_purge", id=m["id"])
        for r in signing("remote_master_list"):
            if r["fingerprint"].lower() == m["public_fingerprint"].lower() and r["fingerprint"].lower() not in before[2]: signing("remote_master_remove", fingerprint=r["fingerprint"])


def at_home(w):
    w.sees("No Heroes yet")
    if not w.has(NAME): raise Failed("home does not say who it is")
    if any(m["unlocked"] for m in mine()): raise Failed("the key is still open after signing in")


def out(w):
    w.menu("More", "Sign out")
    w.lacks("No Heroes yet")


def choose_way(w):
    """To the screen where one makes or brings a key, whoever else has a key here."""
    w.until(lambda: w.has("Someone else") or w.has("Bring a key here") or w.has("I am new here"), "no first screen")
    if w.has("Someone else"): w.click("Someone else", r"\w+")
    w.until(lambda: w.has("Bring a key here") or w.has("I am new here") or w.lines("button", "Back") or w.has("I have my 12 words"), "no way on")
    if w.has("I have my 12 words"): w.click("Back", r"[\w ]+")
    w.until(lambda: w.has("Bring a key here") or w.has("I am new here"), "no list of who it can be")


def new(w):
    choose_way(w)
    w.click("Make a new key" if w.has("Make a new key") else "I am new here", r"\w+")
    w.sees("Make your key")


def bring(w, how):
    choose_way(w)
    w.click("Bring a key here" if w.has("Bring a key here") else "I have a key", r"\w+")
    w.click(how, r"\w+")


def the_words(w):
    """From the screen, by where they stand: a number, and the word beside it."""
    at = [(int(x), int(y), s) for s, x, y in re.findall(r'^\w+\s+text "([a-z]{3,8}|\d{1,2})"[^\n]*?  at (-?\d+),(-?\d+) size', w.all("text"), re.M)]
    found = {}
    for x, y, s in at:
        if s.isdigit() and 1 <= int(s) <= 12:
            beside = sorted((x2 - x, s2) for x2, y2, s2 in at if s2.isalpha() and 0 < x2 - x < 120 and abs(y2 - y) < 12)
            if beside: found[int(s)] = beside[0][1]
    if sorted(found) != list(range(1, 13)): raise Failed(f"{len(found)} of 12 words are on the screen")
    return " ".join(found[i] for i in range(1, 13))


def password(w, text):
    if not w.has(NAME): raise Failed("this is not the screen of the key of this test")
    w.secret("Password", text)
    w.click("Sign in")


def use(w, before):
    first, second, third = (secrets.token_urlsafe(18) for _ in range(3))
    w.start()
    new(w)
    w.write("How others see you", NAME)
    w.secret("Password", "short")
    w.sees("At least 12 characters")
    if w.can("Make my key"): raise Failed("a short password is taken")
    w.secret("Password", first)
    w.secret("Password again", first)
    w.click("Make my key")
    w.sees("Write these 12 words down")
    words = the_words(w)
    if w.can("Go on"): raise Failed("one can go on without having written them down")
    w.click("I wrote them down", r"\w+")
    w.click("Go on")
    at_home(w)
    if w.has(words.split()[0] + " " + words.split()[1]): raise Failed("the words are still there")
    key = mine()[0]["public_fingerprint"]
    if len(device_keys(key)) != 1: raise Failed("this computer has no key for the person")
    print("made: a key, its 12 words, and this computer can act for it")

    out(w)
    w.sees("Type your password to go on.")
    password(w, second)
    w.sees("That is not your password")
    password(w, first)
    at_home(w)
    if len(device_keys(key)) != 1: raise Failed("signing in again made another key of this computer")
    print("signed out, a wrong password refused, signed in again with the same key of this computer")

    w.stop()
    w.start()
    w.sees("Type your password to go on.")
    password(w, first)
    at_home(w)
    out(w)
    print("after a new start of the window the password is asked again")

    made = mine()[0]["id"]
    signing("master_unlock", req={"id": made, "passphrase": first, "ttl_secs": 60, "reason": "a test saves its key file"})
    file = signing("master_export_file", req={"id": made, "secret": third, "dir": ""})
    signing("master_lock", id=made)
    try:
        w.stop()
        throw_away(before)
        w.start()
        bring(w, "I have my 12 words")
        w.write("apple river", " ".join(words.split()[:11]))
        w.write("How others see you", NAME)
        w.secret("Password", second)
        w.secret("Password again", second)
        w.click("Sign in")
        w.sees("These are 11 words: a key has 12")
        w.click("", "text field")
        w.ui("ui_key", keys=["cmd+a"])
        w.ui("ui_type", text=words)
        w.click("Sign in")
        at_home(w)
        if mine()[0]["public_fingerprint"] != key: raise Failed("the 12 words gave another key")
        out(w)
        print("thrown away, and back with its 12 words: the same key, with a new password")

        w.stop()
        throw_away(before)
        w.start()
        bring(w, "I have a key file")
        w.click(f"Key {key[:4].upper()} {key[4:8].upper()}")
        w.secret("Password", first)
        w.click("Sign in")
        w.sees("That password does not open this file")
        w.secret("Password", third)
        w.click("Sign in")
        w.sees("No Heroes yet")
        if mine()[0]["public_fingerprint"] != key: raise Failed("the file gave another key")
        out(w)
        print("thrown away, and back with its file: the same key, after a wrong password was refused")
    finally:
        if os.path.dirname(file) == FILE and os.path.basename(file).endswith(".hero-master"): os.remove(file)


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    before, kept = standing(), open(t.KEPT, "rb").read() if os.path.exists(t.KEPT) else None
    why = ""
    try:
        with Ui() as ui:
            w = Window(ui, os.path.abspath(sys.argv[1]), "")
            try: use(w, before)
            finally:
                try: w.stop()
                except Exception: pass
    except Failed as e: why = f"line {e.__traceback__.tb_next.tb_lineno}: {e}"
    # What the window or the router said can have the words in it.
    except Exception as e: why = f"line {e.__traceback__.tb_next.tb_lineno}: {type(e).__name__}"
    finally:
        throw_away(before)
        if kept is not None: open(t.KEPT, "wb").write(kept)
        elif os.path.exists(t.KEPT): os.remove(t.KEPT)
    if standing() != before: why += " The keys of this computer are not as they were."
    if why: sys.exit(why)
    print("ok: the sign-in screens, and the keys of this computer are as they were")
