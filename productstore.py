from playwright.sync_api import sync_playwright

with sync_playwright() as p:
 browser = p.chromium.launch(headless=False)
 page =browser.new_page()
 page.goto("https://www.demoblaze.com/")
 page.locator('//a[@id="login2"]').click()
 page.locator('//input[@id="loginusername"]').fill("Vasundhara")
 page.locator('//input[@id="loginpassword"]').fill("Password@123")
 #page.locator('//button[@onclick="logIn()"]').click()
 page.locator('//button[text()="Log in"]').click()
 #//button[text()="Log in"] --we can use this as well
 page.locator('//a[text()="Samsung galaxy s6"]').click()
 page.locator('//a[@onclick="addToCart(1)"]').click()

 page.wait_for_timeout(5000)