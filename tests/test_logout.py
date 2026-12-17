from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import get_user_data

def test_logout(driver):
    user_data = get_user_data()
    email = user_data["email"]
    password = user_data["password"]
    name = user_data["name"]
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.LOGIN_ACCOUNT_BUTTON)).click()
    register_link = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.REGISTER_LINK))
    driver.execute_script("arguments[0].click();", register_link)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.NAME_INPUT)).send_keys(name)
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.LOGIN_BUTTON))
    WebDriverWait(driver, 20).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT)).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    button = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.LOGIN_BUTTON))
    driver.execute_script("arguments[0].click();", button)
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)).click()
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.LOGOUT_BUTTON)).click()
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT)).is_displayed()
