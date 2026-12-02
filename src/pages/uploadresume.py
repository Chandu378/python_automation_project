
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory

class UploadResume(PageFactory):

    def __init__(self, driver):
        self.driver = driver

    locators = {
        'upload_resume': (By.ID, 'ContentPlaceHolder1_hlUploadResume'),
        'browseresume': (By.ID, 'ContentPlaceHolder1_btnBrowse'),
        'uploadbutton': (By.ID, 'ContentPlaceHolder1_btnUpload'),
        'goto_home' :(By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div/div/div[2]/div[2]/a')
    }

    def upload_resume1(self):
        self.upload_resume.click()

    def browse_resume(self):
        self.browseresume.click()

    def upload1(self):
        self.uploadbutton.click()

    def go_home(self):
        self.goto_home.click()
