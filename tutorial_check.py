def bridge(cost):
    base = 100*(10-6)
    current = 120*(12-cost)
    effects = (20*(10-6), 120*(12-10), -120*(cost-6))
    assert current-base == sum(effects)
    return current, effects

assert bridge(9) == (360,(80,240,-360))
assert bridge(10)[0] == 240
print("Profit and volume, price, cost effects:", bridge(9))
