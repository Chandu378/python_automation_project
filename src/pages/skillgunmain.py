from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class SkillgunMain(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'mobile' : (By.XPATH,'//*[@id="ContentPlaceHolder1_tbPhoneNumber"]'),
        'email' : (By.XPATH,'//*[@id="ContentPlaceHolder1_tbEmail"]'),
        'pwd'  : (By.XPATH,'//*[@id="ContentPlaceHolder1_tbPassword"]'),
        'cb' : (By.XPATH,'//*[@id="ckbkPolicyAgreement"]'),
        'lg' : (By.XPATH,'//*[@id="ContentPlaceHolder1_btnLogin"]')
    }
    def enter_mobile(self,mobile):
        self.mobile.send_keys(mobile)

    def enter_email(self,email):
        self.email.send_keys(email)
    
    def enter_pwd(self,pwd):
        self.pwd.send_keys(pwd)

    def click_cb(self):
        self.cb.click()
    
    def click_lg(self):
        self.lg.click()
