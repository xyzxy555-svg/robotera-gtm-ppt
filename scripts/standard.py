"""Resolve the seven standard pages and visual assets of the December logistics deck."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PAGES = json.loads((ROOT / "references" / "standard-pages.json").read_text(encoding="utf-8"))


def resolve_page(page):
    if "standard" not in page:
        return page
    key = str(page["standard"])
    if key not in PAGES:
        raise ValueError("standard pages are 1, 2, 3, 14, 18, 27 and 34")
    preset = PAGES[key]
    if page.get("type", preset["type"]) != preset["type"]:
        raise ValueError(f"standard page {key} uses the {preset['type']} layout")
    merged = {**preset, **page}
    if key == "1" and merged["title"] != preset["title"] and "date" not in page:
        merged.pop("date", None)
    return merged


def image_path(base, name):
    if name.startswith("@"):
        file = name[1:]
        if Path(file).name != file or file.lower().split(".")[-1] not in {"jpg", "png"}:
            raise ValueError("use @filename.png or @filename.jpg for a built-in picture")
        return ASSETS / file
    return base / name
