import pytest
from selenium import webdriver
from src.config import Config

@pytest.fixture
def driver():
    chrome_options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(Config.URL)
    driver.maximize_window()
    yield driver
    driver.quit()
