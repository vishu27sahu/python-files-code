from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page =browser.new_page()
    page.goto("https://www.tranktechnologies.com/")

    Vertical=page.locator('(//li[@class="drop_down"])[1]')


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

    # for index,locator in enumerate(Trading_list,start=1):
    #     page.wait_for_timeout(2000)
    #     Vertical.hover()
    #     page.wait_for_timeout(2000)
    #     Trading.hover()
    #     page.wait_for_timeout(2000)
    #     #Print before clicking to know what the script is attempting
    #     print(f"[{index}/{len(Trading_list)}] Clicking locator: {locator}")
    #     locator.click()
    #     page.wait_for_timeout(2000)
    #     print(f"Successfully loaded page for locator {index}. Navigating back...")
    #     page.go_back()
    # print("All pages processed successfully!")

    print(" Trading is displayed succesffully",{len(Trading_list)})
    print("Sub Elements locators verticals_trading")
    
    #retails
    ecom_web_dev=page.locator('eCommerce Website Development')
    ecom_app_dev=page.locator('(//a[text()="eCommerce App Development"])[1]')
    retails_list=[ecom_app_dev,ecom_web_dev]

    # for i in retails_list:
    #     Vertical.hover()
    #     #page.wait_for_selector('//li[@data-id="retailEcommerce"]').hover()
    #     Retails_cmrce.hover()
    #     i.click()
    #     page.wait_for_timeout(2000)
    #     page.go_back()
    # print(" retails is displayed succesffully",{len(retails_list)})

    #Healthcare
    Diet=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
    health_tracking=page.locator('(//a[text()="Health tracking App"])[1]')

    health_care_list=[Diet,health_tracking]
    # for i in health_care_list:
    #     Vertical.hover()
    #     healthcare.hover()
    #     i.click()
    #     page.wait_for_timeout(2000)

    print(" retails is displayed succesffully",{len(health_care_list)})

    #fintech
    pos_software=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
    crypto=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company-in-india"])[1]')

    fintech_list=[pos_software,crypto]
    # for i in fintech_list:
    #     Vertical.hover()
    #     fin_tech.hover()
    #     i.click()
    #     page.wait_for_timeout(2000)
    #     page.go_back()

    # print("fintech is displayed succesffully",{len(fintech_list)})

    #technologies 

    technologies=page.locator('//li[@class="drop_down"]//a[text()="Technologies"]')

    # #technologies list

    ecommerce_dev=page.locator('//li[@data-id="ecomm"]')
    mobile_app=page.locator('//li[@data-id="mobileApp"]')
    artificial_int=page.locator('//li[@data-id="aipage"]')

    #ecommerce-options
    magent0_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
    codeigniter_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
    big_comm=page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
    cs_cart=page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
    open_cart=page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
    word_press=page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
    shopify_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
    Node_Js=page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')

    ecommerce_list=[magent0_dev,codeigniter_dev,big_comm,cs_cart,open_cart,word_press,shopify_dev,Node_Js]

    #  for i in ecommerce_list:
    #   technologies.hover()
    #   ecommerce_dev.hover()
    #   i.click()
    #   page.wait_for_timeout(2000)
    #   page.go_back

    #  print("ecommerce is displayed succesffully",{len(ecommerce_list)})

    #mobile App developement
    react_native=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
    enterprise_mobile=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
    xamarin_App=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
    kotlin_mobile=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
    flutter_mobile=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
    ionic_app=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')

    #  mobile_app_list=[react_native,enterprise_mobile,xamarin_App,kotlin_mobile,flutter_mobile,ionic_app]
    #  for i in mobile_app_list:
    #   technologies.hover()
    #   mobile_app.hover()
    #   i.click()
    #   page.wait_for_timeout(2000)
    #   page.go_back

    #  print("mobile_app_list is clicked succesffully",{len(mobile_app_list)})




    #  blog=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]').click()
    #  print("blog is clicked succesffully")

    #   #blog
    #  app_dev=page.locator('//a[@href="/blog/category/app-development/"]').click()
    #  page.wait_for_timeout(2000)
    #  page.go_back()
    #  page.wait_for_timeout(2000)
    #  print("appdev is clicked succesffully")

    #  web_Dev=page.locator('//a[@href="/blog/category/web-development/"]').click()
    #  page.wait_for_timeout(2000)
    #  page.go_back()
    #  page.wait_for_timeout(2000)
    #  print("webdev is clicked succesffully")

    #  soft_dev=page.locator('//a[@href="/blog/category/software-development/"]').click()
    #  page.wait_for_timeout(2000)
    #  page.go_back()
    #  page.wait_for_timeout(2000)
    #  print("software dev is clicked succesffully")

    #  digital_m=page.locator('//a[@href="/blog/category/digital-marketing/"]').click()
    #  page.wait_for_timeout(2000)
    #  page.go_back()
    #  page.wait_for_timeout(2000)
    #  print("digital is clicked succesffully")

    #  email_m=page.locator('//a[@href="/blog/category/email-marketing/"]').click()
    #  page.wait_for_timeout(2000)
    #  page.go_back()
    #  page.wait_for_timeout(2000)
    #  print("email is clicked succesffully")

    #  Ai=page.locator('//a[@href="/blog/category/artificial-intelligence/"]').click()
    #  page.wait_for_timeout(2000)
    #  page.go_back()
    #  page.wait_for_timeout(2000)
    #  print("AI is clicked succesffully")


    #  ui_ux=page.locator('//a[@href="/blog/category/ui-ux-design/"]').click()
    #  page.wait_for_timeout(2000)
    #  page.go_back()
    #  page.wait_for_timeout(2000)
    #  print("UI/UX is clicked succesffully")

    blog=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]')
    app_dev=page.locator('//a[@href="/blog/category/app-development/"]')
    web_Dev=page.locator('//a[@href="/blog/category/web-development/"]')
    soft_dev=page.locator('//a[@href="/blog/category/software-development/"]')
    digital_m=page.locator('//a[@href="/blog/category/digital-marketing/"]')
    email_m=page.locator('//a[@href="/blog/category/email-marketing/"]')
    Ai=page.locator('//a[@href="/blog/category/artificial-intelligence/"]')


    blog_list=[app_dev,web_Dev,soft_dev,email_m,Ai]
    blog.click()
    for i in blog_list:
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()
    print("blog_list is clicked succesffully")

    about_us=page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]').click()
    print("about_us is clicked succesffully")

    contact_us=page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]').click()
    print("contact_us is clicked succesffully")

    your_name=page.locator('(//input[@placeholder="Your Name"])[2]').fill("Vasundhara")
    page.wait_for_timeout(1000)
    print("Name is entered")

    your_email=page.locator('//input[@class="form-control email-input"]').fill("Vasundhara@gmal.com")
    page.wait_for_timeout(1000)
    print("Email is entered")

    your_company=page.locator('(//input[@placeholder="Your Company"])[2]').fill('Zensar')
    page.wait_for_timeout(1000)
    print("company is entered")

    choose_service=page.locator('(//select[@class="form-control"])[2]').select_option("App Development")
    page.wait_for_timeout(1000)
    print("chosse service is clicked")

    your_phone=page.locator('(//input[@placeholder="Your Phone"])[2]').fill("9588439463")
    page.wait_for_timeout(1000)
    print("your_phone is entered")

    text_area=page.locator('(//textarea[@placeholder="Message"])[2]').fill("Heelo vasundhara")
    page.wait_for_timeout(1000)
    print("text_area is filled")

    ##FOOTER
