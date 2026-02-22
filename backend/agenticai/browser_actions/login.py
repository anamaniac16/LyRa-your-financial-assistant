import time

def login(page):
    """
    Logs into the electricity portal.
    Assumes page is already on the login screen.
    """

    print("🔐 Logging in...")

    page.fill("section#login input[placeholder='Username']", "demo_user")
    time.sleep(0.5)

    page.fill("section#login input[placeholder='Password']", "demo_pass")
    time.sleep(0.5)

    page.click("#loginBtn")

    # Wait for dashboard header to confirm login
    page.wait_for_selector("header", timeout=10000)

    print("✅ Login successful")
