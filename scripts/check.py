#!/usr/bin/env python3
"""Check the public citation example, optionally with the actual renderer."""

import argparse
import json
import re
import subprocess
import tempfile
import tomllib
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pandoc", help="Pandoc executable; enables a real rendering check")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    manifest = tomllib.loads((root / "flip-plugin.toml").read_text())
    assert manifest["plugin"]["capabilities"] == ["definitions"]
    for paths in manifest["exports"].values():
        for path in paths:
            assert (root / path).exists(), path
    example = root / "examples/editor-handoff"
    refs = json.loads((example / "references.json").read_text())
    ids = [ref["id"] for ref in refs]
    assert len(ids) == len(set(ids)), "duplicate citation identifiers"
    cited = set(re.findall(r"\[@([\w-]+)\]", (example / "draft.md").read_text()))
    assert cited == set(ids), "example bibliography must match its citations"
    if args.pandoc:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "preview.html"
            result = subprocess.run([
                args.pandoc, str(example / "draft.md"),
                "--bibliography=" + str(example / "references.json"),
                "--citeproc", "--standalone", "-o", str(output),
            ], capture_output=True, text=True, check=True)
            assert not result.stderr.strip(), result.stderr
            rendered = output.read_text()
            assert 'id="ref-demo-methods"' in rendered, "missing bibliography entry"
            assert 'class="citation"' in rendered, "citation was not rendered"
            assert "a fictional methods note" in rendered.casefold()
            assert "[@demo-methods]" not in rendered
        print("PASS: Pandoc rendered the synthetic citation and bibliography")
    print("PASS: definition assets and citation example")


if __name__ == "__main__":
    main()
