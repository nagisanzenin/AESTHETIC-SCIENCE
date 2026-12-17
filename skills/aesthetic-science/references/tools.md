# Optional SVG renderer

Use for a short list of paired measurements or point estimates with supplied bounds on a **linear** scale. For other encodings, use the user's preferred tools and transfer the design decisions. No packages or network access are needed for this renderer. Run with Python 3.9+ from the skill directory.

```bash
python3 scripts/figure.py --check-themes
python3 scripts/figure.py input.json --theme folio -o figure.svg
python3 scripts/figure.py input.json --theme carbon --compact -o phone.svg
```

Choose unused output names. A successful render replaces an existing output. The script reads [themes.json](../assets/themes.json). To create a custom palette, edit a copy and pass `--themes path.json --theme key`. Use opaque six-digit hex values. The example palettes express project directions rather than validated universal preferences.

## Input

This example is synthetic. Use real data and source descriptions for real claims.

```json
{
  "kind": "paired",
  "context": "SYNTHETIC PILOT   /   TWO ROOMS",
  "title": "The rooms changed in opposite directions",
  "unit": "Reverberation time (s)",
  "first": "before",
  "second": "after",
  "digits": 1,
  "ticks": [0, 0.5, 1, 1.5, 2],
  "rows": [["Gallery", 1.5, 1.0], ["Foyer", 0.6, 0.8]],
  "note": "One reading per room and condition. Repeatability is unknown.",
  "source": "Synthetic demonstration"
}
```

- Paired rows are `[label, first, second]`. Open and filled marks separate conditions. Near ties get a small vertical offset while retaining exact horizontal positions.
- For `"kind": "interval"`, replace first and second with an `interval` label such as `"95% bootstrap CI"`. Supply `[label, estimate, lower, upper]`. State the method, population, sample unit and size in context, note or caption. A valid interval need not contain every type of point estimate.
- A dashed reference needs both `reference` (a tick value) and `reference_label`. Use 1 for a ratio or 0 for a difference. Keep the scale fixed when comparing designs.
- Use two to seven ascending ticks. Supply numeric values in the displayed unit. The renderer does no percent conversion. `digits` controls decimal places. It rejects nonfinite values, reversed bounds, duplicate row names, cropped ranges and precision that collapses distinct entries within a row.
- Missing values need explicit design. The renderer rejects incomplete rows. For incomplete samples, use a custom plot that shows the unpaired record and states exclusions, or report it in an adjacent table.

The check measures ink and muted text on paper at 4.5:1, and primary and secondary marks on paper at 3:1. Guides are redundant. It does not test mark-to-mark contrast, perception, statistical validity, shaping or actual font metrics. Inspect the final render and add an accessible description or table at its destination.