##WEB_DEVLOPMENT
    CMS=page.locator("//a[text()='CMS Website Development']")
    CWD=page.locator("//a[text()='Custom Web Portal Development']")
    WEB_LIST=[CMS,CWD]
    for i in WEB_LIST:
        i.click()
        page.wait_for_timeout(2000)
        print("length of list",{len(WEB_LIST)})
        page.go_back()

    ECOMD=page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[1]').click()
    WEDD=page.locator("//a[text()='Website Development']").click()
    page.wait_for_timeout(2000)
    page.go_back()

##UI/UX DESIGN
    MAD=page.locator("//a[text()='Mobile App Design']")
    RWD=page.locator("//a[text()='Responsive Web Design']")
    BID=page.locator("//a[text()='Brand Identity Design']")
    UI_LIST=[MAD,RWD,BID]
    for i in UI_LIST:
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

##APP DEVELOPMENT
    IOS=page.locator("//a[text()='iOS App Development']")
    HMD=page.locator("//a[text()='Hybrid Mobile App Development']")
    CAD=page.locator("//a[text()='Cross-Platform App Development']")
    PWD=page.locator("//a[text()='Progressive Web App Development']")
    APP_LIST=[IOS,HMD,CAD,PWD]
    for i in APP_LIST:
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

    AD=page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[2]').click()
    page.wait_for_timeout(2000)
    APD=page.locator("(//a[text()='Android App Development'])[1]")
    AD=page.locator("(//a[text()='App Development'])[2]")
    AD_LIST=[APD,AD]
    for i in AD_LIST:
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()
 
##GRAPHICS DESIGNING
    LD=page.locator("//a[text()='Logo Design']")
    BD=page.locator("//a[text()='Banner Design']")
    PD=page.locator("//a[text()='Packaging Design']")
    BCD=page.locator("//a[text()='Business cards Design']")
    GP_LIST=[LD,BD,PD,BCD]
    for i in GP_LIST:
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()