from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

def analyze_selectors():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.saucedemo.com/")
        
        print(" АНАЛИЗ СЕЛЕКТОРОВ НА СТРАНИЦЕ ЛОГИНА")
        print("=" * 50)
        
    
        username_selectors = [
            ("ID", "user-name"),
            ("NAME", "user-name"), 
            ("XPATH", "//input[@id='user-name']"),
            ("CSS", "#user-name")
        ]
        
        print("\n ПОЛЕ USERNAME:")
        for selector_type, selector_value in username_selectors:
            try:
                element = driver.find_element(getattr(By, selector_type), selector_value)
                print(f" {selector_type}: '{selector_value}' - НАЙДЕН")
            except:
                print(f" {selector_type}: '{selector_value}' - НЕ НАЙДЕН")
        
       
        print("\n ПОЛЕ PASSWORD:")
        password_selectors = [
            ("ID", "password"),
            ("NAME", "password"),
            ("XPATH", "//input[@id='password']"),
            ("CSS", "#password")
        ]
        
        for selector_type, selector_value in password_selectors:
            try:
                element = driver.find_element(getattr(By, selector_type), selector_value)
                print(f" {selector_type}: '{selector_value}' - НАЙДЕН")
            except:
                print(f" {selector_type}: '{selector_value}' - НЕ НАЙДЕН")
        
    
        print("\n КНОПКА LOGIN:")
        login_selectors = [
            ("ID", "login-button"),
            ("NAME", "login-button"),
            ("XPATH", "//input[@id='login-button']"),
            ("CSS", "#login-button"),
            ("XPATH", "//input[@value='Login']")
        ]
        
        for selector_type, selector_value in login_selectors:
            try:
                element = driver.find_element(getattr(By, selector_type), selector_value)
                print(f" {selector_type}: '{selector_value}' - НАЙДЕН")
            except:
                print(f" {selector_type}: '{selector_value}' - НЕ НАЙДЕН")
                
    finally:
        driver.quit()

if __name__ == "__main__":
    analyze_selectors()