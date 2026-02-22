from browser import start_browser
from open_site import open_site
from fetch_bill import fetch_bill
from pay_bill import pay_bill
from verify import verify_payment

p, browser, page = start_browser()

open_site(page)

amount = fetch_bill(page)
print("Bill Amount:", amount)

input("Press ENTER to confirm payment...")

pay_bill(page)

success = verify_payment(page)
print("Payment Successful:", success)

input("Press ENTER to close browser")


p.stop()

