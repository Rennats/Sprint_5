from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators import Locators
from src.data import ExistingAccount

class TestLogout:

    def test_successful_logout(self, driver):
        # Ожидание кнопки 'Вход и регистрация'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REG_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()
        # Ожидание отображения поля ввода email
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        # Вход с данными существующего аккаунта
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys(ExistingAccount.EMAIL)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.PASSWORD_FIELD)).send_keys(ExistingAccount.PASSWORD)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.LOGIN_BUTTON)).click()
        
        # Ожидание кнопки 'Выйти' и выход
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.LOGOUT_BUTTON)).click()
        
        # Проверка на отсутствие аватара пользователя
        assert WebDriverWait(driver, Config.TIMEOUT).until_not(EC.presence_of_element_located(Locators.USER_AVATAR))
        # Проверка на отсутствие имени пользователя
        assert WebDriverWait(driver, Config.TIMEOUT).until_not(EC.presence_of_element_located(Locators.USER_NAME))
        # Проверка отображения кнопки 'Вход и регистрация'
        assert WebDriverWait(driver, Config.TIMEOUT).until(
            EC.visibility_of_element_located(Locators.LOGIN_AND_REG_BUTTON)).is_displayed()
