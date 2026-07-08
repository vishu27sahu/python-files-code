from playwright.sync_api import sync_playwright

with sync_playwright() as p:
 browser = p.chromium.launch(headless=False)
 page =browser.new_page()
 page.goto("https://uncodemy.com/")

 CAT=page.locator('//span[@id="categoriesBtn"]')


 FSD=page.locator('//a[text()="Full-Stack-Development"]')
 DS=page.locator('//a[text()="Data Science"]')
 ST=page.locator('(//a[text()="Software Testing"])[1]')
 CT=page.locator('(//a[text()="Cloud Tools"])')
 DM=page.locator('(//a[text()="Digital Marketing"])[1]')
 JTECHP=page.locator('//menuitem[@class="SEt"]/a[text()="Java Technology+"]')
 NS=page.locator('(//a[text()="Network & Security"])')
 PL=page.locator('(//a[text()="Programming Language"])')
 CAD=page.locator('(//a[text()="CAD Training"])')
 GD=page.locator('(//a[text()="Graphic Designing"])[1]')



#  list=[FSD,DS,ST,CT,DM,NS,PL,CT,GD]
#  for i in list:
#   i.hover()
#   page.wait_for_timeout(1000)

#full stack development
 FSD1=page.locator('//a[text()="Full Stack With NodeJs"]')
 PY1=page.locator('//a[text()="Python Full Stack"]')
 JFS1=page.locator('//a[normalize-space(text())="Full Stack With NodeJs"]')
 WD1=page.locator('//a[(text())="Web Designing"]')
 WDEV1=page.locator('//a[normalize-space(text())="Web Development"]')
 FE1=page.locator('//a[normalize-space(text())="Frontend"]')
 ANG1=page.locator('//a[text()="Angular"]')
 REACTJS1=page.locator('//a[text()="ReactJs"]')
 DSA1=page.locator('//a[@href="/course/data-structure-and-algorithm-training-course-in-noida"]')
 MEAN1=page.locator('//a[text()="Mean"]')

 FSD_list=[FSD1,PY1,JFS1,WD1,WDEV1,FE1,ANG1,REACTJS1,DSA1,MEAN1]
 for i in FSD_list:
  CAT.hover()
  FSD.hover()
  i.click()
  page.wait_for_timeout(1000)
  page.go_back()


#data science

 PYTHON1=page.locator('//a[normalize-space(text())="Python"]')
 DAPY1=page.locator('//a[normalize-space(text())="Data Analytics using Python"]')
 MLP1=page.locator('//a[normalize-space(text())="Data Science & Machine Learning using Python"]')
 AIP=page.locator('//a[@href="/course/ai-using-python-training-course-in-noida"][1]')

#  DS_list=[PYTHON1,DAPY1,MLP1,AIP]
#  for j in DS_list:
#   CAT.hover()
#   DS.hover()
#   j.click()
#   page.wait_for_timeout(1000)
#   page.go_back()

#Software testing
 ST1=page.locator('(//a[text()="Software Testing"])[2]')
 MT1=page.locator('//a[text()="Manual Testing"]')
 AT1=page.locator('//a[text()="Automation Testing"]')
 ISTQB1=page.locator('//a[text()="ISTQB Training"]')
 MS1=page.locator('//a[text()="Manual + Selenium"]')

#  ST_list=[ST1,MT1,AT1,ISTQB1,MS1]
#  for k in ST_list:
#   CAT.hover()
#   ST.hover()
#   k.click()
#   page.wait_for_timeout(1000)
#   page.go_back()

#Cloud Tool
 MA1=page.locator('//a[text()="Microsoft Azure"]')
 DEVOP1=page.locator('//a[text()="DevOps"]')
 AWS1=page.locator('//a[text()="Amazon Web Services (AWS)"]')
 CC1=page.locator('//a[text()="Cloud Computing"]')
 SALESF1=page.locator('//a[text()="Salesforce"]')

