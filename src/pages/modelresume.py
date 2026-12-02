from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class ModelResume(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'model_resume1' : (By.XPATH, '//*[@id="ContentPlaceHolder1_a2"]'),
        'home3' : (By.XPATH, '//*[@id="home"]')
       
    }
    def click_mr(self):
        self.model_resume1.click()
    def clickhome3(self):
        self.home3.click()