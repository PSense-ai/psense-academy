"""Sends the six sample milestones to the invoicing workflow and prints each invoice.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch invoice_create in PSense SCD, and start the Workflow API (Servers tab),
so that review tickets can be raised. Slack is optional. The milestones are made up for this demo.
"""
import json, os, sys, time, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("1-design-signoff.json", "2-odd-cents.json", "3-zero-hours.json",
         "4-over-limit.json", "5-no-client-email.json", "6-no-task-id.json")


def post(route, body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/{route}", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


for name in FILES:
    with open(os.path.join(HERE, "test-files", name), encoding="utf-8") as f:
        body = json.load(f)
    t = time.time()
    code, raw = post("milestone_done", body)
    try:
        reply = json.loads(raw or b"null")
    except ValueError:
        reply = raw.decode(errors="replace")
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"\n{name}: HTTP {code} in {time.time() - t:.1f} s")
    if not isinstance(r, dict) or "invoice_number" not in r:
        print("  " + json.dumps(reply)[:160])
        continue
    print(f"  {r['invoice_number']} · {r.get('status')} · {r.get('client_email') or 'no email'} · {r.get('currency')}")
    print(f"  subtotal {r.get('subtotal')} · discount {r.get('discount_amount')} · tax {r.get('tax_amount')} · total {r.get('total_due')}")
    print(f"  problems: {'; '.join(r.get('problems') or []) or 'none'}")
    print(f"  ticket: {r.get('ticket_id') or 'none'} · slack: {r.get('slack_notice')} · sent to client: {r.get('sent_to_client')}")
