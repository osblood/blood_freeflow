#!/usr/bin/env python3
"""Pictures of the three layouts with real components of the services that run here: target/pictures/*.png.
First `make run`, and: ../blood_lib/scripts/build_window.py freeflow_pictures.main target/freeflow_pictures"""
import http.client, json, os, pathlib, re, socket, subprocess, time

REPO = pathlib.Path(__file__).resolve().parents[2]
ROUTER = os.path.join(os.environ.get("PATH_SOCKETS", os.path.expanduser("~/hero/var/sockets")), "local/hero_router/rpc.sock")
OUT = REPO / "target/pictures"
SIZES = [(1024, 700), (1920, 1080)]
THINGS = ["blood_planner/planner", "hero_proc/proc", "hero_proc/terminal"]


class Router(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.settimeout(20)
        self.sock.connect(ROUTER)


def ask(domain, method, params):
    c = Router("local")
    c.request("POST", f"/local/blood_freeflow/api/{domain}/rpc", json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}), {"Content-Type": "application/json"})
    got = json.loads(c.getresponse().read())
    if got.get("error"):
        raise SystemExit(f"{method}: {got['error']['message']}")
    return got["result"]


def picture(sid):
    """The whole picture, as a window that comes now gets it."""
    c = Router("local")
    c.request("GET", f"/local/blood_freeflow/api/session/events?sid={sid}", headers={"Accept": "text/event-stream"})
    r = c.getresponse()
    while True:
        line = r.readline().decode()
        if line.startswith("data:") and '"picture"' in line:
            c.close()
            return json.loads(line[5:])["picture"]


def sizes(text, layout, w, h):
    """How large each place becomes: what a window finds out by drawing it."""
    edge, side = 16 if w < 1200 else 24, min(520, int(w * 0.38))
    found = list(re.finditer(r"([0-9A-Za-z_-]{11})6Inside([^\n]*)", text))
    for m in found:
        wide = re.search(r"5width[.#]([0-9.]+);", m[2])
        high = re.search(r"6height[.#]([0-9.]+);", m[2])
        rest = w - 2 * edge - (side + 1.5 * edge if layout == "sidebar" and len(found) > 1 else 0)
        yield m[1], int(float(wide[1])) if wide else int(rest), int(float(high[1])) if high else h - 2 * edge


def size(sid, key, w, h):
    ask("session", "session_act", {"req": {"sid": sid, "deed": json.dumps({"do": "size", "key": key, "w": w, "h": h})}})


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    space = ask("space", "space_make", {"req": {"name": "test_pictures", "description": "", "services": ["hero_proc", "blood_planner"], "theme": {"icon": "", "color": ""}}})["sid"]
    try:
        for layout in ["free", "rows", "sidebar"]:
            for count in [0, 1, 2, 3]:
                if count == 0 and layout != "free":
                    continue
                inside = [{"id": f"c{i}", "is": THINGS[i]} for i in range(count)]
                sid = ask("session", "session_begin", {"req": {"space_sid": space, "view": {"id": "top", "is": f"blood_freeflow/{layout}", "inside": inside}}})["sid"]
                picture(sid)
                for w, h in SIZES:
                    size(sid, "", w, h)
                    for key, wide, high in sizes(picture(sid), layout, w, h):
                        size(sid, key, wide, high)
                    time.sleep(1.5)
                    text = OUT / "picture.txt"
                    text.write_text(picture(sid))
                    png = OUT / f"{layout}_{count}_{w}.png"
                    theme = "dark" if count == 2 else "light"
                    subprocess.run([REPO / "target/freeflow_pictures", "--scene", "session", "--theme", theme, "--size", f"{w}x{h}", "--snap", png], env={**os.environ, "PICTURE": str(text)}, check=True, stdout=subprocess.DEVNULL)
                    print(png, flush=True)
    finally:
        ask("space", "space_drop", {"sid": space})


main()
