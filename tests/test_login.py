from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *


class TestLoginLogout:
    def test_login(self, driver):
        login_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON))
        login_button.click()

        email_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT))
        email_input.send_keys("tatianatatiana1711@yandex.ru")

        password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PASSWORD_INPUT))
        password_input.send_keys("lalala321")

        login = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_BTN))
        login.click()

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_TEXT)) # Задаем ожидание на поиск надписи User.
        user_name = driver.find_element(*USER_TEXT).text
        assert user_name == "User."
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PROFILE_ICON))

    def test_logout(self, driver):
        login_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON))
        login_button.click()

        email_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT))
        email_input.send_keys("tatianatatiana1711@yandex.ru")

        password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PASSWORD_INPUT))
        password_input.send_keys("lalala321")

        login = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_BTN))
        login.click()

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGOUT_BTN))
        driver.find_element(*LOGOUT_BTN).click()  
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_REGISTRATION_BUTTON))
        button_name = driver.find_element(*LOGIN_REGISTRATION_BUTTON).text
        assert button_name == "Вход и регистрация"
        assert WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(USER_TEXT))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_REGISTRATION_BUTTON))

