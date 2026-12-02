"""Asks the backup workflow for two backups, a normal one and one that fails on purpose, and prints each reply.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch db_backup in PSense SCD, with MongoDB running.
The backups go to the folders in BACKUP_DIR and BACKUP_OFFSITE_DIR, and the log to database_backup.backup_log.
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


for name in ("1-backup-now.json", "2-too-small.json"):
    body = json.load(open(os.path.join(HERE, "test-files", name)))
    t = time.time()
    code, reply = post("backup_now", body)
    r = reply.get("result", reply) if isinstance(reply, dict) else {}
    print(f"\n{name}: HTTP {code} in {time.time() - t:.0f} s · {r.get('status')} · alert: {r.get('alert')}")
    if not r.get("status"):
        print("  " + json.dumps(reply)[:300])
        continue
    print(f"  file: {r.get('file_name')} ({r.get('size_bytes')} bytes)")
    print(f"  {r.get('databases')} databases, {r.get('collections')} collections, {r.get('documents')} documents,"
          f" {r.get('documents_read_back')} read back")
    if r.get("archives_kept") is not None:
        print(f"  removed: {', '.join(r.get('pruned') or []) or 'none'} · backups kept: {r.get('archives_kept')}")
    for problem in r.get("problems") or []:
        print(f"  problem: {problem}")
    time.sleep(1)
