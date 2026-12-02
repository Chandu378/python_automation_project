from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class AppliedDrives(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'apply'       : (By.ID, 'ContentPlaceHolder1_ahrefapplieddrive'),
        'home'       : (By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div/div/div[1]/fieldset/div[2]/a')
    }
    def click_Ap(self):
        self.apply.click()
    def click_home(self):
        self.home.click()
        
         # //*[@id="ContentPlaceHolder1_ahrefapplieddrive"]