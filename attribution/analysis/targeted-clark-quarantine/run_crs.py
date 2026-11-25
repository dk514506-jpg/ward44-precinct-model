#!/usr/bin/env python3
"""Capture Lane 1 CRS data for CHARGE-ATTR-TARGETED-CLARK-v1."""

import base64
import html
import re
import time
from pathlib import Path

import requests

BASE = "https://crs.cookcountyclerkil.gov"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
PINS = ["14201040060000", "14201040070000"]


def html_to_text(raw_html: str) -> str:
    # Strip script/style
    text = re.sub(r"<script[^>]*>.*?</script>", "", raw_html, flags=re.S | re.I)
    text = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return "\n".join(lines)


def extract_token(text: str) -> str:
    m = re.search(r'name="__RequestVerificationToken"[^>]+value="([^"]+)"', text)
    return m.group(1) if m else None


def save(name: str, html_content: str) -> None:
    Path(name).write_text(html_content, encoding="utf-8")
    Path(name.replace(".html", ".txt")).write_text(html_to_text(html_content), encoding="utf-8")
    print(f"saved {name}")


def main():
    session = requests.Session()
    session.headers.update({
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    })

    # 1. Get search page
    r = session.get(f"{BASE}/Search", allow_redirects=True)
    r.raise_for_status()
    search_html = r.text
    token = extract_token(search_html)
    print("token:", token[:30] if token else None)
    Path("crs-search.html").write_text(search_html, encoding="utf-8")

    all_links = {}
    for pin in PINS:
        print(f"\n--- PIN {pin} ---")
        time.sleep(1)
        data = {
            "inputField": pin,
            "__RequestVerificationToken": token,
            "submitButton": "AddressSearch",
        }
        r = session.post(f"{BASE}/Search?strAction=Search", data=data, allow_redirects=False)
        print("POST status:", r.status_code, "location:", r.headers.get("Location"))

        time.sleep(1)
        r2 = session.get(f"{BASE}/Search/ResultByAddress?id1={pin}", allow_redirects=True)
        print("ResultByAddress status:", r2.status_code, "len:", len(r2.text))
        save(f"crs-resultbyaddress-{pin}.html", r2.text)

        time.sleep(1)
        r3 = session.get(f"{BASE}/Search/ResultByPin?id1={pin}", allow_redirects=True)
        print("ResultByPin status:", r3.status_code, "len:", len(r3.text))
        save(f"crs-resultbypin-{pin}.html", r3.text)

        # Harvest dId/hId from links like /Document/Detail?dId=...&hId=...
        links = []
        for href in re.findall(r'/Document/Detail\?dId=([^&]+)&amp;hId=([^&]+)', r3.text):
            links.append((href[0], href[1]))
        # Also try unescaped
        for href in re.findall(r'/Document/Detail\?dId=([^&]+)&hId=([^&\s"]+)', r3.text):
            if (href[0], href[1]) not in links:
                links.append((href[0], href[1]))
        all_links[pin] = links
        print(f"found {len(links)} doc links")

    # Fetch each unique doc detail
    fetched_docs = set()
    for pin, links in all_links.items():
        for b64, hid in links:
            try:
                doc_id = base64.b64decode(b64).decode("utf-8", errors="replace")
            except Exception:
                doc_id = b64.replace("/", "_").replace("+", "-")
            print(f"\n--- doc {doc_id} (pin {pin}) ---")
            if doc_id in fetched_docs:
                print("already fetched, skipping")
                continue
            fetched_docs.add(doc_id)
            time.sleep(1)
            detail_url = f"{BASE}/Document/Detail?dId={b64}&hId={hid}"
            r = session.get(detail_url, allow_redirects=True)
            print("detail status:", r.status_code, "len:", len(r.text))
            if r.status_code == 200:
                save(f"crs-doc-{doc_id}.html", r.text)

    # Trust lane
    trust_numbers = set()
    for doc_id in fetched_docs:
        p = Path(f"crs-doc-{doc_id}.txt")
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r'Trust\s*#\s*(\d{3,})', txt, re.IGNORECASE):
            trust_numbers.add(m.group(1))
        # Also look for numeric sequences labeled TRUST in legal description
        for m in re.finditer(r'\b(\d{6,})\b', txt):
            # crude filter: only if near "trust"
            if re.search(r'trust', txt[max(0, m.start()-100):m.end()+100], re.IGNORECASE):
                trust_numbers.add(m.group(1))

    print("\ntrust numbers found:", trust_numbers)
    if trust_numbers:
        r = session.get(f"{BASE}/Search/Additional", allow_redirects=True)
        additional_html = r.text
        Path("crs-additional.html").write_text(additional_html, encoding="utf-8")
        tokens = re.findall(r'name="__RequestVerificationToken"[^>]+value="([^"]+)"', additional_html)
        collapse_token = tokens[3] if len(tokens) >= 4 else (tokens[0] if tokens else None)
        print("collapse7 token:", collapse_token[:30] if collapse_token else None)
        for tnum in trust_numbers:
            print(f"\n--- trust number {tnum} ---")
            time.sleep(1)
            data = {
                "TrustNumber": tnum,
                "__RequestVerificationToken": collapse_token,
                "submitButton": "search",
            }
            r = session.post(f"{BASE}/Search/Additional?Index=%23collapse7", data=data, allow_redirects=False)
            print("POST trust status:", r.status_code, "location:", r.headers.get("Location"))
            time.sleep(1)
            r2 = session.get(f"{BASE}/Search/ResultByTrustNum?id1={tnum}", allow_redirects=True)
            print("trust result status:", r2.status_code, "len:", len(r2.text))
            save(f"crs-trust-{tnum}.html", r2.text)

    print("\nCRS capture complete.")


if __name__ == "__main__":
    main()
