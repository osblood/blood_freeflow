#!/usr/bin/env python3
"""A session that ends the program each time it is worked on, and another one beside it. For run.sh, after `begin`.
The released program has no way to make it fail. So this waits until the record of the running program says that it works
on the bad session, and ends it just then: the process is held still while the record is read."""
import http.client, json, os, pathlib, signal, socket, subprocess, sys, threading, time

HOME = os.path.expanduser("~")
ROUTER = os.path.join(os.environ.get("PATH_SOCKETS", HOME + "/hero/var/sockets"), "local/hero_router/rpc.sock")
RECORD = pathlib.Path(os.environ.get("PATH_VAR", HOME + "/hero/var")) / "blood_freeflow/blood_freeflow.sqlite.running"
PROC = os.path.join(os.environ.get("BIN", HOME + "/hero/bin"), "hero_proc")


class Router(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.settimeout(20)
        self.sock.connect(ROUTER)


class Refused(Exception):
    pass


def ask(domain, method, params):
    c = Router("local")
    c.request("POST", f"/local/blood_freeflow/api/{domain}/rpc", json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}), {"Content-Type": "application/json"})
    got = json.loads(c.getresponse().read())
    if got.get("error"):
        raise Refused(got["error"]["message"])
    return got["result"]


class Window(threading.Thread):
    """Follows a session as a window does: a stream that breaks begins again, until the service says that it is over."""

    def __init__(self, sid):
        super().__init__(daemon=True)
        self.sid, self.pictures, self.over, self.left = sid, 0, None, False
        self.start()

    def run(self):
        while not self.over and not self.left:
            try:
                c = Router("local")
                c.request("GET", f"/local/blood_freeflow/api/session/events?sid={self.sid}", headers={"Accept": "text/event-stream"})
                r, name = c.getresponse(), ""
                while not self.over and not self.left:
                    line = r.readline().decode()
                    if not line:
                        break
                    if line.startswith("event:"):
                        name = line[6:].strip()
                    if line.startswith("data:") and name == "view.whole":
                        self.pictures += 1
                    if line.startswith("data:") and name == "session.over":
                        self.over = json.loads(line[5:])
            except (OSError, http.client.HTTPException, ValueError):
                pass
            time.sleep(0.1)


def at_work():
    return RECORD.read_text().split("\n")[0]


def process():
    all = json.loads(subprocess.run([PROC, "service", "ps", "hfreeflow", "--format", "json"], capture_output=True, text=True).stdout or "[]")
    return next((x["job"]["pid"] for x in all if x["job"]["status"] == "running"), None)


def wait(what, so, seconds=20):
    end = time.time() + seconds
    while not so():
        if time.time() > end:
            sys.exit(f"WRONG: not in {seconds} s: {what}")
        time.sleep(0.05)
    print(f"  {what}", flush=True)


def fail_in(sid):
    """Ends the program while it works on this session."""
    old, end = process(), time.time() + 60
    while time.time() < end:
        os.kill(old, signal.SIGSTOP)
        hit = False
        try:
            hit = at_work() == sid
            if hit:
                # It stands still a moment after the signal, and can have gone on until then.
                time.sleep(0.02)
                hit = at_work() == sid
            if hit:
                # Not SIGABRT: that is only heard when the process goes on, and by then it can work on the other session.
                os.kill(old, signal.SIGKILL)
        finally:
            if not hit: os.kill(old, signal.SIGCONT)
        if hit:
            wait("the program fails while it works on the bad session, and hero_proc starts it again", lambda: process() not in (None, old))
            return
        time.sleep(0.001)
    sys.exit("WRONG: the record never said that it works on the bad session")


def main():
    space = next(s for s in ask("space", "space_mine", {}) if s["name"] == "test_freeflow")["sid"]
    good = ask("session", "session_mine", {"space_sid": space})[0]["sid"]
    bad = ask("session", "session_begin", {"req": {"space_sid": space}})["sid"]
    ask("session", "view_add", {"req": {"sid": bad, "into": "", "component": {"id": "", "is": "hero_proc/proc"}}})
    beside, broken = Window(good), Window(bad)
    wait("two sessions are open", lambda: beside.pictures and broken.pictures)
    fail_in(bad)
    wait("both are open again", lambda: beside.pictures > 1 and broken.pictures > 1)
    fail_in(bad)
    wait("the bad session is not opened any more", lambda: broken.over)
    print(f"  its window hears: {json.dumps(broken.over)}")
    if not (broken.over.get("crashed") and broken.over.get("back") and "Go one step back" in broken.over["why"]):
        sys.exit("WRONG: that is not what the contract says")
    wait("the other one is open again", lambda: beside.pictures > 2)
    try:
        ask("session", "session_act", {"req": {"sid": bad, "deed": json.dumps({"do": "size", "key": "", "w": 1000, "h": 800})}})
        sys.exit("WRONG: the bad session took a deed")
    except Refused as why:
        print(f"  a deed in it is refused: {why}")
    card = next(c for c in ask("session", "session_mine", {"space_sid": space}) if c["sid"] == bad)
    if card["steps"] != 2 or len(ask("session", "session_read", {"sid": bad})["steps"]) != 2:
        sys.exit("WRONG: its steps are not all there")
    print("  it is in the list, with its 2 steps")
    pid = process()
    for _ in range(35):
        ask("session", "session_act", {"req": {"sid": good, "deed": json.dumps({"do": "size", "key": "", "w": 1240, "h": 820})}})
        time.sleep(1)
    if process() != pid or beside.over or beside.pictures != 3:
        sys.exit("WRONG: the other session did not go on")
    print("  the other session works for 35 s more, in the same process: hero_proc has not given up")
    ask("session", "session_go", {"req": {"sid": bad, "where": "back"}})
    again = Window(bad)
    wait("one step back, the bad session opens again", lambda: again.pictures)
    again.left = beside.left = True
    ask("session", "session_drop", {"sid": bad})


main()
