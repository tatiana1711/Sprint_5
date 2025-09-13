from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *

class TestAdvertisement:
    def test_advertisement_creation_by_unauthorized_user(self, driver):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(CREATE_AD_BTN)).click()
        modal_window = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MODAL_WINDOW))
        assert modal_window.is_displayed(), "Модальное окно не отображается"
        info_text = modal_window.find_element(*MODAL_TITLE)
        assert info_text.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_advertisement_creation_by_authorized_user(self, driver):
        login_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON))
        login_button.click()

        email_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT))
        email_input.send_keys("tatianatatiana1711@yandex.ru")
        password_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PASSWORD_INPUT))
        password_input.send_keys("lalala321")
        login_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_BTN))
        login_btn.click()

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_TEXT))

        create_ad_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(CREATE_AD_BTN))
        create_ad_button.click()

        title_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AD_TITLE_INPUT))
        title_input.send_keys("Тестовое объявление")

        description_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AD_DESCRIPTION_INPUT))
        description_input.send_keys("Тестовое описание товара для автотеста")

        price_input = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AD_PRICE_INPUT))
        price_input.send_keys("1000")

        category_dropdown = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_CATEGORY_DROPDOWN))
        category_dropdown.click()
        
        first_category = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_FIRST_CATEGORY))
        first_category.click()

        city_dropdown = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_CITY_DROPDOWN))
        city_dropdown.click()
        
        first_city = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_FIRST_CITY))
        first_city.click()

        new_condition_radio = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_NEW_CONDITION_RADIO))
        new_condition_radio.click()

        publish_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_PUBLISH_BUTTON))
        publish_button.click()

        WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(AD_PUBLISH_BUTTON))

        profile_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(PROFILE_BUTTON))
        profile_button.click()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ITEM_AD)).is_displayed()