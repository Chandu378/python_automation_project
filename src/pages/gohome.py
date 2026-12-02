from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class GoHome(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'home' : (By.LINK_TEXT,"Go to Home")
    }
    def click_gohome(self):
        self.home.click()