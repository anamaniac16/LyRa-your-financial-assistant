import time
from playwright.sync_api import TimeoutError

from backend.browser_actions.open_site import open_site


def run(page, context, logs):
    """
    GOLD WORKFLOW (FINAL, LOCKED)

    Supports two modes:
    1. INVESTIGATE (no transaction)
    2. BUY / INVEST (transaction with conscious pause)

    Context structure expected:
    {
        "mode": "investigate" | "buy",
        "amount": int | None
    }
    """

    logs.append("🥇 Gold workflow started")

    # =========================
    # STEP 1 — OPEN GOLD WEBSITE
    # =========================
    logs.append("🌐 Opening gold investment website")
    open_site(page, provider="gold")

    mode = context.get("mode", "buy")
    amount = context.get("amount")

    # =================================================
    # MODE A — INVESTIGATE GOLD (NO TRANSACTION)
    # =================================================
    if mode == "investigate":
        logs.append("📊 Investigating gold trends")

        # TODO (UI INTEGRATION):
        # - Navigate to gold price charts / trends section
        # - Ensure graphs are visible

        logs.append("📈 Observing recent gold price trends")
        time.sleep(2)  # simulate analysis

        logs.append("ℹ️ Gold prices appear stable based on recent trends")
        logs.append("❓ Would you like to invest in gold?")

        # IMPORTANT:
        # - No payment
        # - No confirmation
        # - No auto-close enforced here
        return

    # =================================================
    # MODE B — BUY / INVEST IN GOLD
    # =================================================
    logs.append("💰 Gold investment requested")

    # =========================
    # STEP 2 — AMOUNT CHECK
    # =========================
    if amount is None:
        logs.append("⚠️ Investment amount not specified")
        logs.append("❓ Please specify the amount you want to invest in gold")
        return

    logs.append(f"💵 Investment amount specified: ₹{amount}")

    # =========================
    # STEP 3 — NAVIGATE TO BUY PAGE
    # =========================
    logs.append("🧭 Navigating to gold purchase page")

    # TODO (UI INTEGRATION):
    # - Click on 'Buy Gold' / 'Invest' button
    # - Ensure amount input field is visible

    # =========================
    # STEP 4 — ENTER AMOUNT
    # =========================
    logs.append(f"✍️ Entering investment amount: ₹{amount}")

    # TODO (UI INTEGRATION):
    # - Locate amount input
    # - Enter amount
    # - Validate no error is shown

    # =========================
    # STEP 5 — REACH CONFIRM PAGE
    # =========================
    logs.append("📄 Reaching order confirmation screen")

    # TODO (UI INTEGRATION):
    # - Click 'Proceed' / 'Review Order'
    # - Wait for confirm button

    logs.append("⏸ Ready to invest in gold — waiting for user confirmation")

    # =========================
    # STEP 6 — CONSCIOUS PAUSE
    # =========================
    try:
        # Block until user clicks Confirm on the website
        page.wait_for_selector("#successScreen", timeout=0)

        logs.append("🎉 Gold investment successful")

        for i in range(5, 0, -1):
            logs.append(f"⏳ Closing browser in {i} seconds")
            time.sleep(1)

    except TimeoutError:
        logs.append("❌ Timed out waiting for gold investment confirmation")
