from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import (MainPageLocators, LoginPageLocators, RegistrationPageLocators, ForgotPasswordPageLocators)
from tests.helpers import login_user

class TestLogin:

    # ТЕСТ 1: вход по кнопке "Войти в аккаунт" на главной
    def test_login_from_main_page(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        login_user(driver, email, password)
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        ).is_displayed(), "Вход с главной страницы не выполнен"

    # ТЕСТ 2: вход через кнопку "Личный кабинет"
    def test_login_from_personal_account_button(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        login_user(driver, email, password)
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        ).is_displayed(), "Вход через Личный Кабинет не выполнен"

    # ТЕСТ 3: вход через кнопку в форме регистрации
    def test_login_from_registration_page(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_LINK)).click()
        login_user(driver, email, password)
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        ).is_displayed(), "Вход со страницы регистрации не выполнен"

    # ТЕСТ 4: вход через кнопку в форме восстановления пароля
    def test_login_from_forgot_password_page(self, driver, registered_user_logged_out):
        email, password = registered_user_logged_out
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.FORGOT_PASSWORD_LINK)).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(ForgotPasswordPageLocators.LOGIN_LINK)).click()
        login_user(driver, email, password)
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        ).is_displayed(), "Вход со страницы восстановления пароля не выполнен"