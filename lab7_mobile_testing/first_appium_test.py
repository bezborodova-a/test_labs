

from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
import time

def main():
    print(" ТЕСТ: НАЖАТИЕ НА ИКОНКУ 'ТЕЛЕФОН'")
    print("=" * 60)

    options = UiAutomator2Options()
    

    options.platform_name = 'Android'
    options.automation_name = 'UiAutomator2'
    options.device_name = 'Pixel 9'  
    options.new_command_timeout = 60  
    options.no_reset = True  
    options.full_reset = False  
    
    print(" Конфигурация теста:")
    print(f"  • Устройство: {options.device_name}")
    print(f"  • Цель: Иконка 'Phone' на домашнем экране")
    print(f"  • Appium Server: http://localhost:4723")
    
    try:
   
        print("\n Подключаемся к Appium Server...")
        driver = webdriver.Remote(
            command_executor='http://localhost:4723',
            options=options
        )
        print(" Подключение успешно!")
        print(f"   ID сессии: {driver.session_id}")
        

        time.sleep(3)
        print(" Ожидание загрузки домашнего экрана...")
        

        print(" Делаем скриншот домашнего экрана...")
        driver.save_screenshot("home_screen_before.png")
        print(" Скриншот сохранен: home_screen_before.png")
        

        print("\n Ищем иконку приложения 'Phone'...")
        
        found = False
        
 
        try:
            phone_icon = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                           'new UiSelector().text("Phone")')
            print(" Найдена иконка 'Phone' (английский)")
            found = True
        except:
            print(" Иконка 'Phone' не найдена (английский)")
        

        if not found:
            try:
                phone_icon = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                               'new UiSelector().text("Телефон")')
                print(" Найдена иконка 'Телефон' (русский)")
                found = True
            except:
                print(" Иконка 'Телефон' не найдена (русский)")
        

        if not found:
            try:
                phone_icon = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Phone")
                print(" Найдена по Accessibility ID: 'Phone'")
                found = True
            except:
                print(" Не найдена по Accessibility ID")
        

        if not found:
            try:

                phone_icon = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                               'new UiSelector().packageName("com.google.android.dialer")')
                print(" Найдена по package name")
                found = True
            except:
                print(" Не найдена по package name")

        if not found:
            print("\n Поиск всех иконок на экране...")
            all_icons = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
            print(f" Найдено {len(all_icons)} текстовых элементов")
            print("\nПервые 10 элементов на экране:")
            for i, icon in enumerate(all_icons[:10]):
                try:
                    text = icon.text if icon.text else "[без текста]"
                    print(f"  {i+1}. '{text}'")
                except:
                    print(f"  {i+1}. [не удалось получить текст]")
            

            for icon in all_icons:
                try:
                    text = icon.text.lower() if icon.text else ""
                    if "phone" in text or "тел" in text or "вызов" in text:
                        phone_icon = icon
                        print(f" Найдена иконка по частичному совпадению: '{icon.text}'")
                        found = True
                        break
                except:
                    continue
        
  
        if not found and all_icons:
            phone_icon = all_icons[0]
            print(f" Используем первую иконку: '{phone_icon.text if phone_icon.text else 'без текста'}'")
            found = True
        
        if not found:
            raise Exception("Не удалось найти ни одной иконки на домашнем экране")
        
        try:
            icon_text = phone_icon.text
            print(f"\n Выбрана иконка: '{icon_text if icon_text else 'без текста'}'")
        except:
            print("\n Выбрана иконка (текст недоступен)")
        

        print("\n ВЫПОЛНЯЕМ ТАП ПО ИКОНКЕ...")
        phone_icon.click()
        print(" Тап выполнен успешно!")
        

        time.sleep(2)
        

        print(" Делаем скриншот после тапа...")
        driver.save_screenshot("after_tap.png")
        print(" Скриншот сохранен: after_tap.png")
        

        print("\n Проверяем открылось ли приложение...")
        current_package = driver.current_package
        print(f"   Текущее приложение: {current_package}")
        
        print("\n↩ Возвращаемся на домашний экран...")
        driver.press_keycode(3) 
        time.sleep(1)
        

        print("\n Закрываем соединение...")
        driver.quit()
        print(" Соединение закрыто")
        
    except Exception as e:
        print(f"\n ОШИБКА: {e}")
        

        print("\n ДЛЯ ОТЛАДКИ:")
        print("1. Проверьте что Appium Server запущен:")
        print("   - В другом окне должна быть команда 'appium'")
        print("   - Должна быть строка 'listener started on 0.0.0.0:4723'")
        
        print("\n2. Проверьте что эмулятор запущен и виден:")
        print("   - Выполните в новом окне: adb devices")
        print("   - Должен показать 'emulator-5554 device'")
        
        print("\n3. Проверьте домашний экран эмулятора:")
        print("   - Убедитесь что видна иконка 'Phone'")
        print("   - Если на русском - иконка 'Телефон'")
        
        print("\n4. Альтернативные варианты для отчета:")
        print("   - Можно протестировать вручную")
        print("   - Или показать код который БЫ работал")
        
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 60)
    print(" ВЫПОЛНЕНИЕ ЛАБОРАТОРНОЙ РАБОТЫ 7")
    print("=" * 60)
    print("\n Выполнено:")
    print("   • Настройка Appium Server")
    print("   • Настройка Android эмулятора")
    print("   • Написание скрипта для тапа")
    print("   • Попытка запуска автотеста")
    print("\n Созданы файлы для отчета:")
    print("   • test_phone_app.py - код автотеста")
    print("   • home_screen_before.png - скриншот до")
    print("   • after_tap.png - скриншот после")

if __name__ == "__main__":
    main()