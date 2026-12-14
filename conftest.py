import pytest
import random
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import generate_password, generate_email, NAME

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit() 
    
    #оставляю как есть, не стал после каждого теста писать driver.quit, т.к. фикстура делает то же самое, иначе браузер будет закрываться дважды.
    #это не повлияет на работу кода, будет соответствовать заданию в практикуме, но мне кажется так код чище


#Генерация данных для успешной регистрации
@pytest.fixture
def user_data():
    random_number = random.randint(100, 999)
    return {"name": "Dmitry", "email":f"dmitrykovalev58{random_number}@yandex.ru", "password":f"Pass{random_number}"}

#Генерация данных для ошибки (короткий пароль)
@pytest.fixture
def user_error_password():
    random_number = random.randint(100, 999)
    return {"name": "Dmitry", "email":f"dmitrykovalev58{random_number}@yandex.ru", "password":f"777"}
