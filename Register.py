from playwright.sync_api import sync_playwright

with sync_playwright() as p:
 browser = p.chromium.launch(headless=False)
 page =browser.new_page()
 page.goto("https://demo.automationtesting.in/Register.html")
 page.locator('//input[@placeholder="First Name"]').fill("Vasundhara")
 page.locator('//input[@placeholder="Last Name"]').fill("Chaturvedi")
 page.locator('//textarea[@ng-model="Adress"]').fill("Pune")
 page.locator('//input[@type="email"]').fill("vasundhara21@gmail.com")
 page.locator('//input[@type="tel"]').fill("9588439463")
 page.locator('//input[@value="FeMale"]').click()
 page.locator('//input[@id="checkbox1"]').click()
 
 skills=page.locator('//select[@id="Skills"]')
 skills.select_option("C++")
 year=page.locator('//select[@id="yearbox"]')
 year.select_option("1992")
 month=page.locator('//select[@placeholder="Month"]')
 month.select_option("December")
 date=page.locator('//select[@id="daybox"]')
 date.select_option("27")

 #multiselect dropdown
 #get the locator first and then collect the elements  and pass through list
 page.locator('//div[@id="msdd"]').click()

 Arabic=page.locator('//a[text()="Arabic"]')
 Catlan=page.locator('//a[text()="Catalan"]')
 Danish=page.locator('//a[text()="Danish"]')
 Dutch=page.locator('//a[text()="Dutch"]')
 
 list=[Arabic,Catlan,Danish,Dutch] #multiselect dropdown
 for i in list:
  i.click()
 page.locator('//label[text()="Skills"]').click()

 page.locator('//span[@role="combobox"]').click() #customizable dropdown
 page.locator('//input[@type="search"]').fill("India")
 page.locator('//input[@type="search"]').press("Enter")

#uploading the files
 file_upload=page.locator('//input[@id="imagesrc"]')
 file_upload.set_input_files("D://playwright.txt")
 page.wait_for_timeout(5000)




