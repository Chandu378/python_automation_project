from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class AttendDrives(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'attend' : (By.ID, 'ContentPlaceHolder1_ahrefattenddrive'),
        'home'       : (By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[4]/a')
    }
    def click_Ad(self):
        self.attend.click()
    def clickhome1(self):
        self.home.click()