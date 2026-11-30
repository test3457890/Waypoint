"""Browser regression checks for the public, local-only navigator."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
BASE_RECORD = {
    "title": "Test handbook", "platform": "SharePoint", "kind": "File",
    "path": "Example / Guides", "keywords": "fictional test",
    "url": "https://example.sharepoint.com/sites/Example/Guide.pdf",
}


def import_catalog(page, records):
    page.locator("#import").set_input_files({
        "name": "fixture.json", "mimeType": "application/json",
        "buffer": json.dumps(records).encode("utf-8"),
    })


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 850}, accept_downloads=True)
    errors, requests = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda request: requests.append(request.url))
    page.set_content((ROOT / "navigator/index.html").read_text(encoding="utf-8"))
    cards = page.locator("#results article")
    expect(cards).to_have_count(7)
    expect(page.locator("#results a")).to_have_count(0)
    page.locator("#query").fill("safety")
    expect(cards).to_have_count(1)
    page.locator("#reset").click()
    page.locator("#source").select_option("Teams")
    expect(cards).to_have_count(2)
    page.locator("#kind").select_option("File")
    expect(cards).to_have_count(0)
    page.locator("#reset").click()
    expect(cards).to_have_count(7)

    record = dict(BASE_RECORD, title="<img src=x onerror=alert(1)>")
    import_catalog(page, [record])
    expect(page.locator("#message")).to_have_text("Imported 1 resources.")
    expect(cards).to_have_count(1)
    expect(cards.locator("h3")).to_have_text(record["title"])
    expect(cards.locator("img")).to_have_count(0)
    expect(cards.locator("a")).to_have_attribute("href", record["url"])
    expect(cards.locator("a")).to_have_attribute("rel", "noopener noreferrer")

    for bad_url in ("javascript:alert(1)", "http://example.sharepoint.com/a",
                    "https://example.sharepoint.com.evil.invalid/a",
                    "https://user:pass@example.sharepoint.com/a"):
        import_catalog(page, [dict(BASE_RECORD, url=bad_url)])
        expect(page.locator("#message")).to_contain_text("Import rejected:")
        expect(cards.locator("h3")).to_have_text(record["title"])

    with page.expect_download() as download_info:
        page.locator("#export").click()
    download = download_info.value
    assert json.loads(Path(download.path()).read_text(encoding="utf-8")) == [record]

    page.locator("#sample").click()
    expect(cards).to_have_count(7)
    expect(page.locator("#results a")).to_have_count(0)
    page.locator("#theme").click()
    expect(page.locator("body")).to_have_class("dark")
    page.set_viewport_size({"width": 390, "height": 844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert not errors, errors
    assert not requests, requests
    browser.close()
print("Navigator browser checks passed.")
