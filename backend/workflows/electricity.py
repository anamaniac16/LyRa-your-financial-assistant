import time
from playwright.sync_api import TimeoutError

from backend.browser_actions.open_site import open_site
from backend.browser_actions.login import login
from backend.browser_actions.fetch_bill import fetch_bill


def run(page, context, logs):
    logs.append("🔌 Starting Electricity Bill Workflow")

    open_site(page, provider="electricity")
    logs.append("🌐 Opened electricity portal")

    login(page)
    logs.append("🔐 Logged in")

    bill_amount = fetch_bill(page)
    logs.append(f"📄 Bill amount fetched: {bill_amount}")

    page.click("#payBtn")
    page.wait_for_selector("#confirmPay", timeout=5000)

    logs.append("⏸ Waiting for user confirmation on website")

    try:
        page.wait_for_selector("#successScreen", timeout=0)
        logs.append("🎉 Electricity bill paid successfully")

        for i in range(5, 0, -1):
            logs.append(f"⏳ Closing browser in {i} seconds")
            time.sleep(1)

    except TimeoutError:
        logs.append("❌ Timed out waiting for confirmation")
