# tests/test_logout.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, AccountPageLocators, LoginPageLocators

class TestLogout:

    def test_logout_from_account(self, driver, authenticated_user):
        _ = authenticated_user # authenticated_user выполняет побочные действия
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_TITLE))
        driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert "/login" in driver.current_url, "Не перешли на страницу входа после выхода"
        assert driver.find_element(*LoginPageLocators.LOGIN_BUTTON).is_displayed(), \
            "Кнопка «Войти» не отображается после выхода"