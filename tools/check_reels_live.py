#!/usr/bin/env python3
"""Opens every reel in REELS while logged out and confirms it is still one of my reels.

    python3 tools/check_reels_live.py

Needs Playwright with Chromium (pip install playwright && playwright install chromium).
It never signs in: Instagram shows a public reel's details to anyone, and a removed or
private one as "Post isn't available". Run by the weekly check; changes nothing.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from video_pages import REELS, IG_PATH, reel_url  # noqa: E402

HANDLE = "mohammeddala_ali"


def main():
    from playwright.sync_api import sync_playwright
    bad = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(locale="en-US")
        for code, r in REELS.items():
            title = r["title_ar"]
            page = ctx.new_page()
            try:
                page.goto(reel_url(code, r["kind"]), wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(3000)
                og = page.eval_on_selector('meta[property="og:url"]', "e => e.content") if page.query_selector('meta[property="og:url"]') else ""
                ok = f"/{HANDLE}/{IG_PATH[r['kind']]}/{code}/" in (og or "")
                print(("✓" if ok else "✗"), code, title, "" if ok else f"(page: {page.title()!r})")
                if not ok:
                    bad.append(code)
            except Exception as e:  # a timeout is reported, not hidden
                print("✗", code, title, f"({type(e).__name__})")
                bad.append(code)
            finally:
                page.close()
        browser.close()
    print(f"{len(REELS) - len(bad)} of {len(REELS)} reels open as {HANDLE}'s reel")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
