import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from url import BASE_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import (MainPageLocators, RegistrationPageLocators, LoginPageLocators, AccountPageLocators)
from data import generate_unique_email, VALID_PASSWORD

@pytest.fixture(scope="function")
def driver():
    options = ChromeOptions()
    browser = webdriver.Chrome(options=options)
    browser.maximize_window()
    browser.get(BASE_URL)
    yield browser
    browser.quit()


@pytest.fixture(scope="function")
def authenticated_user(driver):
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT))
    name = "Сонечка"
    email = generate_unique_email()
    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
    
    driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

    # Дожидаемся перехода на страницу /login
    WebDriverWait(driver, 20).until(EC.url_contains('/login'))
    # Ждем, пока кнопка «Войти» станет доступна для клика
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_BUTTON))

    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
    return email, VALID_PASSWORD


@pytest.fixture(scope="function")
def registered_user_logged_out(driver):
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT))
    name = "Сонечка"
    email = generate_unique_email()
    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
    driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

    # Дожидаемся перехода на страницу /login
    WebDriverWait(driver, 20).until(EC.url_contains('/login'))
    # Ждем, пока кнопка «Войти» станет доступна для клика
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_BUTTON))

    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AccountPageLocators.LOGOUT_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))

    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON_MAIN))

    return email, VALID_PASSWORD