from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  browser = p.chromium.launch(headless=False)
  page =browser.new_page()
  page.goto("https://www.tranktechnologies.com/")

  Vertical=page.locator('(//li[@class="drop_down"])[1]')
  #  Vertical=page.locator('(//li[@class="drop_down"])[1]').click()
  #  page.wait_for_timeout(1000)
  #  print("Vertical clicked successfully")

  Trading=page.locator('//li[@data-id="trading"]')
  Retails_cmrce=page.locator('//li[@data-id="retailEcommerce"]')
  healthcare=page.locator('//li[@data-id="healthcare"]')
  fin_tech=page.locator('//li[@data-id="fintech"]')

  #Trading
  stock_t=page.locator('(//a[text()="Stock Trading"])[1]')
  paper_t=page.locator('(//a[text()="Paper Trading"])[1]')
  cft_t=page.locator('(//a[text()="CFD Trading"])[1]')
  tradig_app=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
  algo_t=page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
  custom_t=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
  web_t=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')

  Trading_list=[stock_t,paper_t,cft_t,tradig_app,algo_t,custom_t,web_t]

  for i in Trading_list:
    Vertical.hover()
    Trading.hover()
    i.click()
    page.wait_for_timeout(2000)
    page.go_back

  print(" Trading is displayed succesffully",{len(Trading_list)})

  #retails

  ecom_web_dev=page.locator('eCommerce Website Development')
  ecom_app_dev=page.locator('(//a[text()="eCommerce App Development"])[1]')

  retails_list=[ecom_web_dev,ecom_app_dev]
  for i in retails_list:
    Vertical.hover()
    Retails_cmrce.hover()
    i.click()
    page.wait_for_timeout(2000)
    page.go_back

  print(" retails is displayed succesffully",{len(retails_list)})

  #Healthcare
  Diet=page.locator('(//a[text()="Diet & Nutritions"])[1]')
  health_tracking=page.locator('(//a[text()="Health tracking App"])[1]')

  health_care_list=[Diet,health_tracking]
  for i in health_care_list:
    Vertical.hover()
    healthcare.hover()
    i.click()
    page.wait_for_timeout(2000)
  print(" retails is displayed succesffully",{len(health_care_list)})

  #fintech
  pos_software=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
  crypto=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company-in-india"])[1]')

  fintech_list=[pos_software,crypto]
  for i in fintech_list:
    Vertical.hover()
    fin_tech.hover()
    i.click()
    page.wait_for_timeout(2000)
    page.go_back

  print("fintech is displayed succesffully",{len(fintech_list)})




  #technologies 

  technologies=page.locator('//li[@class="drop_down"]//a[text()="Technologies"]')

  # #technologies list

  ecommerce_dev=page.locator('//li[@data-id="ecomm"]')
  mobile_app=page.locator('//li[@data-id="mobileApp"]')
  artificial_int=page.locator('//li[@data-id="aipage"]')

  # #ecommerce-options
  # magent0_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
  # codeigniter_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
  # big_comm=page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
  # cs_cart=page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
  # open_cart=page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
  # word_press=page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
  # shopify_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
  # Node_Js=page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')

  # ecommerce_list=[magent0_dev,codeigniter_dev,big_comm,cs_cart,open_cart,word_press,shopify_dev,Node_Js]

  # for i in ecommerce_list:
  #  technologies.hover()
  #  ecommerce_dev.hover()
  #  i.click()
  #  page.wait_for_timeout(2000)
  #  page.go_back


  # print("ecommerce is displayed succesffully",{len(ecommerce_list)})

  #mobile App developement
  react_native=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
  enterprise_mobile=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
  xamarin_App=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
  kotlin_mobile=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
  flutter_mobile=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
  ionic_app=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')

  mobile_app_list=[react_native,enterprise_mobile,xamarin_App,kotlin_mobile,flutter_mobile,ionic_app]
  for i in mobile_app_list:
    technologies.hover()
    mobile_app.hover()
    i.click()
    page.wait_for_timeout(2000)
    page.go_back

  print("mobile_app_list is clicked succesffully",{len(mobile_app_list)})


  about_us=page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]').click()
  print("about_us is clicked succesffully")

  blog=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]').click()
  print("blog is clicked succesffully")

  contact_us=page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]').click()
  print("contact_us is clicked succesffully")