#!/usr/bin/env python3
"""Monthly Municipal Fee & PDF Drift Monitor for Southeast Michigan Seller Data.

Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com

Checks all official building and water URLs (and linked PDFs) in data/municipal-watch-targets.json,
prioritizing Southgate ($60 vs $85 reinspection watch), Woodhaven (Fee Schedule / Home Resale PDFs),
and Westland (Ch. 46 Master Fee Schedule). Compares SHA-256 hashes and extracted dollar amounts
against data/municipal-snapshots.json and emits a Markdown drift report.
"""

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
TARGETS_PATH = DATA_DIR / "municipal-watch-targets.json"
SNAPSHOTS_PATH = DATA_DIR / "municipal-snapshots.json"
CANONICAL_ATTRIBUTION = "Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com"

DOLLAR_RE = re.compile(r"\$\s?\d{1,4}(?:,\d{3})*(?:\.\d{2})?")
PDF_LINK_RE = re.compile(r'href=["\']([^"\']+\.pdf(?:\?[^"\']*)?)["\']', re.IGNORECASE)
USER_AGENT = "SE-Michigan-Seller-Data-Monitor/1.0 (+https://github.com/psleerealty/se-michigan-seller-data)"


def fetch_url(url: str, timeout: int = 20) -> tuple[int | None, bytes, str, str | None]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", 200)
            content_type = resp.headers.get("Content-Type", "")
            body = resp.read()
            return status, body, content_type, None
    except urllib.error.HTTPError as e:
        return e.code, b"", "", f"HTTP {e.code}"
    except Exception as e:
        return None, b"", "", str(e)


