import allure
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from locators.constructor_locators import ConstructorLocators
from selenium.webdriver.common.by import By


class ConstructorPage(BasePage):
    
    def check_is_modal_visible(self, locator):
        element = self._wait_for_element(locator, timeout = 10)
        return element.is_displayed()

    @allure.step("Проверка, что мы на странице (URL содержит '{expected_url_substring}')")
    def is_on_page(self, expected_url_substring):
        current_url = self.get_current_url()
        return expected_url_substring in current_url
    
    def close_modal_window(self):
        self.click_element(ConstructorLocators.MODAL_CLOSE_BUTTON)
        self._wait_for_invisibility_of_element_located(ConstructorLocators.MODAL_WINDOW)

    def check_is_modal_invisible(self):
        self._wait_for_invisibility_of_element_located(ConstructorLocators.MODAL_WINDOW)
        return True   

    def drag_ingredient_via_js(self, ingredient_element, order_zone):
        script = """
        (function(source, target) {
            var dragStartEvent = new MouseEvent('dragstart', {
                'view': window, 'bubbles': true, 'cancelable': true
            });
            source.dispatchEvent(dragStartEvent);

            var dropEvent = new DragEvent('drop', {
                'view': window, 'bubbles': true, 'cancelable': true
                // 'dataTransfer' здесь НЕ передаём — Firefox требует DataTransfer, а у нас его нет
            });
            target.dispatchEvent(dropEvent);

            var dragEndEvent = new MouseEvent('dragend', {
                'view': window, 'bubbles': true, 'cancelable': false
            });
            source.dispatchEvent(dragEndEvent);
        })(arguments[0], arguments[1]);
        """
        self.driver.execute_script(script, ingredient_element, order_zone)

    def get_order_zone(self):
        order_zone = self._wait_for_element_to_be_clickable(ConstructorLocators.ORDER_ZONE)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", order_zone)
        return order_zone

    def wait_for_counter_increase(self, locator, old_count, timeout=15):
        def condition(_):
            return self.get_ingredient_counter_value(locator) > old_count
        WebDriverWait(self.driver, timeout, poll_frequency=0.5).until(condition)
        return self.get_ingredient_counter_value(locator)

    def add_first_sauce_to_order(self):
        ingredient_element = self._wait_for_element_to_be_clickable(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        order_zone = self.get_order_zone()
        self.drag_ingredient_via_js(ingredient_element, order_zone)
    
    def get_ingredient_counter_value(self, locator):
        card = self._wait_for_element_to_be_clickable(locator)
        counter_p = card.find_element(By.TAG_NAME, "p")
        return int(counter_p.text.strip())
    