---
name: publication-evidence
description: Prepare a Flip draft for an editor with an evidence map, explicit unresolved reporting, and a review of the receiving renderer.
---

# Publication evidence

Use when a researched draft is being handed to an editor or publication.
Read the notebook's instructions and Flip's notebook-audit skill first.

1. Orient with `flip show` and the existing handoff. Name the intended reader,
   recipient, draft path, and current state. Set FLIP_ACTOR before writes. Use
   `flip workflow next --explain`, then start a session with
   `--workflow lavallee/publication-evidence/publication-handoff --phase <phase>`.
   Close each completed phase with output pointers before moving to the next;
   this is how Flip can resume the sequence. On Flip 0.22, use increasing
   numbered slugs (`publication-01-select`, `publication-02-audit`, and so on)
   so sessions in the same minute sort in phase order.
2. Inspect the draft and relevant claims. Map material factual passages to
   claim ids, source ids, and exact excerpts or calculation outputs. Use
   `flip open` to inspect those entities. Keep source citations and documents
   the claim is about in their actual roles. A formatted citation is not
   evidence that a claim passed its verification bar.
3. Run `flip doctor` and apply the claim-audit procedure. Fix structural errors;
   record unsupported assertions for reporting, qualification, or removal.
4. Copy the templates supplied by this plugin to author-owned files in the
   notebook. Fill only what matters to this draft. Link existing artifacts;
   do not duplicate private raw files into a publication directory. Preserve
   the distinction between internal evidence and public source links.
5. If the renderer needs CSL JSON, `flip export csl --output references.json`
   creates an intermediate bibliography. **Review every entry before sharing:**
   the CSL export is not a publication-policy filter and may contain private
   titles or local paths. Retain only entries deliberately selected for the
   public draft. Use Pandoc's built-in `--citeproc` or Quarto's bibliography
   support for formatting; do not install the retired pandoc-citeproc filter.
6. Inspect the exact draft revision in its receiving renderer. Check citations,
   outbound links, figures/tables, and phone layout. A local Pandoc example
   verifies only that example's rendering, not the receiving site's behavior.
7. Record the actual editorial state and remaining work. A passing doctor,
   completed evidence map, rendered preview, or human edit does not establish
   publication. Record a public URL and deployed revision only after they exist.
8. Close the session with output pointers and a cold-pickup summary. Publish
   only within the authority already supplied by the user and receiving project.

The workflow is `lavallee/publication-evidence/publication-handoff`.
The plugin is definition-only: linking it does not execute code or enable hooks.
