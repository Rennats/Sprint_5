import random

from selenium.common import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators import Locators
from src.data import ExistingAccount

class TestAdCreation:

    def test_ad_creation_unauthorized(self, driver):
        # Нажатие на кнопку размещения объявления
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.PLACE_AD_BUTTON)).click()

        assert WebDriverWait(driver, Config.TIMEOUT).until(
            EC.visibility_of_element_located(Locators.MODAL_TITLE)).text == "Чтобы разместить объявление, авторизуйтесь"

    def test_ad_creation_authorized(self, driver):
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

        # Проверка на отображение аватара пользователя для проверки входа
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.USER_AVATAR))
        # Нажатие на кнопку размещения объявления
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.PLACE_AD_BUTTON)).click()
        # Ожидание диалога нового объявления
        WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.AD_CREATE_TITLE))
        # Заполнение объявления
        ad_name = f"Тестовое объявление №{random.randint(1, 999)}"
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.AD_TITLE_FIELD)).send_keys(ad_name)
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.AD_DESCRIPTION_FIELD)).send_keys("Тестовое описание объявления")
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.AD_PRICE_FIELD)).send_keys(random.randint(1, 99999))
        WebDriverWait(driver, Config.TIMEOUT).until(
            EC.element_to_be_clickable(Locators.CATEGORY_ARROW_BTN)).click()
        # Выбор категории
        items = driver.find_elements(*Locators.CATEGORY_MENU_ITEM)
        items[random.randint(0, len(items) - 1)].click()
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.CITY_ARROW_BTN)).click()
        # Выбор города
        items = driver.find_elements(*Locators.CITY_MENU_ITEM)
        items[random.randint(0, len(items) - 1)].click()
        # Выбор состояния товара
        items = driver.find_elements(*Locators.CONDITION_RADIO_BUTTONS)
        items[random.randint(0, 1)].click()
        # Публикация объявления
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.PUBLISH_AD_BUTTON)).click()

        # Ожидание перехода на главную страницу
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.SEARCH_INPUT))
        # Переход в профиль
        WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.USER_AVATAR)).click()

        # Проверка наличия созданного объявления на последней странице

        # Пролистывание до последней страницы
        WebDriverWait(driver, Config.TIMEOUT).until(EC.presence_of_all_elements_located(Locators.CARDS_GRID))
        button = WebDriverWait(driver, Config.TIMEOUT).until(EC.visibility_of_element_located(Locators.CARDS_BTN_RIGHT))

        while button.is_enabled():
            button.click()
            WebDriverWait(driver, Config.TIMEOUT).until(EC.presence_of_all_elements_located(Locators.CARDS_GRID))
            try:
                button = WebDriverWait(driver, Config.TIMEOUT).until(EC.element_to_be_clickable(Locators.CARDS_BTN_RIGHT))
            except TimeoutException:
                break

        # Получение списка карточек, добавленная будет последней
        WebDriverWait(driver, Config.TIMEOUT).until(EC.presence_of_all_elements_located(Locators.CARDS_GRID))
        cards = driver.find_elements(*Locators.CARD_NAME)
        assert ad_name == cards[len(cards)-1].text
