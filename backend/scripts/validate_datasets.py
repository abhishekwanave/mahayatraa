"""Validate all MahaYatra JSON datasets for schema, uniqueness, no nulls, and referential integrity."""

import json
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def check_no_nulls(obj, path: str = "") -> list[str]:
    errors = []
    if obj is None:
        errors.append(f"Null value at {path}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            errors.extend(check_no_nulls(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            errors.extend(check_no_nulls(item, f"{path}[{idx}]"))
    return errors


def main() -> int:
    errors: list[str] = []

    # 1. Load destinations
    with open(DATA_DIR / "destinations" / "destinations.json", "r", encoding="utf-8") as f:
        dests = json.load(f)
    if len(dests) != 75:
        errors.append(f"Expected exactly 75 destinations, got {len(dests)}")

    dest_ids = [d["id"] for d in dests]
    if len(set(dest_ids)) != 75:
        errors.append("Duplicate destination IDs found")

    # 2. Categories
    with open(DATA_DIR / "destinations" / "destination_categories.json", "r", encoding="utf-8") as f:
        cats_raw = json.load(f)
    cats = cats_raw if isinstance(cats_raw, list) else cats_raw.get("categories", [])
    cat_ids = {c["id"] for c in cats}
    for d in dests:
        if d["category_id"] not in cat_ids:
            errors.append(f"Destination {d['id']} has unknown category_id {d['category_id']}")

    # 3. Sources
    with open(DATA_DIR / "sources" / "source_registry.json", "r", encoding="utf-8") as f:
        sources_raw = json.load(f)
    sources = sources_raw if isinstance(sources_raw, list) else sources_raw.get("sources", [])
    source_ids = {s["id"] for s in sources}
    for d in dests:
        for sid in d.get("source_ids", []):
            if sid not in source_ids:
                errors.append(f"Destination {d['id']} references unknown source_id {sid}")

    # 4. Check all JSON files in data/ for valid JSON and zero null values
    json_files = list(DATA_DIR.rglob("*.json"))
    for jf in json_files:
        try:
            with open(jf, "r", encoding="utf-8") as f:
                data = json.load(f)
            null_errs = check_no_nulls(data, str(jf.relative_to(DATA_DIR)))
            errors.extend(null_errs)
        except Exception as exc:
            errors.append(f"Invalid JSON in {jf}: {exc}")

    # 5. Entry fee rule: missing fee must never be marked verified=0
    for d in dests:
        ef = d.get("entry_fee", {})
        if ef.get("verification_status") == "unverified" and ef.get("indian_adult_inr") == 0:
            errors.append(f"Destination {d['id']} treats unverified fee as 0")

    print(f"Validated {len(json_files)} JSON files and {len(dests)} destinations.")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:20]:
            print(f"  - {e}")
        return 1
    print("ALL DATASET VALIDATIONS PASSED (0 nulls, 75 unique destinations, valid foreign keys).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
