from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
REVIEW_OVER = Decimal("20000")  # an invoice above this total goes to a person first
p = dict(input["proto_data"] or {})
problems = list(p.get("problems") or [])
amounts = dict.fromkeys(("subtotal", "discount_amount", "tax_amount", "total_due", "amount_minor"))
# The sums need four good numbers; a missing client email does not stop them.
if not [m for m in problems if not m.startswith("client_email")]:
    rate, hours, disc, tax = (Decimal(p[f]) for f in ("hourly_rate", "logged_hours", "discount_pct", "tax_pct"))
    # Each amount is rounded to the cent once, half up, in this fixed order.
    subtotal = (rate * hours).quantize(CENT, rounding=ROUND_HALF_UP)
    discount = (subtotal * disc / 100).quantize(CENT, rounding=ROUND_HALF_UP)
    tax_amount = ((subtotal - discount) * tax / 100).quantize(CENT, rounding=ROUND_HALF_UP)
    total = subtotal - discount + tax_amount
    amounts = {"subtotal": format(subtotal, "f"), "discount_amount": format(discount, "f"),
               "tax_amount": format(tax_amount, "f"), "total_due": format(total, "f"),
               "amount_minor": int(total * 100)}  # the total in cents, the form payment services expect
    if total > REVIEW_OVER:
        problems.append("total_due is above the review limit of " + format(REVIEW_OVER, "f"))
p.update(amounts)
p["problems"] = problems
output["body"] = p
