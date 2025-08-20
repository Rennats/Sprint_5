from selenium.webdriver.common.by import By

# Локаторы для элементов интерфейса
class Locators:
    # Главная страница
    LOGIN_AND_REG_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    PLACE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
    SEARCH_INPUT = (By.XPATH, "//input[@placeholder='Я хочу купить...']")

    # Профиль пользователя
    USER_AVATAR = (By.XPATH, "//button[@class='circleSmall']")
    USER_NAME = (By.XPATH, "//*[@class='profileText name']")
    USER_ADS_LISTING = (By.XPATH, "//h1[text() = 'Мои объявления']/../div")
    PAGES_INFO = (By.XPATH, "//p[contains(@class, 'spanGlobal')]")
    CARD_NAME = (By.XPATH, "//div[@class='card']//div[@class='about']/h2")
    CARDS_GRID = (By.XPATH, "//div[contains(@class, 'grid_threeColumns')]")
    CARDS_BTN_RIGHT = (By.XPATH, "//button[contains(@class, 'arrowButton--right')]")

    # Форма регистрации/авторизации
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    EMAIL_FIELD = (By.XPATH, "//input[@placeholder='Введите Email']")
    PASSWORD_FIELD = (By.XPATH, "//input[@placeholder='Пароль']")
    CONFIRM_PASSWORD_FIELD = (By.XPATH, "//input[@placeholder='Повторите пароль']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
    INPUT_ERROR = (By.XPATH, "//*[contains(@class, 'input_inputError')]")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(@class, 'input_span')]")

    # Модальное окно для неавторизованного пользователя
    MODAL_TITLE = (By.CSS_SELECTOR, ".h1")

    # Форма создания объявления
    AD_CREATE_TITLE = (By.XPATH, "//h1[contains(@class, 'createListing_title')]")
    AD_TITLE_FIELD = (By.XPATH, "//input[@placeholder='Название']")
    AD_DESCRIPTION_FIELD = (By.XPATH, "//textarea[@placeholder='Описание товара']")
    AD_PRICE_FIELD = (By.XPATH, "//input[@placeholder='Стоимость']")
    CATEGORY_INPUT = (By.XPATH, "//input[@name='category']")
    CATEGORY_ARROW_BTN = (By.XPATH, "//input[@name='category']//../button[contains(@class, 'dropDownMenu_arrowDown')]")
    CATEGORY_MENU_ITEM = (By.XPATH, "//input[@name='category']/../..//span")
    CITY_INPUT = (By.XPATH, "//input[@name='city']")
    CITY_ARROW_BTN = (By.XPATH, "//input[@name='city']//../button[contains(@class, 'dropDownMenu_arrowDown')]")
    CITY_MENU_ITEM = (By.XPATH, "//input[@name='city']/../..//span")
    CONDITION_RADIO_BUTTONS = (By.XPATH, "//input[@type='radio' and @name='condition']/../div")
    PUBLISH_AD_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
