pd = input["proto_data"] or {}
lane = next(iter(pd), None)
data = (pd.get(lane) or {}).get("data") or {}
body = data.get("proto_data")
body = body if isinstance(body, dict) else {}
if lane == "audio":
    if "_psense_error" in body:
        problem = body.get("_psense_error") or {}
        raise ValueError("The recording could not be turned into text: " + str(problem.get("error_message") or problem)[:300])
    heard = body.get("transcription") if isinstance(body.get("transcription"), dict) else {}
    transcript = str(heard.get("text") or "").strip()
    if len(transcript) < 40:
        raise ValueError("The recording holds too little speech to find tasks in (" + str(len(transcript)) + " characters heard).")
    source = "audio"
else:
    transcript = str(body.get("transcript") or "").strip()
    source = "text"
output["body"] = {
    "meeting_id": body.get("meeting_id"),
    "title": body.get("title"),
    "held_on": body.get("held_on"),
    "attendees": body.get("attendees"),
    "transcript": transcript,
    "source": source,
}
