from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class ProfileSet(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'profileset' : (By.XPATH,'//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[4]/div[3]/a')
    }
    def pro_set(self):
        self.profileset.click()