from playwright.sync_api import sync_playwright
from pathlib import Path

src = Path(__file__).with_name('eh3-2d-site-plan.html').resolve()
out = src.with_name('eh3-2d-site-plan.png')
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', headless=True)
    page = browser.new_page(viewport={'width': 1600, 'height': 1100}, device_scale_factor=2)
    page.goto(src.as_uri(), wait_until='networkidle')
    page.locator('main').screenshot(path=str(out))
    browser.close()
print(out)
