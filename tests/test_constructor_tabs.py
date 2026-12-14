import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

def test_constructor_tabs(driver):
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.SAUCES_TAB)).click()
    time.sleep(1)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.SAUCES_HEADER))
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.FILLINGS_TAB)).click()
    time.sleep(1)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.FILLINGS_HEADER))
    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.BUNS_TAB)).click()
    time.sleep(1)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.BUNS_HEADER))
    
   