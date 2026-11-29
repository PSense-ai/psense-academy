from decimal import Decimal, InvalidOperation

# The four numbers are read as exact decimals: no floats, and no AI model.
p = dict(input["proto_data"] or {})
problems = []
for field, default in (("hourly_rate", None), ("logged_hours", None), ("discount_pct", "0"), ("tax_pct", "0")):
    raw = p.get(field)
    if raw is None or str(raw).strip() == "":
        raw = default
    try:
        value = None if raw is None or isinstance(raw, bool) else Decimal(str(raw).strip())
    except InvalidOperation:
        value = None
    if value is not None and not value.is_finite():
        value = None
    # Kept as text such as "42.5", so no later step can turn a number into a float.
    p[field] = format(value, "f") if value is not None else ("" if raw is None else str(raw))
    if field.endswith("_pct") and (value is None or not 0 <= value <= 100):
        problems.append(field + " must be between 0 and 100")
    elif not field.endswith("_pct") and (value is None or value <= 0):
        problems.append(field + " must be a number above 0")
p["problems"] = problems
output["body"] = p
