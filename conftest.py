
from selenium.webdriver import Chrome,ChromeOptions
o = ChromeOptions()
o.add_experimental_option("detach",True)
from time import sleep
import pytest


@pytest.fixture()
def sample():
    driver = Chrome(o)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    sleep(3)
    yield driver
    sleep(3)
    sleep(10)
    driver.quit()

