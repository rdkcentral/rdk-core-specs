#!/usr/bin/env python3
"""Convert extracted Firebolt API JSON into the RDK9 spec page data format."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def display_value(value: Any) -> str:
    if value is None:
        return "None"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, dict):
        return "; ".join(
            f"{key}: {display_value(item)}" for key, item in value.items()
        )
    if isinstance(value, list):
        return ", ".join(display_value(item) for item in value)
    return str(value)


def text_item(text: str) -> str | dict[str, Any]:
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) <= 1:
        return text
    return {"text": lines[0], "items": lines[1:]}


def page_content_item(item: dict[str, Any]) -> str | dict[str, Any]:
    children = item.get("items") or []
    if not children:
        return item["text"]
    return {"text": item["text"], "items": [page_content_item(child) for child in children]}


def content_items(blocks: list[dict[str, Any]]) -> list[Any]:
    items: list[Any] = []
    for block in blocks:
        if block["type"] == "paragraph":
            items.append(text_item(block["text"]))
        elif block["type"] == "list":
            items.extend(page_content_item(item) for item in block["items"])
        else:
            raise ValueError(f"Unknown source content type: {block['type']!r}")
    return items


def description_blocks(blocks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result = []
    for block in blocks:
        if block["type"] == "paragraph":
            result.append({
                "type": "prose", "variant": "spec-entry-overview", "body": block["text"],
            })
        elif block["type"] == "list":
            result.append({
                "type": "list", "variant": "api-detail-list",
                "items": [page_content_item(item) for item in block["items"]],
                **({"ordered": True} if block.get("ordered") else {}),
            })
        else:
            raise ValueError(f"Unknown source content type: {block['type']!r}")
    return result


def data_type_label(value: dict[str, Any]) -> str:
    type_name = str(value.get("type", ""))
    if type_name == "null":
        return "None"
    if type_name == "array":
        item = value.get("items")
        type_name = f"list of {data_type_label(item)}" if isinstance(item, dict) else "list"
        if value.get("ordered") is False:
            type_name += " (unordered)"
    if value.get("oneOf"):
        type_name += ", one of"
    return type_name


def data_type_item(value: Any) -> str | dict[str, Any]:
    if not isinstance(value, dict):
        return text_item(display_value(value))

    name = value.get("name")
    type_name = data_type_label(value)
    text = f"{name}: {type_name}" if name else str(type_name)
    if value.get("required"):
        text += " (required)"
    if value.get("nullable"):
        text += " (nullable)"
    if value.get("monotonic"):
        text += " (monotonic)"

    children: list[Any] = []
    if value.get("format"):
        children.append(text_item(str(value["format"])))
    if "content" in value:
        children.extend(content_items(value["content"]))
    elif value.get("description"):
        children.extend(
            text_item(part.strip())
            for part in str(value["description"]).split(";")
            if part.strip()
        )
    for key in ("enum", "oneOf"):
        if value.get(key):
            descriptions = value.get("enumDescriptions") or {}
            children.extend(
                text_item(f"{item} - {descriptions[item]}" if item in descriptions else str(item))
                for item in value[key]
            )
    children.extend(data_type_item(item) for item in value.get("properties") or [])
    if value.get("items"):
        item = data_type_item(value["items"])
        if isinstance(item, dict):
            children.extend(item["items"])
    return {"text": text, "items": children} if children else text


def data_type_value(values: list[Any]) -> str | dict[str, Any]:
    if not values:
        return "None"
    items = []
    for value in values:
        item = data_type_item(value)
        if (
            isinstance(value, dict)
            and value.get("type") == "object"
            and not value.get("name")
            and isinstance(item, dict)
        ):
            items.extend(item["items"])
        else:
            items.append(item)
    if len(items) == 1 and isinstance(items[0], str):
        return items[0]
    return {"type": "list", "items": items}


def error_value(errors: Any) -> str | dict[str, Any]:
    if not errors:
        return "None"
    items = []
    for error in errors:
        if not isinstance(error, dict):
            items.append(text_item(display_value(error)))
            continue
        items.append({
            "text": str(error.get("name", "Error")),
            "items": [
                text_item(
                    display_value(error[key]) if key == "description"
                    else f"{key}: {display_value(error[key])}"
                )
                for key in ("code", "description", "examples", "openIssues")
                if error.get(key)
            ],
        })
    return {"type": "list", "items": items}


def api_definition(api: dict[str, Any]) -> dict[str, Any]:
    parameters = api.get("parameters") or []
    returns = api.get("returns")
    return_value = "N/A" if returns is None else data_type_value([returns])
    support = api.get("support") or {}
    description = api.get("description") or {}
    summary = description.get("summary") or ""
    summary_lines = [line for line in summary.splitlines() if line.strip()]
    details = description.get("details") or []
    overview = summary_lines[0] if summary_lines else ""
    trailing = [
        {"type": "prose", "variant": "spec-entry-overview", "body": line}
        for line in summary_lines[1:]
    ] + [
        {"type": "prose", "variant": "spec-entry-overview", "body": line}
        for item in details if item
        for line in str(item).splitlines() if line.strip()
    ]
    if "content" in description:
        blocks = list(description["content"])
        overview = ""
        if blocks and blocks[0]["type"] == "paragraph":
            overview = blocks.pop(0)["text"]
        trailing = description_blocks(blocks)

    method_names = [str(api.get("method", ""))]
    method_names.extend(
        str(event["name"])
        for event in api.get("events", [])
        if isinstance(event, dict) and event.get("name")
    )
    return {
        "type": "apiMethod",
        "eyebrow": "Module",
        "module": str(api.get("module", "")),
        "method": "\n".join(name for name in method_names if name),
        "version": str(api.get("apiVersion", "")),
        "deprecated": str(api.get("deprecatedVersion") or ""),
        "support": [
            {
                "label": "C++17",
                "state": "supported" if support.get("cpp17") is True
                else "unsupported" if support.get("cpp17") is False else "unknown",
            },
            {
                "label": "JS",
                "state": "supported" if support.get("javascript") is True
                else "unsupported" if support.get("javascript") is False else "unknown",
            },
        ],
        "fields": [
            {"label": "Parameters", "value": data_type_value(parameters)},
            {"label": "Returns", "value": return_value},
            {"label": "Specific errors", "value": error_value(api.get("specificErrors"))},
        ],
        "overview": overview,
        "trailing": trailing,
    }


def reference_definition(
    title: str, rows: list[Any], column_keys: list[str], column_labels: list[str]
) -> dict[str, Any]:
    table_rows = []
    for row in rows:
        if isinstance(row, dict):
            table_rows.append({key: display_value(row.get(key, "")) for key in column_keys})
        else:
            table_rows.append({
                column_keys[0]: display_value(row),
                **{key: "" for key in column_keys[1:]},
            })
    return {
        "type": "entry",
        "heading": title,
        "blocks": [{
            "type": "table",
            "columns": [
                {"key": key, "label": label}
                for key, label in zip(column_keys, column_labels)
            ],
            "rows": table_rows,
        }],
    }


def convert_document(source: dict[str, Any]) -> dict[str, Any]:
    apis = source.get("apis")
    if not isinstance(apis, list):
        raise ValueError("input JSON must contain an 'apis' array")
    if not all(isinstance(api, dict) for api in apis):
        raise ValueError("every entry in 'apis' must be an object")

    metadata = source.get("metadata") or {}
    document = metadata.get("document") or {}
    title = document.get("title") or "Firebolt API Specification"
    status = str(document.get("status") or "Draft")
    if status.casefold() in {"approved", "published", "draft"}:
        status = status.title()

    modules = sorted({str(api.get("module", "")) for api in apis if api.get("module")})
    error_rows = [
        {**error, "class": error.get("class") or error_class}
        for key, error_class in (("genericErrors", "Generic"), ("specificErrors", "Specific"))
        for error in source.get(key) or []
    ]
    error_keys = ["class", "code", "name", "description", "examples"]
    error_labels = ["Class", "Value", "Name", "Description", "Examples"]
    if any(error.get("openIssues") for error in error_rows):
        error_keys.append("openIssues")
        error_labels.append("Open issues")
    definitions: dict[str, Any] = {
        "reference-interpretation": reference_definition(
            "Interpretation",
            source.get("interpretation") or [],
            ["term", "meaning"],
            ["Term", "Meaning"],
        ),
        "reference-types": reference_definition(
            "Types",
            source.get("types") or [],
            ["name", "definition"],
            ["Type", "Definition"],
        ),
        "reference-error-values": reference_definition(
            "Error values",
            error_rows,
            error_keys,
            error_labels,
        ),
    }

    rows = []
    for index, api in enumerate(apis):
        reference = f"api-{index}"
        definitions[reference] = api_definition(api)
        method_names = [str(api.get("method", ""))]
        method_names.extend(
            str(event["name"])
            for event in api.get("events", [])
            if isinstance(event, dict) and event.get("name")
        )
        rows.append({
            "module": str(api.get("module", "")),
            "methods": "\n".join(name for name in method_names if name),
            "version": str(api.get("apiVersion", "")),
            "deprecated": str(api.get("deprecatedVersion") or "-"),
            "details": {
                "type": "actions",
                "plain": True,
                "items": [{"label": "View Details", "ref": reference}],
            },
        })

    source_label = metadata.get("sourceFile")
    return {
        "schemaVersion": "1.0",
        "hero": {
            "eyebrow": "Firebolt 9",
            "title": title,
            "description": "API reference converted from extracted Firebolt API data.",
            "status": status,
        },
        **({"source": {"label": source_label}} if source_label else {}),
        "blocks": [{
            "type": "section",
            "classes": "api-spec-content",
            "blocks": [
                {
                    "type": "toolbar",
                    "target": "api-methods",
                    "classes": "northbound-toolbar",
                    "search": {"placeholder": "Search APIs"},
                    "filters": [{
                        "key": "module",
                        "column": 0,
                        "allLabel": "All modules",
                        "options": modules,
                    }],
                },
                {
                    "type": "reference",
                    "title": "References",
                    "items": [
                        {"label": "Interpretation", "ref": "reference-interpretation"},
                        {"label": "Types", "ref": "reference-types"},
                        {"label": "Error values", "ref": "reference-error-values"},
                    ],
                },
                {
                    "type": "table",
                    "id": "api-methods",
                    "columns": [
                        {"key": "module", "label": "Module"},
                        {"key": "methods", "label": "Methods", "wrap": "preline"},
                        {"key": "version", "label": "API version"},
                        {"key": "deprecated", "label": "To be deprecated (post RDK9)"},
                        {"key": "details", "label": "View Details"},
                    ],
                    "rows": rows,
                },
            ],
        }],
        "definitions": definitions,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Extracted Firebolt API JSON file")
    parser.add_argument(
        "-o", "--output", type=Path,
        help="Page-format JSON output (default: <input>-page.json)",
    )
    args = parser.parse_args()

    output_path = args.output or args.input.with_name(f"{args.input.stem}-page.json")
    source = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(source, dict):
        raise ValueError("input JSON must contain an object")
    converted = convert_document(source)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(converted, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Generated {output_path} ({len(converted['definitions']) - 3} API entries)")


if __name__ == "__main__":
    main()
