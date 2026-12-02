import re
raw = input["proto_data"] or {}
email = str(raw.get("email") or "").strip().lower()
lead = {
    "email": email,
    "company": str(raw.get("company") or "Independent").strip(),
    "phone": re.sub(r"[^0-9+]", "", str(raw.get("phone") or "")),
    "is_business_email": not re.search(r"@(gmail|yahoo|hotmail|outlook)\.com$", email),
}
output["proto_header"] = lead
output["body"] = {"email": email, "update": {"$set": lead}}
