from pathlib import Path
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 850})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.set_content((root / "index.html").read_text(encoding="utf-8"))
    assert page.locator("#results article").count() == 7
    page.locator("#query").fill("handbook")
    assert page.locator("#results article").count() == 1
    page.locator("#reset").click()
    page.locator("#source").select_option("Teams")
    assert page.locator("#results article").count() == 2
    page.locator("#reset").click()
    page.locator("#kind").select_option("Folder")
    assert page.locator("#results article").count() == 2
    page.locator("#reset").click()
    record = {"title":"Test guide","platform":"SharePoint","kind":"File","path":"Guides","keywords":"help","url":"https://example.sharepoint.com/sites/Example"}
    def upload(obj):
        page.locator("#import").set_input_files({"name":"test.json","mimeType":"application/json","buffer":json.dumps(obj).encode()})
    upload([record])
    page.get_by_text("Imported 1 resources.", exact=True).wait_for()
    assert page.locator("#results a").get_attribute("href") == record["url"]
    upload([{**record,"url":"javascript:alert(1)"}])
    page.get_by_text("Import rejected:", exact=False).wait_for()
    assert page.locator("#results a").get_attribute("href") == record["url"]
    upload([{**record, "accessToken": "x"}])
    page.get_by_text("must not include", exact=False).wait_for()
    page.locator("#sample").click()
    page.locator("#reviewStatus").select_option("stale")
    assert page.locator("#results article").count() == 7
    assert page.locator("#results .stale").count() == 7
    for date, stale in (("2000-01-01", 1), ("2999-01-01", 1)):
        upload([{**record, "ownerRole": "Lead", "lastReviewed": date}])
        page.get_by_text("Imported 1 resources.", exact=True).wait_for()
        page.locator("#reviewStatus").select_option("stale")
        assert page.locator("#results article").count() == stale
    page.locator("#sample").click()
    assert page.locator("#results article").count() == 7
    out = root / "screenshots"
    out.mkdir(exist_ok=True)
    page.screenshot(path=str(out / "navigator.png"), full_page=True)
    page.locator("#theme").click()
    assert page.locator("body.dark").count() == 1
    page.screenshot(path=str(out / "navigator-dark.png"), full_page=True)
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.screenshot(path=str(out / "navigator-mobile.png"), full_page=True)
    assert not errors, errors
    browser.close()
print("Navigator smoke tests passed.")
