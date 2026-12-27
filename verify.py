import csv

with open("sales.csv", newline="") as stream:
    rows = list(csv.reader(stream))[1:]
assert len({r[0] for r in rows}) == len(rows)
results = []
for name, *values in rows:
    q, p, c, units, price, cost = map(int, values)
    base = q * (p - c)
    effects = [(units - q) * (p - c), units * (price - p), units * (c - cost)]
    profit = units * (price - cost)
    assert base + sum(effects) == profit
    results.append([q*p, units*price, base, *effects, profit])
assert list(map(sum, zip(*results))) == [2000, 2450, 500, 150, -50, -150, 450]
print("Reconciled", results)
