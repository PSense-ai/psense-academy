"""Puts the six help articles into the search index, then sends the five sample emails, and prints the results.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch kb_index and support_triage in PSense SCD, with Ollama running and qwen2.5 pulled,
and start the Workflow API (Servers tab) for the billing ticket.
The articles go first: a how-to question finds no answer until they are in the index.
The first article takes longest, while the search model (BAAI/bge-m3) loads. The first time, it is also downloaded.
"""
import json, os, sys, time, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HERE = os.path.dirname(os.path.abspath(__file__))


def post(route, body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/{route}", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


def send(route, folder):
    for name in sorted(os.listdir(os.path.join(HERE, "test-files", folder))):
        t = time.time()
        code, reply = post(route, json.load(open(os.path.join(HERE, "test-files", folder, name), encoding="utf-8")))
        yield name, code, time.time() - t, reply, reply.get("result", reply) if isinstance(reply, dict) else {}


print("Help articles (POST /kb_article):")
for name, code, secs, reply, r in send("kb_article", "help-articles"):
    print(f"  {name}: HTTP {code} in {secs:.0f} s · {r.get('title')} · chunks added: {(r.get('rag_index') or {}).get('chunks_added')}")

print("\nEmails (POST /support_email):")
for name, code, secs, reply, r in send("support_email", "emails"):
    print(f"\n{name}: HTTP {code} in {secs:.0f} s")
    if "case_id" not in r:
        print("  " + json.dumps(reply)[:160])
        continue
    print(f"  {r.get('category')} · {r.get('action')} · {r.get('status')} · top score {r.get('kb_top_score')}"
          f" · ticket {r.get('ticket_id') or '-'} · sent to customer: {r.get('sent_to_customer')}")
    print("  reason: " + str(r.get("reason")))
    if r.get("draft_reply"):
        print("  draft: " + r["draft_reply"].replace("\n", " "))
print("\nThe billing ticket is in PSense SCD under Tools > Workflow. The stored cases are in MongoDB, support_triage.support_cases.")
