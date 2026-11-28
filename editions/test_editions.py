from pathlib import Path
import re
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
for edition in ("cyber", "flight-simulation", "organization"):
    source = (root / edition / "index.html").read_text(encoding="utf-8")
    assert not re.search(r"data:image|<img\b|myerauedu|Embry.Riddle|Professor Jesse|Brett|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}", source, re.I), edition

with sync_playwright() as p:
    browser = p.chromium.launch()
    for edition, query in (("cyber", "Detection"), ("flight-simulation", "ATC")):
        page = browser.new_page(viewport={"width": 1200, "height": 850})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto((root / edition / "index.html").as_uri())
        page.locator("#tab-files").click()
        page.locator("#search").fill(query)
        assert "1 results" in page.locator("#file-count").inner_text(), edition
        page.locator("#tab-tasks").click()
        assert page.locator("#task-guide article").count() == 4, edition
        page.locator("#tab-training").click()
        page.locator("#begin-training").click()
        assert page.locator("#training-banner").is_visible(), edition
        page.locator("#practice-risk").click()
        page.locator("#save-risk").click()
        assert page.locator("#draft-list article").count() == 1, edition
        assert page.locator("#export-all").is_disabled(), edition
        page.locator("#exit-training").click()
        assert page.locator("#draft-list article").count() == 0, edition
        page.locator("#tab-home").click()
        page.screenshot(path=str(root / (edition + ".png")), full_page=True)
        assert not errors, (edition, errors)
        page.close()
    page = browser.new_page(viewport={"width":1200,"height":850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto((root / "organization" / "index.html").as_uri())
    page.locator("#title").fill("Fictional training task")
    page.locator("#role").fill("Coordinator")
    page.locator("#due").fill("2027-01-01")
    page.locator("#done").fill("Independent review")
    page.locator("#repeat").select_option("weekly")
    page.locator("#end").fill("2027-01-15")
    page.locator("#preview").click()
    assert "3 task dates" in page.locator("#message").inner_text()
    page.locator("#save").click()
    assert page.locator("#cards article").count() == 3
    page.get_by_role("button", name="Edit draft").first.click()
    page.locator("#status").select_option("Done")
    page.locator("#save").click()
    page.locator("#view").select_option("done")
    assert page.locator("#cards article").count() == 1
    page.locator("#view").select_option("all")
    page.screenshot(path=str(root / "organization.png"), full_page=True)
    assert not errors, errors
    browser.close()
print("Public edition privacy-marker and browser smoke checks passed.")
