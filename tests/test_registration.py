import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators
from data import generate_unique_email, VALID_PASSWORD, INVALID_PASSWORD

class TestRegistration:

    def go_to_registration_page(self, driver):

        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT))

    # ТЕСТ №1: Успешная регистрация
    def test_successful_registration(self, driver):
        self.go_to_registration_page(driver)

        name = "Сонечка"
        email = generate_unique_email()

        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
        
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert "/login" in driver.current_url, "Не перешли на страницу входа"

    # ТЕСТ №2: Ошибка регистрации, короткий пароль
    def test_invalid_password_error(self, driver):
        self.go_to_registration_page(driver)

        name = "Сонечка"
        email = generate_unique_email()

        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(INVALID_PASSWORD)
        
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        error_msg = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.ERROR_MESSAGE))
        
        assert error_msg.text == "Некорректный пароль", "Ожидалось сообщение 'Некорректный пароль'"