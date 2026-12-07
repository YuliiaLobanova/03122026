import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture()
def browser():
    options = Options()
    options.page_load_strategy = 'eager'  # не ждать загрузки всех картинок и аналитики
    options.add_argument('--headless=new')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')

    browser = webdriver.Chrome(options=options)
    browser.set_page_load_timeout(30)  # ограничить ожидание страницы 30 секундами
    yield browser
    browser.quit()

