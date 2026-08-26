import allure
from locators.constructor_locators import ConstructorLocators
from pages.constructor_page import ConstructorPage
from url import MAIN_URL, ORDER_LIST_URL

class TestMainPage:
    def test_click_constructore_stay_on_main_page_when_already_on_home(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.click_element(ConstructorLocators.CONSTRUCTOR_BUTTON)
        assert page.is_on_page(MAIN_URL)
        
    def test_click_constructore_returns_to_home_from_other_page(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.click_element(ConstructorLocators.ORDER_LIST_BUTTON)
        page.click_element(ConstructorLocators.CONSTRUCTOR_BUTTON)
        assert page.is_on_page(MAIN_URL)

    @allure.title("Переход по «Лента заказов» ведёт на ожидаемый URL")
    def test_click_order_list_navigates_to_order_page(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.click_element(ConstructorLocators.ORDER_LIST_BUTTON)
        assert page.is_on_page(ORDER_LIST_URL)

    def test_click_order_list_stay_on_order_page(self, driver):
        page = ConstructorPage(driver)
        page.open(ORDER_LIST_URL)
        page.click_element(ConstructorLocators.ORDER_LIST_BUTTON)
        assert page.is_on_page(ORDER_LIST_URL)

    def test_click_ingredient_opens_modal(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.scroll_to_element(ConstructorLocators.SAUCES_SECTION)
        page.click_element(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        assert page.check_is_modal_visible(ConstructorLocators.MODAL_WINDOW)

    def test_modal_closes_with_close_button(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.scroll_to_element(ConstructorLocators.SAUCES_SECTION)
        page.click_element(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        page.close_modal_window()
        assert page.check_is_modal_invisible()

    def test_reopen_modal_after_close(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.scroll_to_element(ConstructorLocators.SAUCES_SECTION)
        page.click_element(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        page.close_modal_window()
        page.click_element(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        assert page.check_is_modal_visible(ConstructorLocators.MODAL_WINDOW)

    def test_counter_on_ingredient_card_increases(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.scroll_to_element(ConstructorLocators.SAUCES_SECTION)
        before = page.get_ingredient_counter_value(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        page.add_first_sauce_to_order()
        after = page.wait_for_counter_increase(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES, before)
        assert after == before + 1

    def test_multiple_drag_increases_counter_correctly(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.scroll_to_element(ConstructorLocators.SAUCES_SECTION)
        before = page.get_ingredient_counter_value(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        page.add_first_sauce_to_order()
        page.add_first_sauce_to_order()
        page.add_first_sauce_to_order()
        after = page.wait_for_counter_increase(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES, before)
        assert after == before + 3

    def test_counters_are_independent(self, driver):
        page = ConstructorPage(driver)
        page.open(MAIN_URL)
        page.scroll_to_element(ConstructorLocators.SAUCES_SECTION)
        count_1_before = page.get_ingredient_counter_value(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES)
        count_2_before = page.get_ingredient_counter_value(ConstructorLocators.SECOND_INGREDIENT_IN_SAUCES)
        page.add_first_sauce_to_order()
        count_1_after = page.wait_for_counter_increase(ConstructorLocators.FIRST_INGREDIENT_IN_SAUCES, count_1_before, timeout=15)
        count_2_after = page.get_ingredient_counter_value(ConstructorLocators.SECOND_INGREDIENT_IN_SAUCES)  
        assert count_1_after == count_1_before + 1 and count_2_after == count_2_before
       