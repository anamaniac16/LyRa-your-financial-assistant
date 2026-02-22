from open_site import open_site
import time

playwright, browser, page = open_site()

print("🧪 Test running: browser should be open now")

time.sleep(5)

browser.close()
playwright.stop()

print("🧹 Test finished cleanly")