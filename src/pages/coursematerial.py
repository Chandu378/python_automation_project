from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class CourseMaterial(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'cour_mat' : (By.XPATH, '//*[@id="a1"]'),
        
    }
    def click_CS(self):
        self.cour_mat.click()
   