#  CT_list=[MA1,DEVOP1,AWS1,CC1,SALESF1]
#  for l in CT_list:
#   CAT.hover()
#   CT.hover()
#   l.click()
#   page.wait_for_timeout(1000)
#   page.go_back()
#   print("Cloud tool loaded succesfully",{len(CT_list)})

  #Digitalmarketing
 DM1=page.locator('(//a[@href="/course/digital-marketing-training-course-in-noida"])[1]')
 ADM1=page.locator('(//a[@href="/course/advance-digital-marketing-training-course-in-noida"])[1]')
 SEO1=page.locator('// a[text()="SEO(SearchEngine Optimization)"]')


#  DM_list=[DM1,ADM1,SEO1]
#  for m in DM_list:
#    CAT.hover()
#    DM.hover()
#    m.click()
#    page.wait_for_timeout(1000)
#    page.go_back()
#    print(" Digital Marketing",{len(DM_list)})

   #JavaTechnology+
 JAVA1=page.locator('//menuitem[@label="Test 1"]/a[text()="Java"]')
 JAVBEG1=page.locator('//a[text()="Java ForBeginners"]') # failing here but xpath is correct
 JAVAEXPERT1=page.locator('//a[text()="Java Expert"]')
 SPRINGBOOT1=page.locator('(//a[@href="/course/spring-boot-microservices-security-with-hibernate-training-course-in-noida"])[1]')
   
#  JTech_list=[JAVA1,JAVBEG1,JAVAEXPERT1,SPRINGBOOT1]
#  for n in JTech_list:
#   CAT.hover()
#   JTECHP.hover()
#   n.click()
#  page.wait_for_timeout(2000)
#  page.go_back()
#  print("JavaTechnology+",{len(JTech_list)})

   #Network security
 EH1=page.locator('//menuitem[@label="Test 1"]/a[text()="Ethical Hacking"]')
 CSEC1=page.locator('//menuitem[@label="Test 1"]/a[text()="Cyber Security"]') # failing here with timeout error but xpath is correct
 CCNP1=page.locator('//menuitem[@label="Test 1"]/a[text()="CCNP"])')
 MCSA1=page.locator('//menuitem[@label="Test 1"]/a[text()="MCSA"]')
 VMWARE1=page.locator('//menuitem[@label="Test 1"]/a[text()="Vmware"]')


#  NSEC_list=[EH1,CSEC1,CCNP1,MCSA1,VMWARE1]
#  for n in NSEC_list:
#   CAT.hover()
#   NS.hover()
#   n.click()
#  page.wait_for_timeout(1000)
#  page.go_back()
#  print("Network security",{len(NSEC_list)})


   #Programming language
 CDSA=page.locator('(//a[@href="/course/c-with-data-structure-and-algorithm-training-course-in-noida"])[1]')
 OOPS=page.locator('(//a[@href="/course/cpptraining-training-course-in-noida"])[1]')
 NET=page.locator('(//a[@href="/course/net-4-months-training-course-in-noida"])[1]')
 NETFS=page.locator('(//a[@href="/course/dotnet-full-stack-training-course-in-noida"])[1]')
 RPRO=page.locator('(//a[@href="/course/r-programming-training-course-in-noida"])[1]')

 PLANG1_list=[CDSA,OOPS,NET,NETFS,RPRO]

 for o in PLANG1_list:
    CAT.hover()
    PL.hover()
    o.click()
 page.wait_for_timeout(1000)
 page.go_back()
 print("Programming language",{len(PLANG1_list)})


   #CAD Training

 ACAD=page.locator("//a[normalize-space(text())='AUTOCAD']")
 CNC=page.locator("//a[normalize-space(text())='CNC Programming']")

 CAD_List=[ACAD,CNC]

 for p in CAD_List:
    CAT.hover()
    CAD.hover()
    p.click()
 page.wait_for_timeout(1000)
 page.go_back()
 print("CAD Training",{len(CAD_List)})


   #Graphic design
 GDS=page.locator('(//a[@href="/course/graphic-designing-training-course-in-noida"])[1]')
 UIUXD=page.locator('(//a[@href="/course/uiux-training-course-in-noida"])[1]')

 GD_list=[GDS,UIUXD]
 for q in GD_list:
    CAT.hover()
    GD.hover()
    q.click()
 page.wait_for_timeout(1000)
 page.go_back()
 print("Graphic design",{len(GD_list)})