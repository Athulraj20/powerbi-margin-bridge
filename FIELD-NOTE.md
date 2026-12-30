# Why two profitable regions can hide a falling margin

Two regions hold their own margins at 40% and 10%. Total revenue stays constant. Can the portfolio margin still drop? Change only the revenue mix and reconcile the result before creating a Power BI measure.

## Reproduce locally

Copy this block into a Python 3.10+ shell or run it as a script. It uses synthetic data and the standard library. Keep assertions enabled.

```python
from fractions import Fraction as F

def margin(rows):
    revenue = sum(r for r, profit in rows)
    return F(sum(p for r, p in rows), revenue) if revenue else None

before = [(800, 320), (200, 20)]
after = [(200, 80), (800, 80)]
assert margin(before) == F(34, 100)
assert margin(after) == F(16, 100)
assert margin([]) is None
assert all(margin([a]) == margin([b]) for a, b in zip(before, after))
print("Change in percentage points:", 100 * (margin(after) - margin(before)))
```

## Interpret the result

The simple mean remains 25% in both periods. The weighted margin loses 18 percentage points because more sales now come from the lower-margin region.

In a matrix with one row per region, use `DIVIDE(SUM(Sales[Profit]), SUM(Sales[Revenue]))`. Reconcile the total to the Python result. For a second exercise, change only the denominator using this [regional share walkthrough](https://analyticliya.in/lessons/pl-300/denominator).

Published by Analyticliya as a companion to [the original lab](TUTORIAL.md).
