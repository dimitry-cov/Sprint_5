from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from constants import BASE_URL

def test_login_via_recovery_form(driver, user_data):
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
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON))
    driver.delete_all_cookies()
    driver.get(BASE_URL)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.LOGIN_ACCOUNT_BUTTON)).click()
    WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.RECOVERY_PASSWORD_LINK))
    recovery_link = driver.find_element(*Locators.RECOVERY_PASSWORD_LINK)
    driver.execute_script("arguments[0].click();", recovery_link)
    WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.LOGIN_LINK_ON_RECOVERY))
    login_link = driver.find_element(*Locators.LOGIN_LINK_ON_RECOVERY)
    driver.execute_script("arguments[0].click();", login_link)
    WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.LOGIN_BUTTON))
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT)).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*Locators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON))
    assert driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).is_displayed()
    
