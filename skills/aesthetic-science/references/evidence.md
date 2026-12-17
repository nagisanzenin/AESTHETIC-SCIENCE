# Research behind the decisions

A curated synthesis for practice, December 2026. This is a selective review of primary studies, published abstracts, standards and design guidance. Evidence about websites, industrial products or art supplies hypotheses for scientific communication. Do not present those transfers as verified effects on chart readers. None of the sources validates this skill as a whole.

## Taste, identity and judgment

1. [Reinecke & Gajos, Quantifying Visual Preferences Around the World](https://eecs.harvard.edu/~kgajos/papers/2014/reinecke14visual.shtml). Around 40,000 participants supplied 2.4 million website ratings. Preferences for complexity and colorfulness varied. Treat a reference the user selected as stronger evidence of individual taste than a population average.
2. [Vessel et al., Stronger shared taste for natural aesthetic domains than for artifacts of human culture](https://pubmed.ncbi.nlm.nih.gov/29936343/). Agreement differed by image domain. Carry an approved mood into another context cautiously. Test the new medium.
3. [Hekkert et al., Typicality and novelty](https://pubmed.ncbi.nlm.nih.gov/12648393/). In industrial designs, familiarity with the category and novelty contributed jointly to preference. Try familiar decoding with an unexpected composition. No fixed proportion follows from the study.
4. [Graf & Landwehr, Aesthetic pleasure versus aesthetic interest](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00015/full). Their work on art distinguishes the pleasure of easy processing from interest that can emerge through exploration. Let the reader discover a second pattern without making basic decoding difficult.
5. [Tuch et al., Visual complexity and prototypicality](https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/). Early website judgments were sensitive to complexity and familiarity. Check the thumbnail, then evaluate understanding separately.
6. [He et al., BeauVis](https://pubmed.ncbi.nlm.nih.gov/36155461/). A validated five-item scale measures perceived aesthetic pleasure for visual representations. Use the original instrument for formal appeal studies. It does not measure comprehension, rigor or cultural fit.
7. [Zhu et al., TASTE](https://arxiv.org/abs/2605.20731), 2026 preprint. Two small panels of professional designers assessed AI-generated graphics on nine criteria. Agreement was imperfect and automated judges had limitations. Critique typography, spatial relationships and tone separately. Avoid declaring a universal taste score.
8. [Quantifying Emotional Responses to Immutable Data Characteristics and Designer Choices](https://pubmed.ncbi.nlm.nih.gov/39255151/). Five crowdsourced studies relate affect to both data properties and design decisions. Check whether a visually dramatic change exaggerates the emotional stakes.

## Attraction, memory and comprehension

9. [Bateman et al., Useful Junk?](https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf). The particular embellished charts studied could aid delayed recall without a detected immediate description penalty. Do not generalize the result to every decoration.
10. [Borkin et al., Beyond Memorability](https://pubmed.ncbi.nlm.nih.gov/26390488/). Recognition and recall depend on several parts of a visualization, including title and supporting text. Test whether people remember the finding or just the subject.
11. [Image or Information?](https://pubmed.ncbi.nlm.nih.gov/37874713/). Image-like views elicited positive affect but could communicate trends less effectively. Preserve axes and diagnostic annotations where they matter. Compare this result with 9 and 10. Recall of an illustration, liking and accurate trend recovery are different endpoints.
12. [Striking a Balance](https://vis.mit.edu/pubs/vis-text-balance/). In the tested line charts, readers often liked substantial annotation. Text content and placement affected takeaways. Remove repetition before removing explanations.
13. [What Makes a Visualization Visually Complex?](https://hcirxiv.org/2025.chi-ea.493/), CHI extended abstract. In a large static visualization corpus, panel count helped predict perceived complexity. This is observational. Group panels around a coherent question before hiding detail.
14. [Design Patterns and Trade-Offs in Responsive Visualization](https://mucollective.northwestern.edu/files/2021-responsive-vis.pdf). An analysis of 378 large/small pairs catalogued design transformations. Keep the important comparison when changing size, even if the arrangement must change.

## Graphical inference

15. [Heer & Bostock, Crowdsourcing Graphical Perception](https://idl.uw.edu/papers/crowdsourcing-graphical-perception). Spatial encoding, rectangular area, size and grid spacing can be tested empirically. Use position on a common axis for close comparisons and inspect actual chart size.
16. [Saket et al., Task-Based Effectiveness of Basic Visualizations](https://pubmed.ncbi.nlm.nih.gov/29994001/). Results varied across ten tasks on small datasets. Choose a form for the operation. Larger datasets can require different solutions.
17. [Weissgerber et al., Beyond Bar and Line Graphs](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128). Summaries can hide different underlying samples and pairing. Expose observations where they change interpretation.
18. [Ho et al., Estimation graphics](https://www.nature.com/articles/s41592-019-0470-3). Communicate the magnitude and uncertainty of a comparison. State the contrast and its units.
19. [Correll & Gleicher, Error Bars Considered Harmful](https://graphics.cs.wisc.edu/Vis/ErrorBars/). Mean and error encodings invite different judgments. Label what an interval represents and test the inference that matters.
20. [Fernandes et al., Quantile dotplots or CDFs](https://users.eecs.northwestern.edu/~jhullman/pn1957-fernandes.pdf). In a transit decision experiment, distributional representations helped participants choose under uncertainty. A dot representing probability mass needs a different legend from one denoting an observed task.
21. [Guardrail Selection in Line Charts](https://onlinelibrary.wiley.com/doi/10.1111/cgf.70460). Extra exemplars could make a comparison feel credible even when selected randomly. Explain why a reference group is relevant.
22. [Szafir, Modeling Color Difference for Visualization Design](https://pubmed.ncbi.nlm.nih.gov/28866544/). Color judgments depend on the marks used. Inspect small points and thin lines in context.
23. [Crameri, Shephard & Heron, The misuse of colour in science communication](https://www.nature.com/articles/s41467-020-19160-7). Uneven gradients can invent boundaries or hide real changes. Match ordered data to a suitable perceptual scale.

## Access, agency and reproducibility

24. [Lundgard & Satyanarayan, Accessible Visualization via Natural Language Descriptions](https://arxiv.org/abs/2110.04406). The description readers need can include encoding, statistics, patterns and context. Connect contextual explanations to evidence.
25. [Rich Screen Reader Experiences](https://vis.mit.edu/pubs/rich-screen-reader-vis-experiences/). Structure, navigation and description work together. Provide a useful reading path through a complex chart.
26. [W3C complex images](https://www.w3.org/WAI/tutorials/images/complex/), [use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Use the criteria and applicable exceptions for the actual medium.
27. [Nature figure specifications](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/). Keep text editable and inspect the final placed size. Venue specifications vary.
28. [Center for Open Science, TOP Guidelines](https://www.cos.io/initiatives/top-guidelines). Data availability, analysis code, transparency and independent verification are distinct commitments. State which apply.
29. [Chinnaiyan et al., Defaulting to Bar Charts](https://nd.ieeevis.org/year/2026/program/content/d82062ab-8849-4f51-926d-e69a549a4939/), IEEE VIS 2026 program abstract. In an audit of four systems, summaries could erase structure even when calculations worked. Make the choice of chart explicit. The measured bias belongs to the tested configurations.
30. [Is this chart lying to me?](https://aclanthology.org/2026.acl-long.398/), ACL 2026. Detecting misleading designs remains challenging, even with large annotated datasets. Pair automated checks with a deliberate attempt to misread the finished work.
