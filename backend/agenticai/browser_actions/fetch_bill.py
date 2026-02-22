import time

def fetch_due_bill(page):
    """
    Navigates to Pay Bill section,
    selects the DUE bill,
    opens Bill Details,
    and returns bill information.
    """

    print("📄 Navigating to Pay Bill section...")

    page.click("nav button:has-text('Pay Bill')")
    page.wait_for_selector(".bill-card", timeout=10000)
    time.sleep(1)

    print("📌 Selecting DUE bill...")

    due_bill = page.locator(".bill-card:has(.bill-status.DUE)").first
    due_bill.click()

    page.wait_for_selector("#billDetails.active", timeout=10000)
    time.sleep(1)

    # Extract bill details
    month = page.inner_text("#billMonth")
    amount = page.inner_text("#billAmount")
    status = page.inner_text("#billStatus")

    print(f"✅ Bill fetched → Month: {month}, Amount: {amount}, Status: {status}")

    return {
        "month": month,
        "amount": amount,
        "status": status
    }
