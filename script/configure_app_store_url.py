#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
BUILDER_PATH = ROOT / "script" / "build_landing_pages.py"


def validate_app_store_url(value: str) -> str:
    url = value.strip()
    if not url:
        raise ValueError("App Store URL is empty")

    parsed = urlparse(url)
    if parsed.scheme != "https":
        raise ValueError("App Store URL must use https")
    if parsed.netloc.lower() != "apps.apple.com":
        raise ValueError("App Store URL host must be apps.apple.com")
    if "/app/" not in parsed.path:
        raise ValueError("App Store URL path must contain /app/")
    if not re.search(r"/id\d{6,}(?:$|[/?#])", parsed.path):
        raise ValueError("App Store URL path must contain an App Store id segment such as /id1234567890")
    return url


def run_validator() -> None:
    result = subprocess.run(
        [str(ROOT / "script" / "validate_landing_local.js")],
        cwd=ROOT,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Point the Corner Peek homepage download buttons at a Mac App Store listing."
    )
    parser.add_argument("--url", default=os.environ.get("PEEK_APP_STORE_URL", ""), help="Real Mac App Store URL")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print the planned change without writing files")
    parser.add_argument("--skip-validate", action="store_true", help="Skip local landing validation after writing")
    args = parser.parse_args()

    try:
        url = validate_app_store_url(args.url)
    except ValueError as exc:
        print(f"configure_app_store_url failed: {exc}", file=sys.stderr)
        return 1

    app_id = re.search(r"/id(\d{6,})", urlparse(url).path).group(1)
    source = BUILDER_PATH.read_text(encoding="utf-8")
    updated, count = re.subn(r'^APP_STORE_ID = "\d+"$', f'APP_STORE_ID = "{app_id}"', source, flags=re.MULTILINE)
    if count != 1:
        print("configure_app_store_url failed: APP_STORE_ID not found in build_landing_pages.py", file=sys.stderr)
        return 1

    print(f"App Store URL accepted: {url}")
    print(f"App Store id: {app_id} ({'unchanged' if updated == source else 'will change'})")

    if args.dry_run:
        print("DRY RUN: no files written")
        return 0

    BUILDER_PATH.write_text(updated, encoding="utf-8")
    subprocess.run([sys.executable, str(BUILDER_PATH)], cwd=ROOT, check=True)

    if not args.skip_validate:
        run_validator()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
