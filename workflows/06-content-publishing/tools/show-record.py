r"""Show the record that the flow content_repurpose stored for one test file.

Run it from the workflow folder. It needs pymongo (pip install pymongo); the Python inside PSense SCD has it.

  python3 tools/show-record.py test-files/3-finished-article.json

It only reads the database. It never changes anything and it calls no web address.
The digits of the LinkedIn post id are printed as stars, because the id leads to the real post.
Add --full to see them. Add --text to see the wording that was approved.
"""
import hashlib
import json
import re
import sys

from pymongo import MongoClient

# Where the node save_result writes (flows/content_repurpose/nodes/save_result.json).
MONGODB = "mongodb://localhost:27017/"
DATABASE = "content_repurpose"
COLLECTION = "content_drafts"
FIELDS = ["title", "status", "ticket_status", "publish_linkedin", "linkedin_post_id", "published"]
OPTIONS = ("--full", "--text")


def content_id_of(article):
    """The same rule as the flow's build_ticket step: the id comes from the url, or from the title."""
    title = re.sub(r"\s+", " ", str(article.get("title") or "")).strip()
    url = str(article.get("url") or "").strip()
    return "C-" + hashlib.sha1((url or title).lower().encode("utf-8")).hexdigest()[:10]


def shown(record, full=False, text=False):
    """The fields worth reading, with the digits of the post id hidden unless full is true."""
    out = {name: record.get(name) for name in FIELDS}
    if out["linkedin_post_id"] and not full:
        out["linkedin_post_id"] = re.sub(r"\d", "*", str(out["linkedin_post_id"]))
    if text:
        out["linkedin_post"] = record.get("linkedin_post")
    return out


def main(argv):
    files = [a for a in argv if a not in OPTIONS]
    if len(files) != 1:
        sys.exit("usage: show-record.py <test file> [--full] [--text]")
    with open(files[0], encoding="utf-8") as handle:
        content_id = content_id_of(json.load(handle))
    client = MongoClient(MONGODB, serverSelectionTimeoutMS=3000)
    records = list(client[DATABASE][COLLECTION].find({"content_id": content_id}))
    result = {"content_id": content_id, "records": len(records)}
    if records:
        result.update(shown(records[0], full="--full" in argv, text="--text" in argv))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
