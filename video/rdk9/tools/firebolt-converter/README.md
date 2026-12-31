# Firebolt PDF converter

This isolated converter creates review candidates without changing the existing
curated JSON, Markdown, HTML, or CSS files.

## Run

From the RDK8 video directory:

```powershell
py tools/extract_firebolt_specs.py all
py tools/firebolt-converter/generate.py all
```

Run one page at a time by using its document key, for example:

```powershell
py tools/firebolt-converter/generate.py app-actions
```

App Actions conversion retains the introductory description before each
`Format of actionData` table and merges headerless table continuations across
PDF pages (including the DAB request fields).

The converter reads:

- `generated/firebolt-pdf/*.json` as the raw PDF extraction
- `generated/all/raw/*.json` as a fallback when a document is missing from `generated/firebolt-pdf`
- `assets/data/firebolt-*.json` as the current schema and manual-content reference

By default, it writes candidates to `generated/firebolt-converted/`:

```text
generated/firebolt-converted/
  assets/data/firebolt-api-spec.json
  assets/data/firebolt-intents.json
  assets/data/firebolt-key-codes.json
  assets/data/firebolt-app-actions.json
  assets/data/firebolt-app-services.json
  assets/data/firebolt-crypto.json
  firebolt-api-spec.md
  firebolt-intents.md
  firebolt-key-codes.md
  firebolt-app-actions.md
  firebolt-app-services.md
  firebolt-crypto.md
```

The candidate JSON preserves the current schema and manual content, while adding
PDF hash/page metadata under `generator`. The candidate Markdown contains the
PDF-extracted pages for review. No existing file is overwritten.

Page-specific conversion functions live in `converters.py`. A new page only
needs a new converter when its PDF layout or site schema differs from an
existing page. Add the document to `generate.py` and the extractor mapping,
then register its converter in `converters.py`.

After review, approved changes can be copied manually into the canonical
`assets/data` files and then validated with:

```powershell
py build.py --check
```
