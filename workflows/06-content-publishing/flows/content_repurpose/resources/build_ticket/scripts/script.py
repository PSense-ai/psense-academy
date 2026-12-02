import hashlib
import json
import re

pd = input["proto_data"] or {}
drafts = pd.get("drafts") or {}
if isinstance(drafts, str):
    drafts = json.loads(drafts)
title = re.sub(r"\s+", " ", str(pd.get("title") or "")).strip()
url = str(pd.get("url") or "").strip()
# The same article always gets the same id, so its record is updated, never duplicated.
content_id = "C-" + hashlib.sha1((url or title).lower().encode("utf-8")).hexdigest()[:10]
linkedin_post = str(drafts.get("linkedin_post") or "").strip()
# The approver reads this ticket in SCD. The draft travels inside it, so the steps
# after the wait can find it again.
output["body"] = {
    "ticket_type": "CONTENT_APPROVAL",
    "ticket_name": "Approve LinkedIn post: " + title[:120],
    "label": "1 LinkedIn post drafted from: " + title[:120],
    "status": "PENDING",
    "priority": 2,
    "user_name": "content_repurpose flow",
    "tags": ["content", "linkedin"],
    "ticket_config": {"content_id": content_id},
    "domain_payload": {
        "title": title,
        "url": url,
        "linkedin_post": linkedin_post,
        "content_id": content_id,
    },
}
