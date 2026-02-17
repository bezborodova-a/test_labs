import sys
import os

# Добавляем папки в путь Python
sys.path.append(os.path.join(os.path.dirname(__file__), 'pages'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'locators'))

from tests.test_contact_form import TestContactForm

def main():
    print(" Запуск тестов лабораторной работы 4")
    print("=" * 50)
    
    # Создаем экземпляр тестового класса
    test_suite = TestContactForm()
    
    # Запускаем настройку
    test_suite.setup_method()
    
    try:
        # Запускаем тесты
        test_suite.test_positive_scenario()
        
        # Перезагружаем страницу для следующего теста
        test_suite.driver.refresh()
        test_suite.test_negative_scenario_empty_name()
        
        # Еще раз перезагружаем
        test_suite.driver.refresh()
        test_suite.test_negative_scenario_invalid_email()
        
        print("\n" + "=" * 50)
        print(" ВСЕ ТЕСТЫ УСПЕШНО ВЫПОЛНЕНЫ!")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n ОШИБКА ПРИ ВЫПОЛНЕНИИ ТЕСТОВ: {e}")
        
    finally:
        # Всегда закрываем браузер
        test_suite.teardown_method()

if __name__ == "__main__":
    main()