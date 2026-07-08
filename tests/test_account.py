from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, AccountPageLocators

class TestAccount:

    def _go_to_personal_account(self, driver): #Переход в личный кабинет и ожидание загрузки страницы (вспомогательный метод)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_TITLE))

    def _check_main_page_loaded(self, driver): # Проверяет, что мы на главной странице (вспомогательный метод)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed(), \
            "Не удалось перейти на главную страницу"

    def test_go_to_personal_account(self, driver, authenticated_user): 
        _ = authenticated_user # authenticated_user выполняет побочные действия
        self._go_to_personal_account(driver)
        assert driver.find_element(*AccountPageLocators.PROFILE_TITLE).is_displayed(), \
            "Заголовок «Профиль» не отображается в личном кабинете"

    def test_go_to_constructor_from_account_by_button(self, driver, authenticated_user):
        _ = authenticated_user # authenticated_user выполняет побочные действия
        self._go_to_personal_account(driver)
        driver.find_element(*AccountPageLocators.CONSTRUCTOR_BUTTON).click()
        self._check_main_page_loaded(driver)

    def test_go_to_constructor_from_account_by_logo(self, driver, authenticated_user):
        _ = authenticated_user # authenticated_user выполняет побочные действия
        self._go_to_personal_account(driver)
        driver.find_element(*AccountPageLocators.LOGO).click()
        self._check_main_page_loaded(driver)