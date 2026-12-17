from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

class TestConstructorTabs: 
    def test_sauces_tab(self, driver):
           tab = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.SAUCES_TAB))
           driver.execute_script("arguments[0].click();", tab)
           assert "tab_tab_type_current" in driver.find_element(*Locators.SAUCES_TAB).get_attribute("class") 

    def test_fillings_tab(self, driver):
           tab = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.FILLINGS_TAB))
           driver.execute_script("arguments[0].click();", tab)
           assert "tab_tab_type_current" in driver.find_element(*Locators.FILLINGS_TAB).get_attribute("class") 

    def test_buns_tab(self, driver):
           buns_tab = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.BUNS_TAB))
           driver.execute_script("arguments[0].click();", buns_tab)
           assert "tab_tab_type_current" in driver.find_element(*Locators.BUNS_TAB).get_attribute("class") 
