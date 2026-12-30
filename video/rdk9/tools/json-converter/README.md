# Firebolt JSON to page-data converter

The two scripts perform separate steps:

```text
PDF -> firebolt-extracted.json -> firebolt-api-spec.json -> HTML
       PDF extractor            Page-data converter       Site builder
```

## Which JSON file is which?

| File | Purpose | Created or used by |
| --- | --- | --- |
| [generated/firebolt-converted/firebolt-extracted.json](../../generated/firebolt-converted/firebolt-extracted.json) | Source JSON extracted from the PDF. Contains `metadata`, `apis`, Types, Errors, and explicit paragraph/list `content`. Keep this as the page converter's input. It is **not** site page data. | Created by `firebolt-api-spec.py`; read by `firebolt-json-to-page.py`. |
| [generated/firebolt-converted/firebolt-api-spec.json](../../generated/firebolt-converted/firebolt-api-spec.json) | Converted page-format JSON. Contains `schemaVersion`, `hero`, `blocks`, and `definitions` for API tables and detail dialogs. Review this before publishing. | Created by `firebolt-json-to-page.py`. |
| [assets/data/firebolt-api-spec.json](../../assets/data/firebolt-api-spec.json) | Canonical page-format JSON that the actual site reads. Copy the approved converted page data here when ready. | Read by `tools\build_site.py` through `firebolt-api-spec.md`. |

The generated and canonical `firebolt-api-spec.json` files are **not automatically
the same**. Neither converter replaces the canonical file. Do not copy
`firebolt-extracted.json` into `assets\data`: the site expects the page format.

The commands below explicitly select `generated\firebolt-converted` using `-o`;
the scripts create that directory if needed. It is not a hard-coded output
location. Without `-o`, the PDF extractor writes `<pdf-name>.json` beside the PDF,
and the page converter writes `<input-name>-page.json` beside its input.

## Page formatting

Parameters, return properties, enum choices, and errors use the page renderer's
nested list format. API description detail lines are rendered as separate paragraphs
rather than flattened into one paragraph.

Unnamed object wrappers are omitted so return fields appear directly. Arrays
read as `list of string` (or their actual element type), with descriptions
underneath rather than separate `description`, `ordered`, or `items` labels.
Semicolon-separated parameter and return descriptions become sibling sub-bullets.

## Preserve the PDF bullet structure in source JSON

Run these commands from `video\rdk9`. Re-extract the PDF to get explicit `content`
blocks, then convert that source JSON to page data:

```powershell
py .\tools\json-converter\firebolt-api-spec.py `
  ".\assets\pdf\Firebolt 9 API Specifications.pdf" `
  -o .\generated\firebolt-converted\firebolt-extracted.json
py .\tools\json-converter\firebolt-json-to-page.py `
  .\generated\firebolt-converted\firebolt-extracted.json `
  -o .\generated\firebolt-converted\firebolt-api-spec.json
```

Descriptions and parameter/return notes can contain `content` like this:

```json
{
  "content": [
    {"type": "paragraph", "text": "Typical values"},
    {
      "type": "list",
      "items": [
        {"text": "43\" - 97, 56"},
        {"text": "55\" - 123, 71"},
        {"text": "65\" - 145, 83"}
      ]
    }
  ]
}
```

An item may have an `items` array for nested bullets. The extractor identifies
paragraphs and bullets using the PDF geometry, including wrapped field names.
Numbered lists use `"ordered": true` and render as separate numbered items.
The [source JSON schema](../../spec-json/schemas/firebolt-9-api-spec-schema.json)
accepts these optional content fields and error classes while remaining
compatible with older extracted JSON.
The converter prefers `content` when present; older JSON still uses the legacy
description mapping. The old `output.json` is not needed for this workflow.

Enum representation metadata stays in the extracted JSON, but inferred
`JSON-RPC: string` and `C++17: integer` lines are not displayed in parameter or
return details. The separate C++/JS support indicators are unchanged.

The extractor follows the Types table when its header and rows span pages.
Errors are read using their column headers (six or seven columns), preserving
the merged Generic/Specific class, value, name, description, and examples.
The reference page includes Open issues only when that information is present.

## Publish the reviewed page data

Only after reviewing the generated page data, run:

```powershell
Copy-Item .\generated\firebolt-converted\firebolt-api-spec.json `
  .\assets\data\firebolt-api-spec.json
py .\tools\build_site.py
```

These commands replace the canonical page JSON and rebuild the site's HTML,
including `firebolt-api-spec.html`. The converters themselves only produce JSON;
they do not generate HTML.
