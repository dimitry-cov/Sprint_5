from selenium.webdriver.common.by import By

class Locators:
    #Кнопка "Личный кабинет" в шапке
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")

    #Кнопка "Войти в аккаунт" на главной странице
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")

    #Ссылка "Зарегистрироваться в форме входа
    REGISTER_LINK = (By.XPATH, "//a[@href='/register']")

    #Поле ввода "Имя" на странице ригистрации
    NAME_INPUT = (By.NAME, "name")

    #Поле ввода "Email" на странице регистрации 
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    #Поле ввода "Пароль" на странице регистрации
    PASSWORD_INPUT = (By.NAME, "Пароль")

    #Кнопка "Зарегистрироваться" на форме
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")

    #Некорректный пароль
    INCORRECT_PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")

    #Кнопка "Войти" в форме авторизации
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")

    #Кнопка "Выход" в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

    #Ссылка "Войти" на странице регистрации
    LOGIN_LINK_ON_REGISTER = (By.XPATH, "//a[@href='/login']")

    #Ссылка "Восстановить пароль" на форме входа
    RECOVERY_PASSWORD_LINK = (By.XPATH, "//a[@href='/forgot-password']")

    #Ссылка "Войти" на странице восстановления пароля
    LOGIN_LINK_ON_RECOVERY = (By.XPATH, "//a[@href='/login']")

    #Кнопка "Конструктор" в шапке главной страницы
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/' and contains(text(), 'Конструктор')]")

    #Логотип Stellar Burgers в шапке главной страницы
    LOGO = (By.CSS_SELECTOR, ".AppHeader_header__logo__2D0X2 a")

    #Табы разделов конструктора
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")

    #Заголовки разделов (для проверки, что он открылся)
    BUNS_HEADER = (By.XPATH, "//h2[text()='Булки']")
    SAUCES_HEADER = (By.XPATH, "//h2[text()='Соусы']")
    FILLINGS_HEADER = (By.XPATH, "//h2[text()='Начинки']")
    