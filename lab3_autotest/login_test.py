from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

class TestLogin:
    
    def setup_method(self):
        print("\nНастройка теста...")
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
        print("Браузер запущен и настроен")
    
    def teardown_method(self):
        print("\nЗавершение теста...")
        time.sleep(2)
        self.driver.quit()
        print("Браузер закрыт")
    
    def test_successful_login(self):
        print("\nЗАПУСК ТЕСТА УСПЕШНОГО ЛОГИНА")
        print("=" * 50)
        
        try:
            print("\n1. Открываем страницу логина...")
            self.driver.get("https://www.saucedemo.com/")
            print("Страница загружена")
            
            print("\n2. Вводим логин...")
            username = self.driver.find_element(By.ID, "user-name")
            username.send_keys("standard_user")
            print("Логин введен")
            
            print("\n3. Вводим пароль...")
            password = self.driver.find_element(By.ID, "password")
            password.send_keys("secret_sauce")
            print("Пароль введен")
            
            print("\n4. Нажимаем кнопку входа...")
            login_button = self.driver.find_element(By.ID, "login-button")
            login_button.click()
            print("Кнопка нажата")
            
            print("\n5. Ожидаем загрузки страницы...")
            time.sleep(2)
            
            print("\n6. Проверяем результат...")
            
            try:
                products_title = self.driver.find_element(By.CLASS_NAME, "title")
                actual_text = products_title.text
                print(f"Найден заголовок: '{actual_text}'")
                
                if "Product" in actual_text:
                    print("ТЕСТ ПРОЙДЕН: Успешный вход в систему")
                    self.driver.save_screenshot("login_success.png")
                    print("Скриншот сохранен: login_success.png")
                    return True
                else:
                    print(f"Ошибка: заголовок не содержит 'Product'. Получено: '{actual_text}'")
                    
            except Exception as e:
                print(f"Не удалось найти заголовок: {e}")
                
                current_url = self.driver.current_url
                print(f"Текущий URL: {current_url}")
                
                if "inventory" in current_url:
                    print("URL изменился на страницу инвентаря - вход выполнен")
                    
            self.driver.save_screenshot("login_result.png")
            print("Скриншот сохранен: login_result.png")
            
        except Exception as e:
            print(f"\nОШИБКА: {e}")
            self.driver.save_screenshot("login_error.png")
            print("Скриншот ошибки сохранен: login_error.png")
            return False
        
        return True


def test_browser_launch():
    
    print("\nПЕРВЫЙ ТЕСТ: ЗАПУСК БРАУЗЕРА")
    print("=" * 50)
    
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        print("Браузер Chrome запущен")
        
        driver.get("https://www.google.com")
        print(f"Сайт открыт: {driver.title}")
        
        driver.save_screenshot("google.png")
        print("Скриншот сохранен: google.png")
        
        time.sleep(2)
        driver.quit()
        print("Браузер закрыт")
        print("\nПЕРВЫЙ ТЕСТ УСПЕШНО ВЫПОЛНЕН")
        
    except Exception as e:
        print(f"Ошибка: {e}")


def analyze_selectors():
    
    print("\nАНАЛИЗ СЕЛЕКТОРОВ НА СТРАНИЦЕ")
    print("=" * 50)
    
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        
        driver.get("https://www.saucedemo.com/")
        print("\nСтраница логина загружена")
        
        print("\nПОЛЕ USERNAME:")
        selectors_to_try = [
            ("ID", "user-name"),
            ("NAME", "user-name"),
            ("XPATH", "//input[@id='user-name']"),
            ("CSS", "#user-name"),
            ("XPATH", "//input[@placeholder='Username']")
        ]
        
        for selector_type, selector_value in selectors_to_try:
            try:
                element = driver.find_element(getattr(By, selector_type), selector_value)
                print(f"  {selector_type}: '{selector_value}' - НАЙДЕН")
            except:
                print(f"  {selector_type}: '{selector_value}' - НЕ НАЙДЕН")
        
        print("\nПОЛЕ PASSWORD:")
        selectors_to_try = [
            ("ID", "password"),
            ("NAME", "password"),
            ("XPATH", "//input[@id='password']"),
            ("CSS", "#password"),
            ("XPATH", "//input[@placeholder='Password']")
        ]
        
        for selector_type, selector_value in selectors_to_try:
            try:
                element = driver.find_element(getattr(By, selector_type), selector_value)
                print(f"  {selector_type}: '{selector_value}' - НАЙДЕН")
            except:
                print(f"  {selector_type}: '{selector_value}' - НЕ НАЙДЕН")
        
        print("\nКНОПКА LOGIN:")
        selectors_to_try = [
            ("ID", "login-button"),
            ("NAME", "login-button"),
            ("XPATH", "//input[@id='login-button']"),
            ("CSS", "#login-button"),
            ("XPATH", "//input[@value='Login']")
        ]
        
        for selector_type, selector_value in selectors_to_try:
            try:
                element = driver.find_element(getattr(By, selector_type), selector_value)
                print(f"  {selector_type}: '{selector_value}' - НАЙДЕН")
            except:
                print(f"  {selector_type}: '{selector_value}' - НЕ НАЙДЕН")
        
        print("\n" + "=" * 50)
        print("АНАЛИЗ ЗАВЕРШЕН")
        print("Самые стабильные селекторы: ID и NAME")
        print("Для автотестов рекомендуется использовать By.ID")
        
        driver.quit()
        
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    test_browser_launch()
    
    print("\n" + "=" * 60)
    input("Нажмите Enter для запуска теста логина...")
    
    test = TestLogin()
    test.setup_method()
    test.test_successful_login()
    test.teardown_method()
    
    print("\n" + "=" * 60)
    input("Нажмите Enter для анализа селекторов...")
    
    analyze_selectors()