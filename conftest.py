import pytest
from selenium import webdriver
from constants import BASE_URL

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    yield driver
    driver.quit() 
    
    #оставляю как есть, не стал после каждого теста писать driver.quit, т.к. фикстура делает то же самое, иначе браузер будет закрываться дважды.
    #это не повлияет на работу кода, будет соответствовать заданию в практикуме, но мне кажется так код чище
    