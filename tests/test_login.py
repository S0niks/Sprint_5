# tests/test_login.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import (MainPageLocators, LoginPageLocators, RegistrationPageLocators, ForgotPasswordPageLocators)

class TestLogin:

    # Выполняет вход и проверяет, что появилась кнопка "Оформить заказ" (вспомогательный метод)
    def _login_and_verify(self, driver, email, password):
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    # ТЕСТ 1: вход по кнопке "Войти в аккаунт" на главной
    def test_login_from_main_page(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        self._login_and_verify(driver, email, password)

    # ТЕСТ 2: вход через кнопку "Личный кабинет"
    def test_login_from_personal_account_button(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        self._login_and_verify(driver, email, password)

    # ТЕСТ 3: вход через кнопку в форме регистрации
    def test_login_from_registration_page(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_LINK)).click()
        self._login_and_verify(driver, email, password)

    # ТЕСТ 4: вход через кнопку в форме восстановления пароля
    def test_login_from_forgot_password_page(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.FORGOT_PASSWORD_LINK)).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(ForgotPasswordPageLocators.LOGIN_LINK)).click()
        self._login_and_verify(driver, email, password)