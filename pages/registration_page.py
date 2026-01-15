from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import time


class RegistrationPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # -----------------------------
    # BASIC DETAILS
    # -----------------------------
    def enter_first_name(self, fname):
        element = self.wait.until(
            EC.presence_of_element_located((By.ID, "firstName"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        element.clear()
        element.send_keys(fname)

    def enter_last_name(self, lname):
        element = self.wait.until(
            EC.presence_of_element_located((By.ID, "lastName"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        element.clear()
        element.send_keys(lname)

    def enter_email(self, email):
        element = self.wait.until(
            EC.presence_of_element_located((By.ID, "userEmail"))
        )
        element.clear()
        element.send_keys(email)

    # -----------------------------
    # GENDER
    # -----------------------------
    def select_gender(self):
        male = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//label[text()='Male']"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", male)
        self.driver.execute_script("arguments[0].click();", male)

    # -----------------------------
    # MOBILE
    # -----------------------------
    def enter_mobile(self, mobile):
        element = self.wait.until(
            EC.presence_of_element_located((By.ID, "userNumber"))
        )
        element.clear()
        element.send_keys(mobile)

    # -----------------------------
    # DATE OF BIRTH
    # -----------------------------
    def select_dob(self):
        dob = self.wait.until(
            EC.presence_of_element_located((By.ID, "dateOfBirthInput"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", dob)
        dob.click()

        month = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "react-datepicker__month-select"))
        )
        month.send_keys("January")

        year = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "react-datepicker__year-select"))
        )
        year.send_keys("2002")

        day = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'react-datepicker__day--014')]"))
        )
        day.click()

    # -----------------------------
    # SUBJECTS
    # -----------------------------
    def enter_subject(self):
        subject = self.wait.until(
            EC.presence_of_element_located((By.ID, "subjectsInput"))
        )
        subject.send_keys("Computer Science")
        subject.send_keys(Keys.ENTER)

    # -----------------------------
    # HOBBIES
    # -----------------------------
    def select_hobby(self):
        hobby = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//label[text()='Reading']"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", hobby)
        self.driver.execute_script("arguments[0].click();", hobby)

    # -----------------------------
    # FILE UPLOAD
    # -----------------------------
    def upload_picture(self):
        file_path = os.path.join(os.getcwd(), "profile.jpg")
        upload = self.wait.until(
            EC.presence_of_element_located((By.ID, "uploadPicture"))
        )
        upload.send_keys(file_path)

    # -----------------------------
    # ADDRESS
    # -----------------------------
    def enter_address(self):
        address = self.wait.until(
            EC.presence_of_element_located((By.ID, "currentAddress"))
        )
        address.clear()
        address.send_keys("Hyderabad, India")

    # -----------------------------
    # STATE & CITY
    # -----------------------------
    def select_state_city(self):
        state = self.wait.until(
            EC.presence_of_element_located((By.ID, "react-select-3-input"))
        )
        state.send_keys("NCR")
        state.send_keys(Keys.ENTER)

        city = self.wait.until(
            EC.presence_of_element_located((By.ID, "react-select-4-input"))
        )
        city.send_keys("Delhi")
        city.send_keys(Keys.ENTER)

    # -----------------------------
    # SUBMIT
    # -----------------------------
    def submit_form(self):
        submit = self.wait.until(
            EC.presence_of_element_located((By.ID, "submit"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", submit)
        self.driver.execute_script("arguments[0].click();", submit)

    # -----------------------------
    # SUCCESS MESSAGE
    # -----------------------------
    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg"))
        ).text
