"""Sends the receipt test cases to PSense and prints each result.

  python3 run_tests.py [port]        (default port 8000)

Before you run it:
  1. Copy the three pictures from receipts/ into your receipts folder (RECEIPT_INBOX in the project's .env).
  2. Launch receipt_ledger_v2 in PSense SCD, and start the Workflow API (Servers tab) for the audit tickets.
Each receipt takes a few seconds: the local vision model reads it.
"""
import json, sys, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


def post(body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/receipt_uploaded_v2", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


for name, body in [("cafe", {"file_name": "cafe.png", "submitted_by": "Priya"}),
                   ("office", {"file_name": "2-office-supplies.png", "submitted_by": "Imran"}),
                   ("not a receipt", {"file_name": "3-not-a-receipt.png", "submitted_by": "Dana"}),
                   ("missing file", {"file_name": "no-such-receipt.png"}),
                   ("path in name", {"file_name": "..\\notes.txt"})]:
    code, reply = post(body)
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"{name:14} HTTP {code}  {r.get('status')}  total {r.get('total')}  computed {r.get('computed_total')}"
          f"  ticket {'yes' if r.get('ticket_id') else 'no'}")
    for p in (r.get("problems") or []):
        print("               " + p)
