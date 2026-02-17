from pages.base_page import BasePage
from locators.contact_locators import ContactPageLocators

class ContactPage(BasePage):
    """Page Object для контактной формы"""
    
    def fill_name(self, name):
        """Заполнить поле Имя"""
        self.input_text(ContactPageLocators.NAME_FIELD, name)
    
    def fill_email(self, email):
        """Заполнить поле Email"""
        self.input_text(ContactPageLocators.EMAIL_FIELD, email)
    
    def fill_phone(self, phone):
        """Заполнить поле Телефон"""
        self.input_text(ContactPageLocators.PHONE_FIELD, phone)
    
    def fill_message(self, message):
        """Заполнить поле Сообщение"""
        self.input_text(ContactPageLocators.MESSAGE_FIELD, message)
    
    def submit_form(self):
        """Отправить форму"""
        self.click(ContactPageLocators.SUBMIT_BUTTON)
        print("✅ Форма отправлена")
    
    def get_name_error(self):
        """Получить текст ошибки имени"""
        return self.get_text(ContactPageLocators.NAME_ERROR)
    
    def get_email_error(self):
        """Получить текст ошибки email"""
        return self.get_text(ContactPageLocators.EMAIL_ERROR)
    
    def get_success_message(self):
        """Получить текст успешного сообщения"""
        return self.get_text(ContactPageLocators.SUCCESS_MESSAGE)
    
    def fill_all_fields(self, name, email, phone, message):
        """Заполнить все поля формы"""
        self.fill_name(name)
        self.fill_email(email)
        self.fill_phone(phone)
        self.fill_message(message)