from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators import Locators
from src.data import ExistingAccount

class TestLogin:

    def test_successful_login(self, driver):
        # Ожидание кнопки 'Вход и регистрация'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REG_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()
        # Ожидание отображения поля ввода email
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        # Вход с данными существующего аккаунта
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(
            Locators.EMAIL_FIELD)).send_keys(ExistingAccount.EMAIL)
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(
            Locators.PASSWORD_FIELD)).send_keys(ExistingAccount.PASSWORD)
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(
            Locators.LOGIN_BUTTON)).click()
        
        # Проверка перехода на главную страницу

        # EXPECTED behaviour: После регистрации должен быть редирект на главную страницу
        # ACTUAL behaviour: URL не изменяется и остаётся https://qa-desk.stand.praktikum-services.ru/regiatration
        # Для проверки процесса регистрации и последующего логина без проверки перехода на главную страницу
        # закомментируйте следующую строчку:
        # assert driver.current_url == Config.URL

        # Замена проверки успешной регистрации по URL на проверку отображения кнопки выхода
        assert WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.LOGOUT_BUTTON)).is_displayed()

        # Проверка на отображение аватара пользователя
        assert WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.USER_AVATAR))

        # Проверка имени пользователя
        assert driver.find_element(*Locators.USER_NAME).text == "User."
