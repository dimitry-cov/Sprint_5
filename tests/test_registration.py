from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

def test_successful_registration(driver, user_data):
    name = user_data["name"]
    email = user_data["email"]
    password = user_data["password"]
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.LOGIN_ACCOUNT_BUTTON)).click()
    register_link = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.REGISTER_LINK))
    driver.execute_script("arguments[0].click();", register_link)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.NAME_INPUT)).send_keys(name)
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON))
    assert driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).is_displayed()


def test_registration_with_short_password(driver, user_error_password):
    name = user_error_password["name"]
    email = user_error_password["email"]
    password = user_error_password["password"]
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.LOGIN_ACCOUNT_BUTTON)).click()
    register_link = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.REGISTER_LINK))
    driver.execute_script("arguments[0].click();", register_link)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.NAME_INPUT)).send_keys(name)
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.INCORRECT_PASSWORD_ERROR))
    assert driver.find_element(*Locators.INCORRECT_PASSWORD_ERROR).is_displayed()
    