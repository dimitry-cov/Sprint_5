from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from constants import BASE_URL

def test_navigation_via_logo(driver, user_data):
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
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT)).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    login_button = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.LOGIN_BUTTON))
    driver.execute_script("arguments[0].click();", login_button)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON)).click()
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.LOGOUT_BUTTON)) 
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.LOGO)).click()
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.BUNS_TAB)) #Таб Булки есть только на главной, ориентир на него
    assert driver.current_url == BASE_URL
    assert driver.find_element(*Locators.BUNS_TAB).is_displayed()
