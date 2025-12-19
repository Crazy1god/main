from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import openai
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Конфигурация OpenAI API
openai.api_key = 'Yb0c5344ce8524fbdac032d940af7d203.lAK5aEoevD8jqB5P'  # Замените на ваш API-ключ


# Инициализация браузера
def init_browser():
    try:
        driver = webdriver.Edge()  # Запустить драйвер без указания пути
        return driver
    except Exception as e:
        print(f"Ошибка инициализации браузера: {e}")
        return None


# Функция для нахождения элемента
def find_element(driver, condition, value):
    try:
        return WebDriverWait(driver, 10).until(EC.presence_of_element_located((condition, value)))
    except Exception as e:
        print(f"Не удалось найти элемент: {e}")
        return None


# Функция для выполнения команды пользователя
def perform_task(command, driver):
    if "удали спам" in command:
        driver.get('https://mail.yandex.ru')
        print(f"Текущий URL после driver.get: {driver.current_url}")  # Добавлено логирование
        login_and_delete_spam(driver)

    elif "закажи" in command:
        food_item = "BBQ-бургер и картошка фри"
        order_food(driver, food_item)

    elif "найди вакансии" in command:
        find_jobs(driver)

    else:
        print("Неизвестная команда, давайте попробуем что-то другое.")


def login_and_delete_spam(driver):
    try:
        # Ожидание, пока URL не будет содержать 'login'
        WebDriverWait(driver, 20).until(EC.url_contains('login'))
        print(f"URL после WebDriverWait: {driver.current_url}")  # Добавлено логирование

        username_input = find_element(driver, By.NAME, 'login')
        if username_input:
            username_input.send_keys('YOUR_EMAIL')
            username_input.send_keys(Keys.RETURN)
        else:
            print("Не удалось найти поле для ввода имени пользователя.")

        # Ожидание элемента для ввода пароля
        password_input = find_element(driver, By.NAME, 'passwd')
        if password_input:
            password_input.send_keys('YOUR_PASSWORD')
            password_input.send_keys(Keys.RETURN)
        else:
            print("Не удалось найти поле для ввода пароля.")

        # Перейдите на страницу спама
        driver.get('https://mail.yandex.ru/spam')
        print(f"Текущий URL: {driver.current_url}")  # Лог текущего URL
        delete_spam(driver)

    except Exception as e:
        print(f"Ошибка при входе в почту: {e}")
def find_element_by_text(driver, text):
    elements = driver.find_elements(By.XPATH, f"//*[contains(text(), '{text}')]")
    return elements[0] if elements else None


def order_food(driver, food_item):
    driver.get('https://eda.yandex.ru')
    search_input = find_element(driver, By.CSS_SELECTOR, 'input[name="search"]')
    if search_input:
        search_input.send_keys(food_item)
        search_input.send_keys(Keys.RETURN)


def find_jobs(driver):
    driver.get('https://hh.ru')
    search_input = find_element(driver, By.CSS_SELECTOR, 'input[name="text"]')
    if search_input:
        search_input.send_keys("AI-инженер")
        search_input.send_keys(Keys.RETURN)


# Основная функция
def main():
    driver = init_browser()
    if not driver:
        return

    try:
        while True:
            user_input = input("Введите команду для агента: ")
            perform_task(user_input, driver)
            if user_input.lower() in ["выход", "exit"]:
                break
    finally:
        driver.quit()


if __name__ == "__main__":
    main()