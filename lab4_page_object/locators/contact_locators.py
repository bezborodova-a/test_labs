from selenium.webdriver.common.by import By

class ContactPageLocators:
    """Локаторы для контактной формы"""
    

    NAME_FIELD = (By.ID, "name")
    EMAIL_FIELD = (By.ID, "email")
    PHONE_FIELD = (By.ID, "phone")
    MESSAGE_FIELD = (By.ID, "message")
    

    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")
    

    NAME_ERROR = (By.ID, "nameError")
    EMAIL_ERROR = (By.ID, "emailError")
    PHONE_ERROR = (By.ID, "phoneError")
    MESSAGE_ERROR = (By.ID, "messageError")
    

    SUCCESS_MESSAGE = (By.ID, "successMessage")