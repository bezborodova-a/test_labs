from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    """Базовый класс для всех страниц"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def open(self, url):
        """Открыть страницу по URL"""
        self.driver.get(url)
        print(f" Открыта страница: {url}")
    
    def find_element(self, locator):
        """Найти элемент по локатору"""
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )
    
    def click(self, locator):
        """Кликнуть по элементу"""
        element = self.find_element(locator)
        element.click()
        print(f" Клик по элементу: {locator}")
    
    def input_text(self, locator, text):
        """Ввести текст в поле"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        print(f" Введен текст '{text}' в поле: {locator}")
    
    def get_text(self, locator):
        """Получить текст элемента"""
        element = self.find_element(locator)
        return element.text
    
    def is_visible(self, locator):
        """Проверить видимость элемента"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except:
            return False