from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators
from data import generate_unique_email, VALID_PASSWORD, INVALID_PASSWORD
from tests.helpers import go_to_registration_page

class TestRegistration:

    # ТЕСТ №1: Успешная регистрация
    def test_successful_registration(self, driver):
        go_to_registration_page(driver)

        name = "Сонечка"
        email = generate_unique_email()

        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
        
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        # Явное ожидание перехода на страницу входа (не успевает загружаться страница после регистрации)
        WebDriverWait(driver, 20).until(EC.url_contains('/login'))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        ).is_displayed(), "После регистрации не отображается кнопка «Войти»"

    # ТЕСТ №2: Ошибка регистрации, короткий пароль
    def test_invalid_password_error(self, driver):
        go_to_registration_page(driver)

        name = "Сонечка"
        email = generate_unique_email()

        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(INVALID_PASSWORD)
        
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.ERROR_MESSAGE)
        ).is_displayed(), "Ошибка «Некорректный пароль» не отобразилась"