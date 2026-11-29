"""Asks the digest workflow for three digests and prints each one.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch ops_digest_v2 in PSense SCD. The numbers come from the orders and tickets
already in MongoDB, so run the orders workflow first if your database is empty.
"""
import json, sys, time, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


def post(body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/digest_now_v2", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


for name, body in [("preview", {"send": False}), ("again", {"send": False}), ("send", {"send": True})]:
    code, reply = post(body)
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"\n{name}: HTTP {code} · {r.get('digest_id')} · {r.get('status')} · delivery: {r.get('delivery')}")
    print("  " + str(r.get("text") or json.dumps(reply)[:300]).replace("\n", "\n  "))
    time.sleep(1.5)
