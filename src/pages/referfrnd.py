from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class referFriend(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'refer_frnd1' : (By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[3]/div[1]/a'),
        
    }
    def click_rf(self):
        self.refer_frnd1.click()