def normalize_html_for_hash(body: bytes) -> str:
    text = body.decode("utf-8", errors="ignore")
    text = re.sub(r"<script\b[^>]*>.*?</script>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<style\b[^>]*>.*?</style>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_dollars(text: str) -> list[str]:
    found = sorted({m.replace(" ", "") for m in DOLLAR_RE.findall(text)})
    return found[:40]


def discover_key_pdfs(base_url: str, html_bytes: bytes) -> list[str]:
    html = html_bytes.decode("utf-8", errors="ignore")
    keywords = ("resale", "sale", "fee", "schedule", "inspection", "occupancy", "compliance", "water", "affidavit")
    pdfs = []
    for href in PDF_LINK_RE.findall(html):
        if any(k in href.lower() for k in keywords):
            full = urllib.parse.urljoin(base_url, href)
            if full not in pdfs:
                pdfs.append(full)
    return pdfs[:6]


def main() -> None:
    parser = argparse.ArgumentParser(description="Check official SE MI municipal URLs/PDFs for fee drift.")
    parser.add_argument("--update-snapshots", action="store_true", help="Write latest hashes to municipal-snapshots.json")
    parser.add_argument("--report-md", type=Path, default=None, help="Optional path to write Markdown report")
    parser.add_argument("--fail-on-drift", action="store_true", help="Exit with status 2 if drift is detected")
    args = parser.parse_args()

    targets_data = json.loads(TARGETS_PATH.read_text(encoding="utf-8"))
    prev_snapshots = (
        json.loads(SNAPSHOTS_PATH.read_text(encoding="utf-8"))
        if SNAPSHOTS_PATH.exists()
        else {"snapshots": {}}
    )
    prev_map = prev_snapshots.get("snapshots", {})
    new_map: dict[str, dict] = {}

    today = dt.date.today().isoformat()
    drift_items: list[dict] = []
    errors: list[dict] = []
    checked_count = 0

    for target in targets_data["targets"]:
        muni = target["municipality"]
        priority = target["priority"]
        urls_to_check = list(target["watch_urls"])
        discovered_pdfs: list[str] = []

        for url in urls_to_check:
            checked_count += 1
            status, body, content_type, err = fetch_url(url)
            if err:
                errors.append({"municipality": muni, "priority": priority, "url": url, "error": err})
                continue

            is_pdf = "pdf" in content_type.lower() or url.lower().endswith(".pdf")
            if is_pdf:
                content_hash = hashlib.sha256(body).hexdigest()
                dollars = extract_dollars(body.decode("latin-1", errors="ignore"))
            else:
                norm_text = normalize_html_for_hash(body)
                content_hash = hashlib.sha256(norm_text.encode("utf-8")).hexdigest()
                dollars = extract_dollars(norm_text)
                for pdf_url in discover_key_pdfs(url, body):
                    if pdf_url not in urls_to_check and pdf_url not in discovered_pdfs:
                        discovered_pdfs.append(pdf_url)

            record = {
                "municipality": muni,
                "priority": priority,
                "url": url,
                "is_pdf": is_pdf,
                "status": status,
                "sha256": content_hash,
                "dollar_mentions": dollars,
                "checked_date": today,
            }
            new_map[url] = record

            prev = prev_map.get(url)
            if prev:
                prev_dollars = prev.get("dollar_mentions", [])
                if prev.get("sha256") != content_hash or prev_dollars != dollars:
                    added_dollars = sorted(set(dollars) - set(prev_dollars))
                    removed_dollars = sorted(set(prev_dollars) - set(dollars))
                    if is_pdf or added_dollars or removed_dollars:
                        drift_items.append({
                            "municipality": muni,
                            "priority": priority,
                            "url": url,
                            "is_pdf": is_pdf,
                            "added_dollars": added_dollars,
                            "removed_dollars": removed_dollars,
                            "hash_changed": prev.get("sha256") != content_hash,
                        })

        # Also hash discovered fee/resale PDFs linked from priority pages
        for pdf_url in discovered_pdfs:
            checked_count += 1
            status, body, content_type, err = fetch_url(pdf_url)
            if err:
                continue
            pdf_hash = hashlib.sha256(body).hexdigest()
            pdf_dollars = extract_dollars(body.decode("latin-1", errors="ignore"))
            new_map[pdf_url] = {
                "municipality": muni,
                "priority": priority,
                "url": pdf_url,
                "is_pdf": True,
                "status": status,
                "sha256": pdf_hash,
                "dollar_mentions": pdf_dollars,
                "checked_date": today,
            }
            prev = prev_map.get(pdf_url)
            if prev and prev.get("sha256") != pdf_hash:
                drift_items.append({
                    "municipality": muni,
                    "priority": priority,
                    "url": pdf_url,
                    "is_pdf": True,
                    "added_dollars": sorted(set(pdf_dollars) - set(prev.get("dollar_mentions", []))),
                    "removed_dollars": sorted(set(prev.get("dollar_mentions", [])) - set(pdf_dollars)),
                    "hash_changed": True,
                })

    if args.update_snapshots:
        payload = {
            "attribution": CANONICAL_ATTRIBUTION,
            "updated_date": today,
            "urls_tracked": len(new_map),
            "snapshots": new_map,
        }
        SNAPSHOTS_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        f"# Monthly Municipal Fee Drift Report ({today})",
        "",
        f"*{CANONICAL_ATTRIBUTION}*",
        "",
        f"- **URLs/PDFs checked:** {checked_count}",
        f"- **Drift alerts detected:** {len(drift_items)}",
        f"- **Fetch errors:** {len(errors)}",
        "",
        "## Priority Checks (Southgate, Woodhaven, Westland & Southfield First)",
        "- **Southgate:** Verify `$200` exterior inspection and `$60` re-inspection fee on `home_sales.php` and linked PDFs.",
        "- **Woodhaven:** Verify `$200` initial, `$40`/inspector re-inspection, furnace (>2 yrs) cert, and 60-day Buyer's Affidavit PDFs.",
        "- **Westland:** Verify `$250` Certificate of Approval and `$80` Approval Letter to Close (Ch. 46 Master Fee Schedule).",
        "- **Southfield:** Monitor brand-new April 2026 Ordinance #1835 (`$190` POS inspection) and `point-of-sale-packet.pdf` for council amendments.",
        "",
    ]

    if drift_items:
        lines.append("## Detected Drift")
        for d in drift_items:
            lines.append(
                f"- **[{d['priority']}] {d['municipality']}** — {d['url']} "
                f"(PDF={d['is_pdf']}, added_dollars={d['added_dollars']}, removed_dollars={d['removed_dollars']})"
            )
    else:
        lines.append("## Detected Drift\nNo fee or PDF hash changes detected against previous snapshot.")

    if errors:
        lines.append("\n## Fetch Errors")
        for e in errors:
            lines.append(f"- **[{e['priority']}] {e['municipality']}** — {e['url']} ({e['error']})")

    report = "\n".join(lines) + "\n"
    if args.report_md:
        args.report_md.write_text(report, encoding="utf-8")
    print(report)

    if args.fail_on_drift and drift_items:
        sys.exit(2)


if __name__ == "__main__":
    main()
