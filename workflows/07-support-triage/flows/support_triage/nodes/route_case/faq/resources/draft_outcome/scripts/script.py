answer = input["proto_data"] if isinstance(input["proto_data"], dict) else {}
draft = str(answer.get("draft") or "").strip()
search = answer.get("draft_retrieval") or {}
hits, top_score = search.get("hits"), search.get("top_score")
# The draft is ready only when a help article really matched the question: 0.65 sits between
# the scores measured for covered (0.73 and up) and uncovered (0.56 and down) questions.
matched = bool(hits) and isinstance(top_score, (int, float)) and top_score >= 0.65
if "_psense_error" in answer or not draft:
    status = "draft_failed"
else:
    status = "draft_ready" if matched else "needs_human"
output["body"] = {"action": "draft_reply", "status": status, "draft": draft,
                  "kb_hits": hits, "kb_top_score": top_score}
