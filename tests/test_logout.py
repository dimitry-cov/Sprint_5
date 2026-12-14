import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

def test_logout(driver, user_data):
    email = user_data["email"]
    password = user_data["password"]
    name = user_data["name"]
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.LOGIN_ACCOUNT_BUTTON)).click()
    #print("Кликнул войти")
    register_link = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.REGISTER_LINK))
    driver.execute_script("arguments[0].click();", register_link)
    #print("Прошел регистрацию")
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.NAME_INPUT)).send_keys(name)
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    #print("Заполнил форму и нажал Зарегистрироваться")
    time.sleep(2)
    email_field = WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT))
    email_field.send_keys(email)
    #print("Ввели email")
    password_field = driver.find_element(*Locators.PASSWORD_INPUT)
    password_field.send_keys(password)
    #print("Ввели пароль")
    driver.find_element(*Locators.LOGIN_BUTTON).click()
    #print("Вошли")
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON)).click()
    #print("Кликнул Личный кабинет")
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.LOGOUT_BUTTON)).click()
    #print("Кликнул Выход")
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT))
    #print("Вышли вижу форму входа")
