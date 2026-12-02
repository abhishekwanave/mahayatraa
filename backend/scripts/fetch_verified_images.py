"""Fetch genuine destination-specific photographs from Wikipedia/Wikimedia APIs concurrently, verify HTTP 200 image payloads, and cache locally."""

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import httpx

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PHOTOS_DIR = BASE_DIR / "static" / "destination_photos"
PHOTOS_DIR.mkdir(parents=True, exist_ok=True)

WIKI_API = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "MahaYatraTourismPlatform/1.0 (local-educational-app)"}


def _search_wiki_image(client: httpx.Client, name: str, district: str) -> dict | None:
    clean_name = name.split("(")[0].split("&")[0].strip()
    no_suffix = clean_name
    for suf in (" Fort", " Temple", " Beach", " Waterfall", " Waterfalls", " Wildlife Sanctuary", " Tiger Reserve", " National Park"):
        if no_suffix.endswith(suf):
            no_suffix = no_suffix[: -len(suf)].strip()

    candidates = []
    for base in (clean_name, no_suffix):
        for cand in (base, f"{base}, Maharashtra", f"{base}, {district}"):
            if cand not in candidates:
                candidates.append(cand)

    for title in candidates:
        try:
            r = client.get(
                WIKI_API,
                params={
                    "action": "query",
                    "titles": title,
                    "prop": "pageimages|info",
                    "inprop": "url",
                    "pithumbsize": 800,
                    "redirects": 1,
                    "format": "json",
                },
            )
            if r.status_code != 200:
                continue
            pages = r.json().get("query", {}).get("pages", {})
            for pid, pdata in pages.items():
                if pid == "-1":
                    continue
                thumb = pdata.get("thumbnail", {}).get("source")
                if thumb and not thumb.lower().endswith(".svg"):
                    return {
                        "wiki_title": pdata.get("title", title),
                        "source_url": pdata.get("fullurl", f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"),
                        "remote_image_url": thumb,
                        "pageimage": pdata.get("pageimage", ""),
                    }
        except Exception:
            continue

    try:
        r = client.get(
            WIKI_API,
            params={
                "action": "query",
                "generator": "search",
                "gsrsearch": f"{clean_name} {district} Maharashtra",
                "gsrlimit": 3,
                "prop": "pageimages|info",
                "inprop": "url",
                "pithumbsize": 800,
                "format": "json",
            },
        )
        if r.status_code == 200:
            pages = r.json().get("query", {}).get("pages", {})
            for pdata in sorted(pages.values(), key=lambda x: x.get("index", 99)):
                ptitle = pdata.get("title", "").lower()
                first_word = clean_name.lower().split()[0]
                if first_word not in ptitle and clean_name.lower() not in ptitle:
                    continue
                thumb = pdata.get("thumbnail", {}).get("source")
                if thumb and not thumb.lower().endswith(".svg"):
                    return {
                        "wiki_title": pdata.get("title", clean_name),
                        "source_url": pdata.get("fullurl", ""),
                        "remote_image_url": thumb,
                        "pageimage": pdata.get("pageimage", ""),
                    }
    except Exception:
        pass
    return None


def _process_destination(d: dict) -> dict:
    did = d["id"]
    name = d["name"]
    district = d["district"]

    with httpx.Client(timeout=10.0, follow_redirects=True, headers=HEADERS) as client:
        info = _search_wiki_image(client, name, district)
        existing_files = list(PHOTOS_DIR.glob(f"{did}.*"))
        if existing_files and existing_files[0].stat().st_size > 2000:
            lp = existing_files[0]
            return {
                "destination_id": did,
                "destination_name": name,
                "title": f"{name} — {info['wiki_title']}" if info else name,
                "image_url": f"/api/gallery/photo/{did}",
                "remote_image_url": info["remote_image_url"] if info else "",
                "source_url": info["source_url"] if info else f"https://en.wikipedia.org/wiki/{name.split('(')[0].strip().replace(' ', '_')}",
                "attribution": f"Wikimedia Commons / Wikipedia ({info['pageimage'] or info['wiki_title']})" if info else "Wikimedia Commons / Wikipedia",
                "license": "Wikimedia Commons / Wikipedia Page Image",
                "category_id": d["category_id"],
                "is_fallback": False,
                "verified_status": "verified",
                "local_file": lp.name,
                "bytes": lp.stat().st_size,
            }

        if info:
            for _attempt in range(2):
                try:
                    img_resp = client.get(info["remote_image_url"])
                    ctype = img_resp.headers.get("content-type", "")
                    if img_resp.status_code == 200 and ctype.startswith("image/") and len(img_resp.content) > 2000:
                        ext = ".png" if "png" in ctype else (".webp" if "webp" in ctype else ".jpg")
                        local_path = PHOTOS_DIR / f"{did}{ext}"
                        local_path.write_bytes(img_resp.content)
                        return {
                            "destination_id": did,
                            "destination_name": name,
                            "title": f"{name} — {info['wiki_title']}",
                            "image_url": f"/api/gallery/photo/{did}",
                            "remote_image_url": info["remote_image_url"],
                            "source_url": info["source_url"],
                            "attribution": f"Wikimedia Commons / Wikipedia ({info['pageimage'] or info['wiki_title']})",
                            "license": "Wikimedia Commons / Wikipedia Page Image",
                            "category_id": d["category_id"],
                            "is_fallback": False,
                            "verified_status": "verified",
                            "local_file": local_path.name,
                            "bytes": len(img_resp.content),
                        }
                except Exception:
                    pass

    return {
        "destination_id": did,
        "destination_name": name,
        "title": f"{name} — Illustrated Category Fallback",
        "image_url": f"/api/gallery/destination/{did}.svg",
        "remote_image_url": "",
        "source_url": f"/explore/{did}",
        "attribution": "MahaYatra Local Vector Fallback",
        "license": "Project Fallback Asset",
        "category_id": d["category_id"],
        "is_fallback": True,
        "verified_status": "fallback_only",
        "local_file": "",
        "bytes": 0,
    }


def main() -> None:
    with open(DATA_DIR / "destinations" / "destinations.json", "r", encoding="utf-8") as f:
        dests = json.load(f)

    results_by_id: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(_process_destination, d): d["id"] for d in dests}
        for fut in as_completed(futures):
            res = fut.result()
            results_by_id[res["destination_id"]] = res

    manifest = [results_by_id[d["id"]] for d in dests]
    with open(DATA_DIR / "destinations" / "destination_images_manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    ok_count = sum(1 for m in manifest if not m["is_fallback"])
    fb_count = sum(1 for m in manifest if m["is_fallback"])
    print(f"Completed: {ok_count} verified real photographs, {fb_count} fallback illustrations.", flush=True)


if __name__ == "__main__":
    main()
