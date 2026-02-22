from open_site import open_site
from login import login
from fetch_bill import fetch_due_bill
from pay_bill import pay_bill
from verify import verify_payment_success
import time

playwright, browser, page = open_site()
login(page)

bill = fetch_due_bill(page)
print("🧪 Bill before payment:", bill)

pay_bill(page)

success = verify_payment_success(page)
print("🧪 Verification result:", success)

time.sleep(5)

browser.close()
playwright.stop()
