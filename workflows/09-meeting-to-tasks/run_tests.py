"""Sends the test meetings to the meeting workflow and prints what came back.

  python3 run_tests.py [port] [--recording]        (default port 8000)

It sends the weekly sync, the status chat, the transcript that is too short, and the weekly sync
a second time (it should create nothing new). With --recording, it also sends the recording.

Before you run it: launch meeting_tasks in PSense SCD, with Ollama running and qwen2.5 pulled,
and start the Workflow API (Servers tab), so that the tickets can be raised.
Each meeting takes about a minute. The recording needs the speech model (see the README),
and the first one takes about two minutes.
"""
import json, os, sys, time, urllib.error, urllib.request

ARGS = [a for a in sys.argv[1:] if a != "--recording"]
PORT = int(ARGS[0]) if ARGS else 8000
HERE = os.path.dirname(os.path.abspath(__file__))


def post(body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/meeting_transcript", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


def load(name):
    body = json.load(open(os.path.join(HERE, "test-files", name)))
    if body.get("audio_path"):
        # The transcribe script does not run in this folder, so it needs a full path.
        body["audio_path"] = os.path.normpath(os.path.join(HERE, body["audio_path"]))
    return body


cases = ["1-weekly-sync.json", "2-status-chat.json", "3-too-short.json", "1-weekly-sync.json"]
for name in cases + (["4-recording.json"] if "--recording" in sys.argv else []):
    t = time.time()
    code, reply = post(load(name))
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"\n{name}: HTTP {code} in {time.time() - t:.0f} s · {r.get('status')}")
    if r.get("source"):
        print(f"  source: {r.get('source')} · tasks found: {r.get('tasks_found')} · tickets created: {r.get('tickets_created')}"
              f" · Slack: {r.get('slack_summary')}")
        for task in r.get("tasks") or []:
            due = f" (due {task['due']})" if task.get("due") else ""
            quote = "" if task.get("evidence_found") else " · quote not found in the transcript"
            print(f"  {str(task.get('priority')):6} {task.get('assignee')}: {task.get('title')}{due}{quote}")
        if r.get("heard"):
            print("  heard: " + r["heard"])
