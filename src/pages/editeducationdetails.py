from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class EditEducationDetails(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'editeducation' : (By.ID,'ContentPlaceHolder1_hlEditEducational')
    }
    def edit_education(self):
        self.editeducation.click()