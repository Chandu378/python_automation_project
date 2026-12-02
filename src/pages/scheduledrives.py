from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class ScheduleDrives(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'sche_drive' : (By.XPATH, '//*[@id="ContentPlaceHolder1_a3"]'),
        
    }
    def click_sd(self):
        self.sche_drive.click()
