from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators
from tests.helpers import switch_to_tab

class TestConstructor:

    def test_switch_to_buns(self, driver):
        # Булки активны по умолчанию, клик не требуется
        assert WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, "Булки")
        ), "Вкладка «Булки» не активна"

    def test_switch_to_sauces(self, driver):
        switch_to_tab(driver, MainPageLocators.SAUCES_TAB)
        assert WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, "Соусы")
        ), "Не удалось переключиться на «Соусы»"

    def test_switch_to_fillings(self, driver):
        switch_to_tab(driver, MainPageLocators.FILLINGS_TAB)
        assert WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, "Начинки")
        ), "Не удалось переключиться на «Начинки»"