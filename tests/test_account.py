from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, AccountPageLocators
from tests.helpers import go_to_personal_account   # путь может отличаться, если файл в tests/

class TestAccount:

    def test_go_to_personal_account(self, driver, authenticated_user): 
        _ = authenticated_user # authenticated_user выполняет побочные действия
        go_to_personal_account(driver)
        assert driver.find_element(*AccountPageLocators.PROFILE_TITLE).is_displayed(), \
            "Заголовок «Профиль» не отображается в личном кабинете"
    
    
    def test_go_to_constructor_from_account_by_button(self, driver, authenticated_user):
        _ = authenticated_user # authenticated_user выполняет побочные действия
        go_to_personal_account(driver)
        driver.find_element(*AccountPageLocators.CONSTRUCTOR_BUTTON).click()
        # Проверка загрузки главной страницы внутри assert
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        ).is_displayed(), "Переход из ЛК в конструктор по кнопке не выполнен"

    def test_go_to_constructor_from_account_by_logo(self, driver, authenticated_user):
        _ = authenticated_user # authenticated_user выполняет побочные действия
        go_to_personal_account(driver)
        driver.find_element(*AccountPageLocators.LOGO).click()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        ).is_displayed(), "Переход из ЛК в конструктор по логотипу не выполнен"