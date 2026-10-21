"""Fill the manifest placeholders and zip the Teams app package. stdlib only.

    python package.py --bot-id <Entra app (client) id> \
        --developer-name "Kenneth Lionel" \
        --website https://<a page you own> --privacy https://<...> --terms https://<...>

--app-id defaults to a fresh random GUID (the Teams app id is its own id; it
does not have to equal the bot id). Writes dist/jarvis-teams.zip with
manifest.json, color.png and outline.png at the ROOT of the zip; Teams rejects
a package whose files sit inside a folder. Nothing here contacts any service.

Also run make_icons.py first if color.png / outline.png are missing.
"""
from __future__ import annotations

import argparse
import json
import re
import uuid
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
GUID = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")


def https_url(v: str) -> str:
    if not v.startswith("https://") or len(v) > 2048 or any(c.isspace() for c in v):
        raise argparse.ArgumentTypeError("must be an https:// URL")
    return v


def guid(v: str) -> str:
    if not GUID.match(v):
        raise argparse.ArgumentTypeError("must be a GUID")
    return v.lower()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bot-id", required=True, type=guid)
    ap.add_argument("--app-id", type=guid, default=str(uuid.uuid4()))
    ap.add_argument("--developer-name", required=True)
    ap.add_argument("--website", required=True, type=https_url)
    ap.add_argument("--privacy", required=True, type=https_url)
    ap.add_argument("--terms", required=True, type=https_url)
    a = ap.parse_args()

    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    manifest["id"] = a.app_id
    manifest["bots"][0]["botId"] = a.bot_id
    manifest["developer"] = {
        "name": a.developer_name[:32],
        "websiteUrl": a.website,
        "privacyUrl": a.privacy,
        "termsOfUseUrl": a.terms,
    }
    leftover = re.findall(r"\{\{[A-Z_]+\}\}", json.dumps(manifest))
    if leftover:
        raise SystemExit(f"unfilled placeholders: {leftover}")
    bot = manifest["bots"][0]
    if bot["scopes"] != ["personal"]:
        raise SystemExit("refusing: bot scopes must be exactly ['personal']")

    for icon in ("color.png", "outline.png"):
        if not (HERE / icon).is_file():
            raise SystemExit(f"{icon} missing; run make_icons.py")
    out = HERE / "dist" / "jarvis-teams.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(manifest, indent=2))
        z.write(HERE / "color.png", "color.png")
        z.write(HERE / "outline.png", "outline.png")
    print(f"wrote {out} (app id {a.app_id}, bot id {a.bot_id})")
    print("Upload: Teams > Apps > Manage your apps > Upload an app > Upload a custom app.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
