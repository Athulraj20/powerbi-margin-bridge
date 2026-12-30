# Power BI | The margin bridge

Revenue grew 22.5% while profit fell 10%. Use a price, volume and unit cost bridge to explain why.

![Operating bridge](bridge.svg)

**Try the edge case** — [Why two profitable regions can hide a falling margin](FIELD-NOTE.md) · Reproducible Python exercise

## Scale lab

Open Margin.pbip in Power BI Desktop with project support enabled. Refresh the embedded Power Query table once. Select Region and Product to filter eight visuals. Check measures should equal zero. The 24,000 synthetic observations cover four regions, five products and twelve months. Run `python build.py` to regenerate the project. The smaller CSV below is a separate manual exercise.

```mermaid
flowchart LR
  N0["Power Query generator"]
  N1["24k observations"]
  N2["DAX decomposition"]
  N3["Regional decisions"]
  N0 --> N1 --> N2 --> N3
```

## Build in Power BI Desktop

1. Import sales.csv as **Sales**. Use text for Product and whole numbers for all other columns. One row represents one product across two comparable periods. Reject duplicate products.
2. Create each measure in measures.dax separately. Format margin as Percentage and financial measures as whole currency units.
3. Add a Product slicer and cards for Revenue, Profit and Margin. Place Product on matrix rows with Base Profit, Volume Effect, Price Effect, Cost Effect, Profit and Check. Use red for negative contributions. Check must be zero under every filter.
4. For a waterfall, create the disconnected Steps table from waterfall.dax. Sort Label by Position and create the Step Value measure. Use Label as category and Step Value as Y. The automatic total is current profit.

Run `python verify.py` locally to independently verify each product and the combined result. The SVG is a reference view. This is a source kit for Desktop, without a binary PBIX.

## Decision

| Product | Base profit | Volume | Price | Cost | Profit |
|---|---:|---:|---:|---:|---:|
| Core | 300 | +150 | -150 | -150 | 150 |
| Plus | 200 | 0 | +100 | 0 | 300 |
| Total | 500 | +150 | -50 | -150 | 450 |

Investigate Core supplier costs and discounting before increasing volume. The bridge values volume at old margin, then applies price and cost changes to current units. This assigns cross-effects to price and cost. Changing that convention changes attribution.

## Portfolio summary

Built a filter-aware Power BI profitability model with DAX iterators and a zero-residual reconciliation test, explaining a simulated fall from 25% to 18.37% margin.

All results use synthetic data. No production impact is claimed. Built for [Analyticliya](https://analyticliya.in/free-practice-tests).

## Desktop validation

The larger dataset is a separate scenario from the opening illustration. After refresh, margin was 37.69% overall and 38.00% for East. Both selections returned a zero reconciliation difference.

[Hands-on tutorial — Why more units sold produced less profit](TUTORIAL.md)
