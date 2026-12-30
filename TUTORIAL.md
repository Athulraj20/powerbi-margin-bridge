# Why more units sold produced less profit

Sales rise from 1,000 to 1,440. Profit slips from 400 to 360. Which change mattered most?

## Predict the result

Create two rows in Power BI using Enter Data. Base has 100 units, price 10 and unit cost 6. Current has 120 units, price 12 and unit cost 9. Compute profit as units times unit margin.

## Run a small counterexample

From the repository root run `python tutorial_check.py` with Python 3 and assertions enabled. This is a local logic check using synthetic records. It does not execute the platform engine.

Hold base margin fixed for the 20 extra units. That adds 80. Apply the price change to all 120 current units for another 240. The unit cost increase takes away 360. The net effect is minus 40.

## Compare with the project

In the [report project](Margin.Report), inspect the bridge with one product selected. For multiple products, calculate each effect per product before summing. Blended prices can hide product mix changes.

## Extend the exercise

Increase only current cost by one. Profit should drop by 120 and the bridge residual should stay zero. A different calculation order can allocate interaction effects differently. Document the convention.

[Analyticliya project walkthrough](https://analyticliya.in/projects/powerbi-margin-bridge) · [Project setup](README.md)
