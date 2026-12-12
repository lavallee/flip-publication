# flip-publication

Hand a researched draft to an editor with its evidence, limitations, and actual
review state. This [Flip](https://lavallee.github.io/flip/) ([`lavallee/flip`](https://github.com/lavallee/flip))
plugin contains a workflow, an agent skill, templates,
and a synthetic citation example. It has no runtime dependencies or hooks.

## Use

Requires [Flip](https://lavallee.github.io/flip/) 0.22 or newer (`uv tool install flip-notebook`). Clone and link the plugin:

```sh
git clone https://github.com/lavallee/flip-publication
flip plugin doctor ./flip-publication
flip plugin link ./flip-publication
flip workflow show lavallee/publication-evidence/publication-handoff
```

Inside the notebook, pin the workflow if it is the sequence you want to use:

```sh
flip workflow use lavallee/publication-evidence/publication-handoff
flip workflow next --explain
```

Record each working phase so the workflow can resume from the last closed
session. For the first phase:

```sh
export FLIP_ACTOR="agent:editor"
flip session start publication-01-select \
  --workflow lavallee/publication-evidence/publication-handoff --phase select
# Select the draft and recipient; record them in the notebook.
flip session end publication-01-select \
  --summary "Selected the draft and recipient; next audit its evidence." \
  --output notebook.md
flip workflow next --explain
```

Use the suggested phase id and increasing numbered session slugs for the next
episodes: `publication-02-audit`, `publication-03-prepare`,
`publication-04-inspect`, and `publication-05-close`. Flip 0.22 uses filename
order for sessions opened in the same minute; these slugs preserve phase order.

Follow `skills/publication-evidence/SKILL.md`. Copy `templates/HANDOFF.md` and
`templates/EVIDENCE.md` into author-owned notebook files, fill the parts that
matter, and keep the notebook's private evidence separate from reader copy.
Linking installs no renderer and executes no code.

## Work with an existing renderer

Pandoc and Quarto already handle bibliographies and document conversion.
For a deliberately selected public CSL bibliography:

```sh
pandoc draft.md --bibliography=references.json --citeproc --standalone -o preview.html
```

`flip export csl --output references.json` can supply an **internal intermediate**.
Review and select its entries before sharing: that export is not a privacy
filter, and citation metadata can include private titles and paths.

Rendering proves neither factual support nor publication. The handoff records
which draft was reviewed, what the evidence supports, what remains, and the
actual receiving-surface review. See [tool choices](docs/tool-decisions.md).

## Check the package

```sh
python3 scripts/check.py
python3 scripts/check.py --pandoc pandoc
flip plugin doctor .
```

The first check validates the example citation contract and required assets.
The second renders it and checks that the citation resolves. The synthetic
fixture is not a human editorial evaluation or a real published article.

MIT licensed.
