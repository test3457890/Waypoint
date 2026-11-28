from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
out = root / "screenshots"
out.mkdir(exist_ok=True)
with sync_playwright() as w:
    browser = w.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 850})
    errors, requests = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: requests.append(r.url))
    page.set_content((root / "index.html").read_text(encoding="utf-8"))
    assert page.locator("#cards article").count() == 11
    page.screenshot(path=str(out / "dashboard.png"))
    for label, count in [("Tasks", 3), ("Teams", 3), ("Resources", 2), ("Risks", 2), ("Training", 1)]:
        page.get_by_role("button", name=label, exact=True).click()
        assert page.locator("#cards article").count() == count
    page.get_by_role("button", name="Tasks", exact=True).click()
    page.screenshot(path=str(out / "tasks.png"))
    page.locator("#role").select_option("Safety lead")
    assert page.locator("#cards article").count() == 1
    page.locator("#search").fill("nonexistent")
    assert page.locator("#cards article").count() == 0
    assert page.get_by_text("No matching records.").is_visible()
    page.locator("#search").fill("safety")
    assert page.locator("#cards article").count() == 1
    page.locator("#search").fill("")
    page.locator("#role").select_option("All roles")
    page.get_by_role("button", name="Risks", exact=True).click()
    page.get_by_role("button", name="Dark mode").click()
    assert page.locator("body.dark").count() == 1
    page.screenshot(path=str(out / "risks-dark.png"))
    page.set_viewport_size({"width": 390, "height": 844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.screenshot(path=str(out / "mobile.png"), full_page=True)
    assert not errors, errors
    assert not requests, requests
    browser.close()
print("13 smoke checks passed; four screenshots saved.")
