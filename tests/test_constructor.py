from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators

class TestConstructor:

    def _switch_and_check(self, driver, tab_locator, expected_text):
        tab_element = driver.find_element(*tab_locator)
        # Проверяем, не активен ли уже таб
        if "tab_tab_type_current" not in tab_element.get_attribute("class"):
            # Не активен – скроллим и кликаем
            WebDriverWait(driver, 10).until(EC.element_to_be_clickable(tab_locator))
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tab_element)
            tab_element.click()
        # Ждем, пока активный таб покажет нужный текст
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, expected_text)
        )
        active_tab_text = driver.find_element(*MainPageLocators.ACTIVE_TAB).text
        assert active_tab_text == expected_text, \
            f"Ожидался активный таб '{expected_text}', но получен '{active_tab_text}'"

    def test_switch_to_buns(self, driver):
        self._switch_and_check(driver, MainPageLocators.BUNS_TAB, "Булки")

    def test_switch_to_sauces(self, driver):
        self._switch_and_check(driver, MainPageLocators.SAUCES_TAB, "Соусы")

    def test_switch_to_fillings(self, driver):
        self._switch_and_check(driver, MainPageLocators.FILLINGS_TAB, "Начинки")