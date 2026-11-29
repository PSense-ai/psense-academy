"""Sends the sample article (and one that is too short) to the article workflow and prints the results.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch content_atomizer_v2 in PSense SCD, with Ollama running and qwen2.5 pulled.
The article takes about half a minute: the local model reads every section.
"""
import json, os, sys, time, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HERE = os.path.dirname(os.path.abspath(__file__))


def post(body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/atomize_content_v2", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


for name in ("1-cron-to-queue.json", "2-too-short.json"):
    body = json.load(open(os.path.join(HERE, "test-files", name)))
    t = time.time()
    code, reply = post(body)
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"\n{name}: HTTP {code} in {time.time() - t:.0f} s · {r.get('status')}")
    if r.get("status"):
        print(f"  sections: {r.get('section_count')} · blurb: {r.get('newsletter_blurb_words')} words"
              f" (rewritten: {r.get('blurb_rewritten')})")
        for q in r.get("quote_cards") or []:
            print(f"  quote card ({q['section']}): \"{q['quote']}\"")
        print("  summary: " + (r.get("summary") or ""))
        print("  blurb: " + (r.get("newsletter_blurb") or ""))
