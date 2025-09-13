from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *
import random


class TestRegistration:

    def test_successfull_registration(self, driver: WebDriver):
        some_email = f"user{random.randint(100, 9999)}@test123.com"

        login_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON))
        login_button.click()

        no_account_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        no_account_button.click()

        email_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT))
        email_input.send_keys(some_email)

        password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PASSWORD_INPUT))
        password_input.send_keys("some_password")

        confirm_password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(CONFIRM_PASSWORD_INPUT))
        confirm_password_input.send_keys("some_password")

        create_account_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(CREATE_ACCOUNT_BUTTON))
        create_account_button.click()

        user_name_element = WebDriverWait(driver, 15).until(EC.visibility_of_element_located(USER_NAME))
        user_name = user_name_element.text

        user_avatar = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PROFILE_BUTTON))

        assert user_name == "User."
        assert user_avatar.is_displayed(), "Аватар не отображается"

    def test_registration_with_invalid_email(self, driver: WebDriver):
        some_email = f"user{random.randint(100, 9999)}test123com"

        login_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON))
        login_button.click()

        no_account_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        no_account_button.click()
        email_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT))
        email_input.send_keys(some_email)

        password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PASSWORD_INPUT))
        password_input.send_keys("some_password")

        confirm_password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(CONFIRM_PASSWORD_INPUT))
        confirm_password_input.send_keys("some_password")

        create_account_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(CREATE_ACCOUNT_BUTTON))
        create_account_button.click()

        error_message = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_MSG))
        assert error_message.is_displayed(), "Ошибки нет"

        input_email = driver.find_element(*FAILED_EMAIL)
        assert "rgb(255, 105, 114)" in input_email.value_of_css_property("border-color")

        input_password = driver.find_element(*FAILED_PASSWORD) 
        assert "rgb(255, 105, 114)" in input_password.value_of_css_property("border-color")

        input_repeat_password = driver.find_element(*FAILED_REPEAT_PASSWORD)
        assert "rgb(255, 105, 114)" in input_repeat_password.value_of_css_property("border-color")

    def test_registration_existing_user(self, driver: WebDriver):
        login_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON))
        login_button.click()

        no_account_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        no_account_button.click()
        email_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT))
        email_input.send_keys('tatianatatiana1711@yandex.ru')

        password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PASSWORD_INPUT))
        password_input.send_keys("lalala321")

        confirm_password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(CONFIRM_PASSWORD_INPUT))
        confirm_password_input.send_keys("lalala321")

        create_account_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(CREATE_ACCOUNT_BUTTON))
        create_account_button.click()

        error_message = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_MSG))
        assert error_message.is_displayed(), "Ошибки нет"

        input_email = driver.find_element(*FAILED_EMAIL)
        assert "rgb(255, 105, 114)" in input_email.value_of_css_property("border-color")

        input_password = driver.find_element(*FAILED_PASSWORD) 
        assert "rgb(255, 105, 114)" in input_password.value_of_css_property("border-color")

        input_repeat_password = driver.find_element(*FAILED_REPEAT_PASSWORD)
        assert "rgb(255, 105, 114)" in input_repeat_password.value_of_css_property("border-color")



    