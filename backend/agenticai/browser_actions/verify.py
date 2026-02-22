from playwright.sync_api import TimeoutError

def verify_payment_success(page):
    """
    Verifies whether the payment was successful
    by checking the success screen.
    """

    print("🔍 Verifying payment status...")

    try:
        # Wait for visible success confirmation text (up to 10s)
        page.wait_for_selector(
            "text=Payment Successful",
            timeout=10000,
            state="visible"
        )
        print("🎉 PAYMENT_COMPLETED")
        print("✅ Payment verification successful")
        return True


    except TimeoutError:
        print("❌ Payment verification failed (success confirmation not found)")
        return False

    except Exception as e:
        print(f"❌ Payment verification error: {e}")
        return False
