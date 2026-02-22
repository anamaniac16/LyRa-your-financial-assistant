from open_site import open_site
from login import login
import time

playwright, browser, page = open_site()

login(page)

print("🧪 Login test completed")

time.sleep(5)

browser.close()
playwright.stop()
