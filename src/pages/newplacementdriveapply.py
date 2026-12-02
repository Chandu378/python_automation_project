from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class NewPlacementDrive(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'newplacement' : (By.XPATH,'//*[@id="ContentPlaceHolder1_ahrefnewdrive"]')
    }
    def click_np(self):
        self.newplacement.click()