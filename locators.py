from selenium.webdriver.common.by import By

# Кнопки
LOGIN_REGISTRATION_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
LOGIN_BTN = (By.XPATH, "//button[contains(text(), 'Войти')]")
LOGOUT_BTN = (By.XPATH, ".//button[text() = 'Выйти']")
CREATE_AD_BTN = (By.XPATH, "//button[text() ='Разместить объявление']")

# Поля ввода
EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Повторите пароль']")

# Элементы после регистрации
USER_NAME = (By.XPATH, "//h3[contains(@class, 'profileText')]")
ERROR_MSG = (By.XPATH, '//span[text()="Ошибка"]')

FAILED_EMAIL = (By.XPATH, ".//input[@name='email']/ancestor::div[@class='input_inputError__fLUP9']")
FAILED_PASSWORD = (By.XPATH, ".//input[@name='password']/ancestor::div[@class='input_inputError__fLUP9']")
FAILED_REPEAT_PASSWORD = (By.XPATH, ".//input[@name='submitPassword']/ancestor::div[@class='input_inputError__fLUP9']")
USER_TEXT = (By.XPATH, "//h3[text()='User.']")
PROFILE_ICON = (By.CLASS_NAME, "svgSmall")
INFO_TEXT = (By.XPATH, "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")
MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'modal')]")
MODAL_TITLE = (By.XPATH, "//div[contains(@class, 'modal')]//h1")

# Добавление объявления
AD_TITLE_INPUT = (By.XPATH, "//input[@placeholder='Название']")
AD_DESCRIPTION_INPUT = (By.XPATH, "//textarea[@placeholder='Описание товара']")
AD_PRICE_INPUT = (By.XPATH, "//input[@placeholder='Стоимость']")
AD_CATEGORY_DROPDOWN = (By.XPATH, "//div[@class='dropDownMenu_input__itKtw' and .//input[@name='category']]/button")
AD_FIRST_CATEGORY = (By.XPATH, f'//button[.//span[text()="Хобби"]]')
AD_CITY_DROPDOWN = (By.XPATH, "//div[@class='dropDownMenu_input__itKtw' and .//input[@name='city']]/button")
AD_FIRST_CITY = (By.XPATH, f'//button[.//span[text()="Нижний Новгород"]]')
AD_NEW_CONDITION_RADIO = (By.XPATH, f'//input[@value="Новый"]/following-sibling::div[contains(@class, "radioUnput")]')
AD_PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")
PROFILE_BUTTON = (By.XPATH, "//button[contains(@class, 'circleSmall')]")
ITEM_AD = (By.XPATH, "(//div[contains(@class, 'card')])[last()]")