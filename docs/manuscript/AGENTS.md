# Working on the Blakean Entomology manuscript

- Edit the [authored article](blakean-entomology.md) and use the
  [manuscript source map](../README.md#manuscript-sources-and-retained-fragments)
  to locate the configuration, bibliography, preamble, stylesheet, and
  retained fragments.
- Follow the [native syntax](README.md#native-syntax) for stable section,
  figure, table, and equation references. Match citation keys to the
  [bibliography](references.bib), use edition-specific work, copy, object,
  and line locators, and keep image attribution with the captions.
  [Style guide](../style-guide.md#reading-and-interpretation)
- For the published 1.0.0 edition, use `tools/stage_published_reader.py` with
  the pinned deposit and follow the
  [reader recipe](README.md#reader-build-from-the-deposited-rendering-inputs).
  Cite the released pagination and producer from the
  [publication record](../../publication.json).
- For edited manuscript inputs, use a new output directory and the
  [current native recipe](README.md#prepare-and-admit-the-current-native-profile).
  Check links and claims about commands in the
  [maintenance checks](../maintenance.md#checks-and-remaining-gates). For a
  new render, inspect the PDF and HTML, including citations, figure targets,
  and physical page order. [Qualification](README.md#qualification-and-closure)
