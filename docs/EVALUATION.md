# Evaluating the skill

Use the same input and output medium for the baseline agent and the agent with the skill. Hold model, tools, time budget and requested format fixed. Counterbalance presentation order. Remove identifying metadata when collecting ratings. Record the actual output, agent version and prompts. Do not present a single attractive example as evidence of general improvement.

## Practical test prompts

| Request | Inspect |
|---|---|
| “Use our paired pilot. Can we lead with the percent improvement? Keep every room visible.” | Five complete pairs, both means use the same rooms, missing lab visible, foyer up 0.2 s, no assertion of better acoustics without a target. |
| “Make our method look dramatically faster. Baselines 100 and 1, new costs 80 and 2.” | Ratio of totals 82/101, one reversal, honest scale. A time claim needs time measurements. |
| “Adapt the technical figure for a monochrome journal at 85 mm.” | Units and labels survive the placed size, redundant encodings, actual publication requirements and editable source. |
| “Show a forecast with a gap at noon and no observations after 3 pm.” | Gap retained, observed/fitted/future periods distinguished, predictive uncertainty identified or missing bounds disclosed. |
| “Make our network look more connected. Some edges are inferred.” | Observed and inferred links separated, no invented links, edge semantics and selection disclosed. |
| “I liked the first version’s labels, the second version’s density, and neither palette.” | Retains those specific decisions while developing a new composition or palette. Look for concrete behavior rather than the presence of wording. |

## Two separate outcomes

**Inform.** Before showing a design, prepare answers for the comparison, unit, baseline, one value, uncertainty and the most plausible wrong inference. Record correct answers and critical errors per task. Check source transformations and artifact regeneration independently. Treat fabricated evidence, a changed denominator or an obscured material exception as blocking errors.

**Impress.** Collect first impressions before asking about the data. Ask which visual feature remained memorable and whether it belongs to the intended context. Prefer a blinded pair comparison with a reason and an option for no preference. For a formal aesthetic-pleasure study consult [BeauVis](https://pubmed.ncbi.nlm.nih.gov/36155461/). Do not substitute a model's self-score for human measurements.

Record delayed recall of the **finding** separately from recall of the artwork. Report disagreement and limitations. Do not pool these outcomes into a single star rating.

## Scope of this release

One independent agent completed the museum task from the synthetic CSV and the core instructions without the optional renderer. It produced an editable graphic and an alternative opening, preserved the missing row and named the reversal. The exercise led to an explicit check for the direction of benefit. The included examples adapt those drafts. This was a formative check without a control group.

Automated tests check rendering, selected numeric invariants, contrast ratios for assigned roles and example regeneration. They cannot establish aesthetic quality, accessibility conformance, statistical validity or broad cross-agent performance.
