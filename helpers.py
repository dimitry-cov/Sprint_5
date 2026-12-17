import random
import string

NAME = "Dmitry"

def generate_email():
    #Генерирует уникальный email в формате имя_фамилия_номер_когорты_3_цифры@домен
    name = 'Dmitry'
    surname = 'Kovalev'
    cohort = '58'
    random_digits = random.randint(100, 999)
    domain = '@yandex.ru'
    return f'{name}{surname}{cohort}{random_digits}{domain}'

def generate_password():
    #Генерирует случайный пароль длиной от 6 до 10 символов
    length = random.randint(6, 10)
    characters = string.ascii_letters + string.digits
    password = ''.join(random.choice(characters) for i in range(length))
    return password

def generate_short_password():
    #Генерирует короткий (невалидный) пароль длиной от 1 до 5 символов
        length = random.randint(1, 5)
        characters = string.ascii_letters + string.digits
        password = ''.join(random.choice(characters) for i in range(length))
        return password

def get_user_data():
    #Возвращает словарь с данными для успешной регистрации
    return{"name": NAME, "email": generate_email(), "password": generate_password()}

def get_user_error_password():
    #Возвращает словарь с данными для проверки ошибки (короткий пароль)
    return{"name": NAME, "email": generate_email(), "password": "777"}

if __name__ == '__main__':
    print('Тестовый логин:', generate_email())
    print('Тестовый пароль:', generate_password())