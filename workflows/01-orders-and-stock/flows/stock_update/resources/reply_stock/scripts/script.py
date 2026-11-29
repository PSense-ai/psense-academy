header = input["proto_header"] or {}
items = header.get("items") or []
output["body"] = {"status": "stock_set", "products": len(items), "items": items}
