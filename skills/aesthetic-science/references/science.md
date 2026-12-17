# Scientific decisions

## Bind a claim to a measurement

For each consequential claim, keep a traceable path from source and version through inclusion rules, transformations, statistic, visual mapping and sentence. Keep observed, simulated, fitted, forecast and schematic layers distinguishable. Use the reader's unit and sufficient precision to avoid false ties. Work at full precision until display.

Before plotting, state the independent unit and any pairing, repeated measures or clustering. Check keys, units, dates and time zones, missing values, exclusions, denominators, invalid ratios and sample sizes after filtering. Include unsuccessful runs when the question is total expenditure. A failure with measured cost differs from an unobserved run.

Before describing a change as an improvement, identify the target or preferred direction and who set it. In acoustics, a shorter reverberation time can suit speech but be unwelcome for music. When the goal is unknown, describe the change.

**A denominator test.** Two tasks cost 100 and 1 units at baseline, then 80 and 2. Total cost changes by 82/101 − 1 = −18.8%. Giving each task equal weight, the mean of the two ratios is 1.4, a 40% increase. One of two tasks got cheaper. Show the statistic that answers the question, and name it. For a rate that moves from 20% to 25%, report +5 percentage points or a 25% relative increase with the baseline.

## Choose by reader operation

| Reader needs to… | Start with | Keep visible |
|---|---|---|
| Look up exact values | Aligned table, decimal or unit columns | Counts, denominators, comparable precision |
| Compare quantities | Ordered points or bars on a shared scale | A true zero for ordinary length bars, sensible grouping |
| Compare paired changes | Same-row links, slope lines, or a plot of paired differences | Pair identity, reversals, incomplete pairs |
| Compare estimates | Point and interval plot | Meaning and level of bounds, null and meaningful thresholds |
| Inspect spread | Strip, ECDF, histogram, quantiles or raw points with summary | Ties, tails, group sizes, common bins or bandwidth |
| Read time or distance | Line with real spacing, points for sparse samples | Interruptions, irregular gaps, forecast start, time zone |
| Examine a relation | Scatter, density grid for overplotting, facets | Sample size, confounders, range, fitted vs observed |
| See components | Aligned small multiples for close comparison, stacked bars for totals | Common base, category order, remainder and denominator |
| Decide whether a threshold may be crossed | Outcome distribution, calibrated CDF or quantile dots | The decision boundary, tail probability and forecast horizon |
| Locate spatial patterns | Rate map, proportional symbols for counts, paired with a ranked view | Projection, boundaries, exposure, missing regions, small denominators |
| Explore connectivity | Node-link for routes, ordered matrix for dense adjacency | Edge meaning and direction, omitted links, ordering or layout seed |
| Understand a mechanism | Labeled schematic, state diagram or sequence of panels | Direction, boundaries, units, assumptions and hypothetical steps |

A chart may answer one task well and another poorly. Pair complementary views when both tasks matter. Test alternatives before reducing structure to a few bars. A small table or a sentence may suffice.

## Choose the scale deliberately

- For differences, mark 0. For ratios, mark 1. A log ratio axis makes reciprocal changes equidistant when all values are positive. Explicitly label the transform. Distinguish percent change from percent of baseline.
- Keep common domains across panels meant for magnitude comparisons. A zoomed line or dot plot can clarify small changes with legible ticks and context. Avoid broken length bars and unrelated dual axes. If an axis is reversed for a domain convention, make direction explicit.
- Show missingness with a gap, label or separate symbol. Preserve outliers or expose the excluded range. If a bin, smoothing choice, time window or normalization drives the story, check a plausible alternative.
- Preserve area when using proportional circles. Treat a force layout as a layout. Never infer causal direction or cluster significance from spacing alone.

## Explain uncertainty where it changes a decision

Distinguish spread of observations, uncertainty of an estimate, prediction of a new outcome and uncertainty about the model itself. State what varies, what is held fixed and which unit was sampled. Report the interval type, level and method. Use a meaningful effect size in original units where possible.

For paired data, form the intended contrast and preserve the pair in a paired analysis. For cluster sampling, consider the cluster. Respect temporal dependence. Resampling single runs over tasks captures task composition, not rerun variability. If data do not support a meaningful uncertainty model, expose observations and limits. Never manufacture an interval from a point.

Do not interpret overlap of separate intervals as a test of a contrast. A frequentist 95% confidence interval does not assign a 95% probability to a fixed parameter. A posterior interval depends on its model and prior. A fitted trend and uncertainty around its mean differ from a prediction band. For repeated testing, note selection and multiplicity. Keep exploratory statements distinct from preregistered ones.

## Scientific elements

Equations belong in native math, with variables, units, boundary cases and a small dimensional or numerical check. For methods figures, label input, transformation and result. Use arrows consistently for order, transfer or causation. Use a legend if these coexist. Preserve image calibration, orientation, scale bars and raw measurements. Label mosaics, crops, reconstructions and simulated illustrations. A schematic or generated scene must never stand in for observed evidence.
