# Tool choices

Assessed 2026-09-04 against the upstream documents linked below.

- **Use Pandoc or Quarto for rendering.** Pandoc already supports CSL JSON and
  built-in `--citeproc`; Quarto accepts bibliographies and CSL styles. This
  plugin supplies the editorial handoff between a Flip notebook and either
  renderer. It does not introduce another document renderer.
- **Reuse Flip's export and audit commands.** A bibliography export supplies
  citation metadata. Claim support, private/public selection, editorial
  judgment, and actual publication state remain distinct work.
- **Do not adopt the old pandoc-citeproc executable.** Current Pandoc provides
  citation processing itself. No separate filter or copied renderer code is
  needed.
- **Keep this release definition-only.** A generic file-exists check cannot
  establish editorial readiness. Add an executable check only for a concrete,
  repeatable requirement of the receiving publication.

Primary references:

- [Pandoc citation processing](https://pandoc.org/MANUAL.html#citation-rendering)
- [Quarto citations](https://quarto.org/docs/authoring/citations.html)

These are interoperability decisions, not claims that a rendering tool audits
the truth of a story. No upstream implementation code is included.
