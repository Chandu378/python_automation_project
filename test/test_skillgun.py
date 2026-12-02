from selenium import webdriver
import time
from src.pages.skillgunmain import SkillgunMain
from src.pages.newplacementdriveapply import NewPlacementDrive
from src.pages.profileset import ProfileSet 
from src.pages.editeducationdetails import EditEducationDetails
from src.pages.editcontactdetails import EditContactDetails
from src.pages.uploadresume import UploadResume
from src.pages.interviewschedules import InterviewSchedules
from src.pages.applieddrives import AppliedDrives
from src.pages.attendeddrives import AttendDrives
from src.pages.coursematerial import CourseMaterial
from src.pages.mockinterview import MockInterview
from src.pages.scheduledrives import ScheduleDrives
from src.pages.referfrnd import referFriend
from src.pages.modelresume import ModelResume
from src.pages.selfintroduction import SelfIntroduction
driver = webdriver.Chrome()
def test_login():
    driver.get('https://skillgun.com/StudentLogin.aspx')
    s = SkillgunMain(driver)
    time.sleep(3)
    s.enter_mobile('9380011690')
    time.sleep(2)
    s.enter_email('chandanabollini@gmail.com')
    time.sleep(2)
    s.enter_pwd('11Chandana$$')
    time.sleep(3)
    s.click_cb()
    time.sleep(10)
    s.click_lg()
    time.sleep(2)
    assert 'Home' in driver.current_url
def test_new_placement():
    n = NewPlacementDrive(driver)
    time.sleep(3)
    n.click_np()
    time.sleep(5)
    assert 'NewPlacementDrive' in driver.current_url
    time.sleep(5)
    driver.back()
    time.sleep(3)
    
# def test_home():
#     h = GoHome(driver)
#     time.sleep(3)
#     h.click_gohome()
#     time.sleep(3)
#     assert 'Home' in driver.current_url
def test_pro_set():
    p = ProfileSet(driver)
    p.pro_set()
    time.sleep(6) 
    assert 'ProfileSetting' in driver.current_url
    # time.sleep(3)
def test_editeducation():
    e = EditEducationDetails(driver)
    e.edit_education()
    time.sleep(5)
    assert 'EducationDetails' in driver.current_url
    # time.sleep(4)
    driver.back()
def test_editcontact():
    c = EditContactDetails(driver)
    c.edit_contact()
    time.sleep(5)
    c.whats_no()
    time.sleep(2)
    c.save1()
    time.sleep(2)
    c.display()
    time.sleep(2)
    assert 'EditContactDetails' in driver.current_url
    driver.back()
    driver.back()
def test_uploadresume():
    u = UploadResume(driver)
    u.upload_resume1()
    time.sleep(5)
    u.browse_resume()
    time.sleep(10)
    u.upload1()
    time.sleep(6)
    assert 'UploadResume' in driver.current_url
    time.sleep(5)
    u.go_home()
    time.sleep(5)
def test_intersche():
    i = InterviewSchedules(driver)
    i.click_IS()
    time.sleep(4)
    assert 'Interviews' in driver.current_url
    time.sleep(3)
    i.gotohome()
    time.sleep(3)
def test_Apply():
    a = AppliedDrives(driver)
    a.click_Ap()
    time.sleep(5)
    assert 'AppliedDrives' in driver.current_url
    time.sleep(4)
    a.click_home()
    time.sleep(3)
def test_attend():
    d = AttendDrives(driver)
    d.click_Ad()
    time.sleep(5)
    assert 'AttendedDriveDetails' in driver.current_url
    time.sleep(10)
    d.clickhome1()
    time.sleep(3)
def test_course():
    m = CourseMaterial(driver)
    m.click_CS()
    time.sleep(5)
    assert 'CourseMaterial' in driver.current_url
    driver.back()
    time.sleep(5)
def test_MI():
    v = MockInterview(driver)
    v.click_mock()
    time.sleep(5)
    assert 'MockInterviewTips' in driver.current_url
    driver.back()
    time.sleep(5)
def test_schedule():
    l = ScheduleDrives(driver)
    l.click_sd()
    time.sleep(5)
    assert 'ScheduledDriveTests' in driver.current_url
    driver.back()
    time.sleep(4)
def test_refer():
    r = referFriend(driver)
    r.click_rf()
    time.sleep(5)
    assert 'AddReference' in driver.current_url
    driver.back()
    time.sleep(3)
def test_modelres():
    m1 = ModelResume(driver)
    m1.click_mr()
    time.sleep(5)
    assert 'ModelResumes' in driver.current_url
    m1.clickhome3()
    time.sleep(4)
def test_selfintro():
    m2 = SelfIntroduction(driver)
    m2.click_si()
    time.sleep(5)
    assert 'SelfIntroduction' in driver.current_url
    m2.clickhome4()
    time.sleep(4)