from playwright.sync_api import sync_playwright
import os
import time

# -----------------------------
# Resolve local HTML file path
# -----------------------------
HTML_PATH = os.path.abspath("electricity.html")
FILE_URL = f"file:///{HTML_PATH.replace(os.sep, '/')}"

print("Opening:", FILE_URL)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=1000)
    page = browser.new_page()

    # -----------------------------
    # Open portal
    # -----------------------------
    page.goto(FILE_URL)
    page.wait_for_selector("#loginBtn", timeout=10000)
    print("✅ Login page loaded")

    # -----------------------------
    # Login (visible typing)
    # -----------------------------
    page.fill("section#login input[placeholder='Username']", "demo_user")
    page.fill("section#login input[placeholder='Password']", "demo_pass")
    page.click("#loginBtn")

    # Wait for dashboard header
    page.wait_for_selector("header", timeout=10000)
    print("✅ Logged in successfully")
    time.sleep(1)
    # -----------------------------
    # Navigate to Pay Bill
    # -----------------------------
    page.click("nav button:has-text('Pay Bill')")
    page.wait_for_selector(".bill-card", timeout=10000)
    print("✅ Pay Bill section opened")
    time.sleep(1)
    # -----------------------------
    # Select last month's DUE bill
    # -----------------------------
    due_bill = page.locator(".bill-card:has(.bill-status.DUE)").first
    due_bill.click()
    page.wait_for_selector("#billDetails.active", timeout=10000)
    print("✅ DUE bill selected")
    time.sleep(1)
    # -----------------------------
    # Click Pay Now on Bill Details
    # -----------------------------
    page.wait_for_selector("#payNowBtn", timeout=5000)
    page.click("#payNowBtn")
    page.wait_for_selector("#payment.active", timeout=10000)
    print("✅ Payment page opened")
    time.sleep(1)
    # -----------------------------
    # Fill payment details
    # -----------------------------
    page.select_option("#payMethod", "UPI")
    page.fill("#bankName", "State Bank of India")
    page.fill("#accountNumber", "1234567890")
    page.fill("#ifscCode", "SBIN0001234")

    # Click Pay Now (goToConfirm)
    page.click("section#payment button.action")
    page.wait_for_selector("#confirm.active", timeout=10000)
    print(" Reached confirmation page — pausing")

    # -----------------------------
    # MANUAL PAUSE (Safety)
    # -----------------------------
    print("🛑 Reached confirmation page — waiting for human confirmation in browser")

    # Human clicks "Confirm Payment" in the browser
    page.wait_for_selector("#successScreen", timeout=0)

    print("✅ Payment confirmed by human")
    time.sleep(2)

    # -----------------------------
    # Confirm Payment
    # -----------------------------
    
    page.wait_for_selector("#successScreen", timeout=10000)
    print("✅ Payment Successful")

    # -----------------------------
    # Hold success screen briefly
    # -----------------------------
    time.sleep(3)

    browser.close()
    print("🧹 Browser closed cleanly")
