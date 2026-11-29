"""Sends the 12 test cases of the orders workflow to PSense and prints each result.

  python3 run_tests.py [port]        (default port 8000)

Before you run it: launch stock_update, courier_stub and order_fulfilment_v2 in PSense SCD,
and start the Workflow API (Servers tab), so that review tickets can be raised.
The stock is set first: 20 blue mugs, 7 medium T-shirts, 2 red caps.
"""
import concurrent.futures as cf, json, os, sys, urllib.error, urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HERE = os.path.dirname(os.path.abspath(__file__))


def post(path, body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/{path}", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


def load(name):
    return json.load(open(os.path.join(HERE, "test-files", name)))


def show(name, code, body):
    r = (body or {}).get("result", body) if isinstance(body, dict) else body
    if isinstance(r, dict) and "status" in r:
        low = [f"{x['sku']} {x['left']} left" for x in (r.get("low_stock") or [])]
        print(f"{name:12} HTTP {code}  {r.get('status'):16} stock taken: {r.get('stock_taken')}  "
              f"{'low stock: ' + ', '.join(low) if low else ''}  {'; '.join(r.get('problems') or [])}")
    else:
        print(f"{name:12} HTTP {code}  {json.dumps(body)[:120]}")


def order(file, oid, **change):
    o = load(file)
    o["order_id"] = oid
    o.update(change)
    return o


print("set stock:", post("stock_set", load("0-stock.json"))[0])
ok = order("1-order-ok.json", "T-1001")
for name, body in [("1 normal", ok), ("2 low stock", order("2-order-low-stock.json", "T-1002")),
                   ("3 no label", order("3-order-label-down.json", "T-1003")),
                   ("4 too many", order("4-order-too-many.json", "T-1004")),
                   ("5 no items", order("5-bad-order.json", "T-1005")), ("6 repeat", ok),
                   ("7 same item", order("1-order-ok.json", "T-1007", items=[{"sku": "MUG-BLUE", "qty": 1, "unit_price": 12.5},
                                                                             {"sku": "MUG-BLUE", "qty": 1, "unit_price": 12.5}])),
                   ("8 unknown", order("1-order-ok.json", "T-1008", items=[{"sku": "HAT-GREEN", "qty": 1, "unit_price": 9.0}]))]:
    show(name, *post("order_paid_v2", body))

# two customers want the last 2 caps at the same moment
caps = {"items": [{"sku": "CAP-RED", "name": "Red cap", "stock": 2}]}
post("stock_set", caps)
a = order("1-order-ok.json", "T-1009", items=[{"sku": "CAP-RED", "qty": 2, "unit_price": 15.0}])
b = order("1-order-ok.json", "T-1010", items=[{"sku": "CAP-RED", "qty": 2, "unit_price": 15.0}])
with cf.ThreadPoolExecutor(2) as ex:
    ra, rb = ex.submit(post, "order_paid_v2", a), ex.submit(post, "order_paid_v2", b)
    show("9 race A", *ra.result())
    show("10 race B", *rb.result())

# the same order sent twice at the same moment
post("stock_set", caps)
c = order("1-order-ok.json", "T-1011", items=[{"sku": "CAP-RED", "qty": 1, "unit_price": 15.0}])
with cf.ThreadPoolExecutor(2) as ex:
    r1, r2 = ex.submit(post, "order_paid_v2", c), ex.submit(post, "order_paid_v2", c)
    show("11 twin A", *r1.result())
    show("12 twin B", *r2.result())
print("\nOrder ids start with T-. Send the file again with new ids if you want a fresh run (an id that was used is a duplicate).")
