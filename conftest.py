import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture()
def browser():
    options = Options()

    # Запуск в фоновом режиме (без открытия окна браузера).
    # Закомментируйте строку ниже, если хотите видеть браузер глазами:
    options.add_argument('--headless=new')

    # Фиксированный размер окна (важно для headless-режима, чтобы верстка не "съезжала")
    options.add_argument('--window-size=1920,1080')

    # Дополнительные настройки для стабильности и защиты от сбоев
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')

    browser = webdriver.Chrome(options=options)
    yield browser

    # Обязательно закрываем браузер и драйвер после каждого теста
    browser.quit()
