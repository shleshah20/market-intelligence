from src.collectors.browser import create_driver

driver = create_driver()

driver.get("https://example.com")

print(driver.title)

driver.quit()