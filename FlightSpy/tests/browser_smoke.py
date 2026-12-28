"""Optional UI smoke test. Start node dev.mjs first. Requires Python Playwright and Chromium.
This is not a runtime dependency. Set CHROMIUM_PATH if needed.
"""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None, headless=True)
    page = browser.new_page(viewport={'width':390,'height':844}, device_scale_factor=1, is_mobile=True, has_touch=True)
    errors=[]
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(os.environ.get('FLIGHTSPY_URL','http://localhost:8787')+'/?demo=1')
    page.locator('#from').fill('ישראל')
    page.locator('#fromList button').first.click()
    page.locator('#to').fill('לונדון')
    page.locator('#toList button').first.click()
    page.locator('#more').click()
    page.locator('[data-time=evening]').click()
    page.locator('#searchBtn').click()
    page.locator('[data-flight]').first.wait_for()
    assert page.locator('[data-flight]').count()==2
    page.locator('#carrierFilter').select_option('BA')
    assert page.locator('[data-flight]').count()==1
    page.locator('[data-flight]').first.click()
    page.locator('#saveFlight').wait_for()
    page.locator('#refreshFlight').wait_for()
    page.locator('#saveFlight').click()
    page.locator('#savedName').fill('בדיקת מעקב')
    page.locator('#confirmSave').click()
    page.locator('#homeBtn').click()
    assert page.locator('[data-saved]').count()==1
    page.locator('[data-saved]').first.click()
    page.locator('#saveFlight').wait_for()
    assert 'BA9001' in page.locator('.detail-head').inner_text()
    assert not page.evaluate('document.documentElement.scrollWidth > innerWidth')
    page.locator('#weatherBtn').click()
    page.wait_for_function("document.querySelector('#weatherText').textContent.includes('16')")
    page.locator('#themeBtn').click()
    page.locator('#homeBtn').click()
    page.locator('[data-mode=number]').click()
    page.locator('#flightNumber').fill('ba 9001')
    page.locator('#searchBtn').click()
    page.locator('[data-flight]').first.wait_for()
    assert page.locator('[data-flight]').count()==1
    assert not errors, errors
    print('PASS: mobile search, filters, details, save, reopen, weather, theme, direct lookup; no JS errors')
    browser.close()
