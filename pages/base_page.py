import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открытие страницы")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Ожидание появления элемента с локатором {locator}")
    def _wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Ожидание кликабельности элемента с локатором {locator}")
    def _wait_for_element_to_be_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    @allure.step("Кликание по элементу с локатором {locator}")
    def click_element(self, locator, timeout=10):
        self._wait_for_element_to_be_clickable(locator, timeout).click()

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step("Ожидание исчезновения элемента")
    def _wait_for_invisibility_of_element_located(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    @allure.step("Скролл до элемента с локатором {locator}")
    def scroll_to_element(self, locator, timeout=10):
        element = self._wait_for_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Ввод данных в элемент с локатором {locator}")
    def send_keys_to_element(self, locator, keys, timeout = 10):
        element = self._wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(keys)
