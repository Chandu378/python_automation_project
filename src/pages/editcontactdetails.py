from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class EditContactDetails(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'editcontact' : (By.ID,'ContentPlaceHolder1_hlEditContact'),
        'whatsno' : (By.XPATH,'//*[@id="ContentPlaceHolder1_RadioButtonList1_0"]'),
        'save' : (By.XPATH,'//*[@id="ContentPlaceHolder1_btnSubmit"]'),
        'text' :(By.XPATH,'//*[@id="ContentPlaceHolder1_pmsg"]')
    }
    def edit_contact(self):
        self.editcontact.click()
    def whats_no(self):
        self.whatsno.click()
    def save1(self):
        self.save.click()
    def display(self):
        self.text.click()