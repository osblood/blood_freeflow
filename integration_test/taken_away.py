#!/usr/bin/env python3
"""A right that is taken away while a stream is open. By hand, on a Hero for development: for a minute a router key that is made up,
and that nobody has, may do everything on this Hero. First: make run, and build freeflow_integration, as run.sh does."""
import http.client, json, os, socket, subprocess, sys, time

KEY = "7e57" + "0" * 58 + "a1"
PROGRAM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../target/freeflow_integration")


class Router(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.settimeout(20)
        self.sock.connect(os.path.join(os.environ.get("PATH_SOCKETS") or os.path.expanduser("~/hero/var/sockets"), "local/hero_router/rpc.sock"))


def ask(method, **params):
    c = Router("local")
    c.request("POST", "/local/hero_router/api/remoting/rpc", json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}), {"Content-Type": "application/json"})
    got = json.loads(c.getresponse().read())
    if got.get("error"): raise SystemExit(f"{method}: {got['error']['message']}")
    return got["result"]


def mine(): return [g for g in ask("access_list") if g["subject"] == KEY]


def give(): ask("access_grant_set", data={"subject": KEY, "admin": True, "access": [], "note": "test_freeflow", "expires_at": int(time.time()) + 300})


def take():
    for g in mine(): ask("access_grant_delete", sid=g["sid"])
    assert not mine(), "the made-up key still has a right"


others = [g for g in ask("access_list") if g["subject"] != KEY]
try:
    give()
    p = subprocess.Popen([PROGRAM, "follow_as", KEY], stderr=subprocess.PIPE, text=True)
    first = ""
    while first not in ("open\n",) and not first.startswith("WRONG"):
        first = p.stderr.readline()
        if not first: break
    print(first, end="")
    if first == "open\n":
        time.sleep(3)
        take()
        print("the right is taken away after 3 s")
    print(p.communicate(timeout=90)[1], end="")
finally:
    give()
    try: subprocess.run([PROGRAM, "clean_as", KEY])
    finally: take()
assert [g["subject"] for g in others] == [g["subject"] for g in ask("access_list")], "the list of rights is not as before"
print("the list of rights is as before")
