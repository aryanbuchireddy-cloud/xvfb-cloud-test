from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path="/usr/bin/chromium",
        headless=False
    )

    page = browser.new_page()
    page.set_content("<h1>Xvfb browser test successful</h1>")
    assert page.locator("h1").inner_text() == \
        "Xvfb browser test successful"

    page.set_content('<button onclick="this.innerText=\'PASS\'">Test</button>')
    page.locator("button").click()
    assert page.locator("button").inner_text() == "PASS"
    print("PASS: Browser interaction successful.")
    print("PASS: Graphical Chromium launched successfully.")
    browser.close()
