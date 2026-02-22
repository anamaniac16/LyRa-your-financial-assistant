from playwright.sync_api import sync_playwright


def open_site(token: str):
    """
    Opens the electricity bill portal in a visible Chromium browser
    and returns (playwright, browser, page).

    Caller is responsible for closing the browser.
    """

    # IMPORTANT:
    # Serve electricity.html via live-server / HTTP
    ELECTRICITY_URL = "http://127.0.0.1:5500/backend/dummy_sites/electricity.html"

    print(f"🌐 Opening electricity portal: {ELECTRICITY_URL}")

    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(
        headless=False,
        slow_mo=1500
    )
    page = browser.new_page()

    page.goto(ELECTRICITY_URL)
    page.wait_for_selector("#loginBtn", timeout=10000)

    # Inject agent token for confirmation handshake
    page.evaluate(f"window.AGENT_TOKEN = '{token}'")

    # Make sure browser is visible to judges
    page.bring_to_front()

    print("✅ Electricity portal loaded (login page visible)")

    return playwright, browser, page
