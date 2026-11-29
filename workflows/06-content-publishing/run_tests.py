"""Sends the three test articles to the content publishing workflow and prints the replies.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch content_repurpose in PSense SCD, start the Workflow API (Servers tab),
and have Ollama running with qwen2.5 pulled.
A long enough article takes 5 to 30 seconds (the first takes longest, while the model loads).
It then waits for a person: the reply says accepted, with a ticket id. Nothing is posted yet.
"""
import json, os, sys, time, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HERE = os.path.dirname(os.path.abspath(__file__))


def post(body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/repurpose_content", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


for name in ("1-too-short.json", "2-draft-not-confirmed.json", "3-finished-article.json"):
    body = json.load(open(os.path.join(HERE, "test-files", name), encoding="utf-8"))
    t = time.time()
    code, reply = post(body)
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"\n{name}: HTTP {code} in {time.time() - t:.0f} s")
    if r.get("ticket_id"):
        print(f"  {r.get('status')} · awaiting: {r.get('awaiting')} · ticket: {r.get('ticket_id')}")
        print(f"  ticket name: Approve LinkedIn post: {body['title']}")
    else:
        print("  " + json.dumps(reply)[:160])

print("\nNext: in PSense SCD, open Tools > Workflow. Read each draft under Details (linkedin_post),")
print("then click Approve or Reject once. Reject the DRAFT one. A few seconds later, see the result:")
print("  python3 tools/show-record.py test-files/3-finished-article.json")
