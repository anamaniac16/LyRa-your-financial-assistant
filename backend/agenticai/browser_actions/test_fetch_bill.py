from open_site import open_site
from login import login
from fetch_bill import fetch_due_bill
import time

playwright, browser, page = open_site()
login(page)

bill = fetch_due_bill(page)

print("🧪 Bill data returned:", bill)

time.sleep(5)

browser.close()
playwright.stop()
