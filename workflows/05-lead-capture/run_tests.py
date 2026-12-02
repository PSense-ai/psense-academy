"""Sends the five test leads to the lead workflow, in order, and prints each reply.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch lead_intake in PSense SCD, with MongoDB running.
For the Slack alert, put SLACK_WEBHOOK_URL in the project's .env before you launch.
Send the files a second time and is_new is false: there is one record per email.
"""
import json, os, sys, time, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("1-business-lead-messy.json", "2-same-lead-new-phone.json", "3-personal-address.json",
         "4-no-email.json", "5-second-business-lead.json")


def post(route, body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/{route}", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        text = e.read().decode(errors="replace")
        try:
            return e.code, json.loads(text or "null")
        except ValueError:
            return e.code, text


for name in FILES:
    body = json.load(open(os.path.join(HERE, "test-files", name), encoding="utf-8"))
    t = time.time()
    code, reply = post("receive_request", body)
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"\n{name}: HTTP {code} in {time.time() - t:.1f} s")
    if isinstance(r, dict) and "route" in r:
        print(f"  company: {r.get('company')} · phone: {r.get('phone')} · email: {r.get('email')}")
        print(f"  business: {r.get('is_business_email')} · new: {r.get('is_new')}"
              f" · alert: {r.get('alert')} · route: {r.get('route')}")
    else:
        print("  " + (reply if isinstance(reply, str) else json.dumps(reply))[:300])
