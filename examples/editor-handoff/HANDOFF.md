# Editorial handoff

Draft: `draft.md` in this directory, at the checkout revision being tested.
Reader and recipient: a plugin evaluator.
State: synthetic demonstration, not a publishable research candidate.

## What the editor needs

The example exercises one CSL citation and its bibliography. The methods note
and author are fictional. There are no factual research claims to verify.

## Evidence

`references.json` contains the deliberately public synthetic bibliography.
It is not an unreviewed export from a private notebook.

## Remaining work

For an actual story, use the evidence template and audit its real claims.
Inspect the receiving site's actual output before reporting that it is ready.

## Render and publication record

`scripts/check.py --pandoc /path/to/pandoc` renders this exact example into a
temporary directory and checks that the citation resolves. It never publishes.
