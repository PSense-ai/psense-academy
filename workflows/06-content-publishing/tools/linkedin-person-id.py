r"""Find the LinkedIn person id that belongs to the access token in your project's .env file.

Run it from the workflow folder, after you have put LINKEDIN_ACCESS_TOKEN in the .env of the
ops-automations project:

  python3 tools/linkedin-person-id.py path/to/ops-automations/.env

It asks LinkedIn "who is this token for?" and writes the answer into the same .env file as
LINKEDIN_PERSON_ID. The token and the id are never printed. Nothing is posted to LinkedIn.
The token must have been made with the permissions openid and profile.
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("usage: linkedin-person-id.py <path to the project's .env>")
ENV = Path(sys.argv[1])
if not ENV.is_file():
    sys.exit("There is no .env file at that path. Copy .env.example to the project folder as .env and add your token first.")
lines = ENV.read_text(encoding="utf-8").splitlines()
values = dict(line.split("=", 1) for line in lines if "=" in line and not line.strip().startswith("#"))
token = values.get("LINKEDIN_ACCESS_TOKEN", "").strip().strip('"')
if not token:
    sys.exit("LINKEDIN_ACCESS_TOKEN has no value in .env. Add your token first.")
request = urllib.request.Request("https://api.linkedin.com/v2/userinfo", headers={"Authorization": "Bearer " + token})
try:
    with urllib.request.urlopen(request, timeout=30) as response:
        who = json.loads(response.read().decode("utf-8"))
except urllib.error.HTTPError as error:
    sys.exit(f"LinkedIn refused the token (HTTP {error.code}). It may be wrong or expired, or made without the "
             f"permissions openid and profile.")
person_id = who.get("sub")
if not person_id:
    sys.exit("LinkedIn answered, but gave no person id. Make the token again with the permissions openid and profile.")
kept = [line for line in lines if not line.startswith("LINKEDIN_PERSON_ID=")]
kept.append("LINKEDIN_PERSON_ID=" + person_id)
ENV.write_text("\n".join(kept) + "\n", encoding="utf-8")
print("LinkedIn accepted the token. LINKEDIN_PERSON_ID is saved in .env.")
print("Launch the flows again in PSense SCD, so they read the new setting.")
