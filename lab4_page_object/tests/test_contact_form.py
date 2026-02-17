from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import os
import time

class TestContactForm:
    """Тесты для контактной формы"""
    
    def setup_method(self):
        """Настройка перед каждым тестом"""
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        

        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)  
        html_file = os.path.join(project_root, "contact_form.html")
        

        self.driver.get(f"file:///{html_file}")
        print(f" Открыта форма: {html_file}")
        time.sleep(1)
    
    def fill_field(self, field_id, text):
        """Заполнить поле по ID"""
        field = self.driver.find_element(By.ID, field_id)
        field.clear()
        field.send_keys(text)
        print(f" Заполнено поле {field_id}: {text}")
    
    def click_submit(self):
        """Нажать кнопку Отправить"""
        button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        button.click()
        print(" Нажата кнопка Отправить")
    
    def get_error_text(self, error_id):
        """Получить текст ошибки"""
        try:
            error = self.driver.find_element(By.ID, error_id)
            return error.text
        except:
            return ""
    
    def get_success_text(self):
        """Получить текст успешного сообщения"""
        try:
            success = self.driver.find_element(By.ID, "successMessage")
            return success.text
        except:
            return ""
    
    def test_positive_scenario(self):
        """Позитивный сценарий: заполнение всех полей валидными данными"""
        print("\n ТЕСТ 1: Позитивный сценарий")
        

        self.fill_field("name", "Анастасия Безбородова")
        self.fill_field("email", "ana@example.com")
        self.fill_field("phone", "+7 (999) 123-45-67")
        self.fill_field("message", "Добрый день! Хочу получить консультацию.")
        
 
        self.click_submit()
        time.sleep(1)
        

        success_text = self.get_success_text()
        if "успешно" in success_text:
            print(" ТЕСТ ПРОЙДЕН: Форма отправлена успешно!")
            self.driver.save_screenshot("test1_success.png")
        else:
            print(f" ТЕСТ НЕ ПРОЙДЕН: {success_text}")
    
    def test_negative_scenario_empty_name(self):
        """Негативный сценарий: пустое имя"""
        print("\n ТЕСТ 2: Пустое имя")
        

        self.fill_field("email", "test@example.com")
        self.fill_field("message", "Тестовое сообщение")
        
  
        self.click_submit()
        time.sleep(1)

        error_text = self.get_error_text("nameError")
        if "обязательно" in error_text or "не менее" in error_text:
            print(f"ТЕСТ ПРОЙДЕН: Ошибка корректна - {error_text}")
            self.driver.save_screenshot("test2_error.png")
        else:
            print(f" ТЕСТ НЕ ПРОЙДЕН: Ошибка не найдена")
    
    def test_negative_scenario_invalid_email(self):
        """Негативный сценарий: невалидный email"""
        print("\n ТЕСТ 3: Невалидный email")
        
     
        self.fill_field("name", "Настюха")
        self.fill_field("email", "invalid-email")  
        self.fill_field("message", "Тестовое сообщение")
        

        self.click_submit()
        time.sleep(1)
        
  
        error_text = self.get_error_text("emailError")
        if "корректный" in error_text or "@" in error_text:
            print(f" ТЕСТ ПРОЙДЕН: Ошибка корректна - {error_text}")
            self.driver.save_screenshot("test3_error.png")
        else:
            print(f" ТЕСТ НЕ ПРОЙДЕН")
    
    def teardown_method(self):
        """Закрыть браузер"""
        time.sleep(2)  
        self.driver.quit()
        print(" Браузер закрыт")


if __name__ == "__main__":
    print(" ЗАПУСК АВТОТЕСТОВ ДЛЯ ЛАБОРАТОРНОЙ 4")
    print("=" * 50)
    

    test = TestContactForm()
    

    test.setup_method()
    
 
    test.test_positive_scenario()
    
    
    test.driver.refresh()
    time.sleep(1)
    test.test_negative_scenario_empty_name()
    
   
    test.driver.refresh()
    time.sleep(1)
    test.test_negative_scenario_invalid_email()
    
  
    test.teardown_method()
    
    print("\n" + "=" * 50)
    print(" ВСЕ ТЕСТЫ ЗАВЕРШЕНЫ!")
    print(" Скриншоты сохранены в папке проекта")
    print("=" * 50)