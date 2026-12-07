from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Homepage:

    def __init__(self, browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, 10)  # Добавили инициализацию wait

    def open(self):
        self.browser.get("https://demoblaze.com/")  # Добавили self.

    def click_galaxy_s6(self):
        # Заменили wait на self.wait
        galaxy_s6 = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//a[text()='Samsung galaxy s6']"))
        )
        galaxy_s6.click()

    def click_monitor(self):
        monitor_link = self.browser.find_element(By.CSS_SELECTOR, '''[onclick="byCat('monitor')"]''')
        monitor_link.click()

    def check_products_count(self, count):
        # Ждем, пока на странице не станет ровно `count` элементов .card
        self.wait.until(lambda driver: len(driver.find_elements(By.CSS_SELECTOR, '.card')) == count)
        monitors = self.browser.find_elements(By.CSS_SELECTOR, '.card')
        assert len(monitors) == count
