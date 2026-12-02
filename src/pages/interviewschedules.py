from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class InterviewSchedules(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'inter_sche' : (By.XPATH, '//*[@id="ContentPlaceHolder1_ahrefInterview"]'),
        'home'       : (By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[2]/fieldset/div[4]/a')
    }
    def click_IS(self):
        self.inter_sche.click()
    def gotohome(self):
        self.home.click()