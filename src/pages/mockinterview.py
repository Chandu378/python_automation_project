from selenium.webdriver.common.by import By 
from seleniumpagefactory.Pagefactory import PageFactory 
class MockInterview(PageFactory):
    def __init__(self,driver):
        self.driver = driver       # we are initializing the driver
    locators = {
        'mock_inter' : (By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div/div/div/div[5]/div[4]/a'),
       
    }
    def click_mock(self):
        self.mock_inter.click()
    