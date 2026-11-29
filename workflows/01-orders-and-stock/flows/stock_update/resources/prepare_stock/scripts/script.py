pd = input["proto_data"] or {}
rows, seen = [], set()
for item in (pd.get("items") or []):
    sku = str(item.get("sku") or "").strip().upper()
    if not sku or sku in seen:
        continue
    seen.add(sku)
    row = {"sku": sku, "stock": int(item.get("stock") or 0)}
    if str(item.get("name") or "").strip():
        row["name"] = str(item.get("name")).strip()
    rows.append(row)
output["proto_header"] = {"items": rows}
output["body"] = {"documents": rows}
