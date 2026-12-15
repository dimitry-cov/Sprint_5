from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

class TestConstructorTabs: 
    def test_sauces_tab(self, driver):
           WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.SAUCES_TAB)).click()
           tab_span = driver.find_element(*Locators.SAUCES_TAB)
           parent = tab_span.find_element(By.XPATH, "..")
           assert "tab_tab_type_current" in parent.get_attribute("class") 
    def test_fillings_tab(self, driver):
           WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.FILLINGS_TAB)).click()
           tab_span = driver.find_element(*Locators.FILLINGS_TAB)
           parent = tab_span.find_element(By.XPATH, "..")
           assert "tab_tab_type_current" in parent.get_attribute("class") 
    def test_buns_tab(self, driver):
           buns_tab = WebDriverWait(driver, 15).until(EC.presence_of_element_located(Locators.BUNS_TAB))
           driver.execute_script("arguments[0].click();", buns_tab)
           parent = buns_tab.find_element(By.XPATH, "..")
           assert "tab_tab_type_current" in parent.get_attribute("class")
