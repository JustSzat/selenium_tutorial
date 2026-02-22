from selenium import webdriver
import unittest
from time import sleep

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datatools import TestData
from datatools import Gender # w osobnym pliku, zeby nie siecic tutaj
class RegisterNewUserTest(unittest.TestCase):
    def setUp(self):
        # Warunki wstepne
        # 1. Otwarta strona glowna
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://automationpractice.techwithjatin.com/")
        # 2. Uzytkownik niezalogowany
        # (opcjonalnie) mozna  sprawdzic

    def test_no_name_in_registration_form(self):
        # KROKI
        # 1. Kliknij Sign In
        self.driver.find_element(By.PARTIAL_LINK_TEXT, "Sign in").click()

        # 2. Wpisz e-mail
        self.driver.find_element(By.ID, "email_create").send_keys(TestData.EMAIL)

        # 3. Kliknij "Create an account"
        self.driver.find_element(By.ID, "SubmitCreate").click()
        self.driver.implicitly_wait(10)

        # 4. Kliknij swoją płeć
        # Poczekam, aż będzie można kliknąć:
        # Metoda 1: Implicit wait
        # self.driver.implicitly_wait(10)
        # Metoda 2: Explicit wait

        if TestData.GENDER == Gender.female:
            # Kliknij Mrs
            gender_female = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'label[for="id_gender2"]')))
            gender_female.click()
        else:
            # Kliknij Mr
            gender_male = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//label[@for="id_gender1"]')))
            gender_male.click()

        # Czekam (usune po napisaniu tekstu)
        sleep(10)


    def tearDown(self):
        self.driver.quit()

