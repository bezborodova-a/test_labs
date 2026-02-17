from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
  
    driver.get("https://www.google.com")
    print("Браузер успешно открыт!")
    

    driver.implicitly_wait(3)
    
finally:
   
    driver.quit()
    print("Браузер закрыт")