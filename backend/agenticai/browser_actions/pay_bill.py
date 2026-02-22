import time

def pay_bill(page):
    """
    Proceeds with bill payment until confirmation.
    Waits for human confirmation in browser before completing.
    """

    print("💳 Proceeding to payment...")

    # Click Pay Now on Bill Details page
    page.wait_for_selector("#payNowBtn", timeout=10000)
    page.click("#payNowBtn")

    # Wait for Payment page
    page.wait_for_selector("#payment.active", timeout=10000)
    time.sleep(1)

    print("✍️ Filling payment details...")

    # Fill payment details
    page.select_option("#payMethod", "UPI")
    time.sleep(0.5)

    page.fill("#bankName", "State Bank of India")
    time.sleep(0.5)

    page.fill("#accountNumber", "1234567890")
    time.sleep(0.5)

    page.fill("#ifscCode", "SBIN0001234")
    time.sleep(0.5)

    # Click Pay Now (go to confirmation page)
    page.click("section#payment button.action")

    # Wait for confirmation page
    page.wait_for_selector("#confirm.active", timeout=10000)
    print("🛑 Reached confirmation page — waiting for human action")

    # Human clicks Confirm Payment in browser
    page.wait_for_selector("#successScreen", timeout=0)

    print("✅ Payment confirmed by human")
