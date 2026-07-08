from selenium.webdriver.common.by import By

# Главная страница/Конструктор
class MainPageLocators:
    # Кнопка "Войти в аккаунт" на главной (у неавтаризированного пользователя)
    LOGIN_BUTTON_MAIN = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    
    # Кнопка "Личный кабинет"
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[contains(., 'Личный Кабинет')]")
    
    # Кнопка "Оформить заказ" (у автаризированного пользователя)
    ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")
    
    # Разделы конструктора
    BUNS_TAB = (By.XPATH, ".//span[text()='Булки']/parent::div")
    SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']/parent::div")
    FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']/parent::div")
    
    # Активный таб в конструкторе
    ACTIVE_TAB = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]")


# Страница регистрации
class RegistrationPageLocators:
    # Поле ввода имени
    NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")
    
    # Поле ввода email
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
   
    # Поле ввода пароля
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")
    
    # Кнопка "Зарегистрироваться"
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")
    
    # Кнопка "Войти"
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")
   
    # Сообщение об ошибке 
    ERROR_MESSAGE = (By.XPATH, ".//p[contains(@class, 'input__error') and text()='Некорректный пароль']")


# Страница входа
class LoginPageLocators:
    # Поле email
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    
    # Поле пароля
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")
    
    # Кнопка "Войти"
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")
    
    # Кнопка "Зарегистрироваться" 
    REGISTER_LINK = (By.XPATH, ".//a[text()='Зарегистрироваться']")
    
    # Кнопка "Восстановить пароль"
    FORGOT_PASSWORD_LINK = (By.XPATH, ".//a[text()='Восстановить пароль']")


# Страница восстановления пароля
class ForgotPasswordPageLocators:
    # Кнопка "Войти" на странице восстановления
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")


# Личный кабинет
class AccountPageLocators:
    # Кнопка "Выйти"
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")
    
    # Кнопка "Конструктор"
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']")
   
    # Логотип Stellar Burgers
    LOGO = (By.XPATH, ".//div[contains(@class, 'AppHeader_header__logo__2D0X2')]")
    
    # Заголовок профиля (для проверки, что мы в личном кабинете)
    PROFILE_TITLE = (By.XPATH, "//a[contains(@class, 'Account_link_active') and text()='Профиль']")

