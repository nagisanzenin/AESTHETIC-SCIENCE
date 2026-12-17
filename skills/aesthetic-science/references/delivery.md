# Reports and UX

## Report and figure

Start with a question or result the reader can verify. Place the key comparison near the claim. Put limitations where they modify interpretation. Make an illustrative case concrete, identify its selection and show the wider distribution. A brief can lead with the finding. A paper follows the venue's required structure. For a benchmark, explain why the metric matters and show per-item failures near the aggregate.

A useful standalone caption answers what was measured, who or what was sampled, how to read the marks, which comparison matters and what the uncertainty means. Credit sources, dates, versions and transformations. Avoid embedding interpretation in a label that will later be reused for other data.

**Example from synthetic measurements.** “Three rooms were measured before and after treatment. Lines join measurements from the same room. Reverberation time fell in two rooms and rose by 0.2 s in the third. One observation per condition leaves repeatability unknown.” This is descriptive. A paired design alone does not establish a causal effect.

## Page, dashboard and interaction

- Place controls close to what they change. Distinguish filters, grouping and view settings. Show units, population, time zone, freshness and active filters, along with a clear reset. Keep meaningful states when switching appearance.
- Keep essential charts in the main flow when readers need the full comparison. Use disclosure for optional details. In a tight layout, reorder, stack, annotate directly or provide a focused view plus a complete table. Recheck the headline after filtering and resizing.
- Test default, long labels, empty selection, partial data, loading and failure states as relevant. Differentiate zero, unavailable and suppressed values. Show an honest message instead of a stale chart.
- Prefer native controls with visible focus. Verify keyboard operation, logical reading order, stable focus after updates and an alternative to hover, drag and color. Expose updated results through accessible names or status when useful. Respect reduced motion.
- Use concise alt text with the purpose and defensible takeaway. Offer a longer description or labeled table with values, units and context for complex figures. Make a standalone SVG accessible with a title and description, and include alt text on an embedding image. Verify actual behavior in the host.
- For web output, aim for WCAG AA minimum text contrast of 4.5:1 for normal text and 3:1 for qualifying large text. Required graphical parts generally need 3:1 against adjacent colors. Consider exceptions and the final rendered composition. A palette check alone never certifies accessibility.

## Delivery

| Destination | Inspect in the delivered format |
|---|---|
| README | Light and dark render, repository-relative paths, tables or links for precise values, actual column width, fallback when scripts are stripped |
| Paper or print | Final column dimensions, embedded fonts, math, panel identifiers, grayscale, image resolution at placed size, scale bars and publisher rules |
| Slides and posters | Back-row readability, projection contrast and the claim remaining clear without speech. Keep charts editable in the native tool when possible |
| Scientific web app | Narrow and wide layouts, 200% zoom, keyboard and touch behavior, screen-reader order, visible text equivalent and export containing the current filters |
| SVG or diagram | View box and label extents, clipping, arrowheads, units, selectable labels, glyph fallbacks, semantic groups and a source file |
| Reproducible analysis | Data snapshot or retrieval instructions, release ID, code, environment, units, random seed if used, provenance, run command and expected outputs |

Call a print PDF a proof unless the printer’s requirements for dimensions, bleed, color and fonts were supplied and checked.

Respect the actual venue, privacy and redistribution constraints. Keep data local unless sharing is authorized. Where original sources are restricted, provide transformation logic plus a conspicuously synthetic example. Mark unverified claims and steps clearly.
