from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class SelfIntroduction(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'self_intro1' : (By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[6]/div[2]/a'),
        'home4' : (By.XPATH, '//*[@id="home"]')
       
    }
    def click_si(self):
        self.self_intro1.click()
    def clickhome4(self):
        self.home4.click()