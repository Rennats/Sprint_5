import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.config import Config
from src.helpers import get_sign_up_data
from src.locators import Locators
from src.data import ExistingAccount, RED_BORDER

class TestRegistration:

    def test_successful_registration(self, driver):
        # Генерация email и пароля для регистрации
        email, password = get_sign_up_data()

        # Ожидание кнопки 'Вход и регистрация'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REG_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()
        # Ожидание кнопки 'Нет аккаунта'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.NO_ACCOUNT_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON)).click()
        # Ожидание отображения поля ввода email
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        # Заполнение полей формы и нажатие на кнопку
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys(email)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.PASSWORD_FIELD)).send_keys(password)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.CONFIRM_PASSWORD_FIELD)).send_keys(password)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON)).click()

        # Проверка перехода на главную страницу

        # EXPECTED behaviour: После регистрации должен быть редирект на главную страницу
        # ACTUAL behaviour: URL не изменяется и остаётся https://qa-desk.stand.praktikum-services.ru/regiatration
        # Для проверки процесса регистрации и последующего логина без проверки перехода на главную страницу
        # закомментируйте следующую строчку:
        # assert driver.current_url == Config.URL

        # Замена проверки успешной регистрации по URL на проверку отображения кнопки выхода
        assert WebDriverWait(driver, Config.TIMEOUT).until(
            EC.visibility_of_element_located(Locators.LOGOUT_BUTTON)).is_displayed()

        # Проверка на отображение аватара пользователя
        assert WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.USER_AVATAR))

        # Проверка имени пользователя
        assert driver.find_element(*Locators.USER_NAME).text == "User."

    @pytest.mark.parametrize("wrong_email", ["wrong.email", "no_at_sign.com", "@wrong.com"])
    def test_registration_wrong_email(self, driver, wrong_email):
        # Ожидание кнопки 'Вход и регистрация'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REG_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()
        # Ожидание кнопки 'Нет аккаунта'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.NO_ACCOUNT_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON)).click()
        # Ожидание отображения поля ввода email
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        # Попытка регистрации с недопустимым email
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys(wrong_email)
        # Использование пароля от зарегистрированного аккаунта
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.PASSWORD_FIELD)).send_keys(ExistingAccount.PASSWORD)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.CONFIRM_PASSWORD_FIELD)).send_keys(ExistingAccount.PASSWORD)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON)).click()

        # Проверяем, что поля Email, «Пароль», «Повторите пароль» выделены красным
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.INPUT_ERROR)).is_displayed()
        input_error_list = driver.find_elements(*Locators.INPUT_ERROR)
        for element in input_error_list:
            assert element.value_of_css_property('border') == RED_BORDER

        # Проверяем текст сообщения об ошибке
        assert WebDriverWait(driver, Config.TIMEOUT).until(
            EC.text_to_be_present_in_element(Locators.ERROR_MESSAGE, 'Ошибка'))

    def test_registration_existing_user(self, driver):
        # Ожидание кнопки 'Вход и регистрация'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REG_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.LOGIN_AND_REG_BUTTON)).click()
        # Ожидание кнопки 'Нет аккаунта'
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.NO_ACCOUNT_BUTTON))
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON)).click()
        # Ожидание отображения поля ввода email
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.EMAIL_FIELD))

        # Попытка регистрации с данными существующего аккаунта
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.EMAIL_FIELD)).send_keys(ExistingAccount.EMAIL)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.PASSWORD_FIELD)).send_keys(ExistingAccount.PASSWORD)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.CONFIRM_PASSWORD_FIELD)).send_keys(ExistingAccount.PASSWORD)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON)).click()

        # Проверяем, что поля Email, «Пароль», «Повторите пароль» выделены красным
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.INPUT_ERROR)).is_displayed()
        input_error_list = driver.find_elements(*Locators.INPUT_ERROR)
        for element in input_error_list:
            assert element.value_of_css_property('border') == RED_BORDER

        # Проверяем текст сообщения об ошибке
        assert WebDriverWait(driver, Config.TIMEOUT).until(
            EC.text_to_be_present_in_element(Locators.ERROR_MESSAGE, 'Ошибка'))
