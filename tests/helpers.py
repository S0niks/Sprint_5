from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, AccountPageLocators, LoginPageLocators, RegistrationPageLocators

def go_to_personal_account(driver):
    # Переход в личный кабинет и ожидание загрузки страницы (используется в test_account.py)
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_TITLE))

def switch_to_tab(driver, tab_locator):
    # Прокручивает вкладку в зону видимости и кликает по ней (используется в test_constructor.py)
    element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(tab_locator))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    element.click()

def login_user(driver, email, password):
    # Заполняет форму входа и нажимает кнопку 'Войти' (используется в test_login.py)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

def go_to_registration_page(driver):
    # Переход на страницу регистрации (используется в test_registration.py)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT))