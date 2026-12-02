from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from pages.base_page import BasePage


# Text Input
class InputPage(BasePage):
    PAGE_URL = "/elements/input/simple"

    TEXT_INPUT = (By.ID, "id_text_string")
    RESULT_TEXT = (By.ID, "result-text")
    ERROR_TEXT = (By.ID, "error_1_id_text_string")

    def enter_and_submit(self, text: str):
        field = self.find(self.TEXT_INPUT)
        field.send_keys(text)
        field.send_keys(Keys.ENTER)

    def get_result_text(self):
        return self.find(self.RESULT_TEXT).text

    def get_error_text(self):
        return self.find(self.ERROR_TEXT).text


# Simple Button
class ButtonPage(BasePage):
    PAGE_URL = "/elements/button/simple"

    CLICK_BTN = (By.ID, "submit-id-submit")
    RESULT_TEXT = (By.ID, "result-text")

    def press_click_btn(self):
        self.click(self.CLICK_BTN)

    def get_result_text(self):
        return self.find(self.RESULT_TEXT).text


# Single CheckBox
class CheckboxPage(BasePage):
    PAGE_URL = "/elements/checkbox/single_checkbox"
    CHECKBOX = (By.ID, "id_checkbox_0")
    SUBMIT_BTN = (By.ID, "submit-id-submit")
    RESULT_TEXT = (By.ID, "result-text")

    def check_checkbox(self):
        self.click(self.CHECKBOX)

    def press_submit_btn(self):
        self.click(self.SUBMIT_BTN)

    def get_result_text(self):
        return self.find(self.RESULT_TEXT).text


# Text Area
class TextareaPage(BasePage):
    PAGE_URL = "/elements/textarea/single"

    TEXTAREA = (By.ID, "id_text_area")
    SUBMIT_BTN = (By.ID, "submit-id-submit")
    RESULT_TEXT = (By.ID, "result-text")

    def fill_textarea(self, text: str):
        self.find(self.TEXTAREA).send_keys(text)

    def press_submit_btn(self):
        self.click(self.SUBMIT_BTN)

    def get_result_text(self):
        return self.find(self.RESULT_TEXT).text


# Select Input
class SelectPage(BasePage):
    PAGE_URL = "/elements/select/single_select"

    LANGUAGE_SELECT = (By.ID, "id_choose_language")
    SUBMIT_BTN = (By.ID, "submit-id-submit")
    RESULT_TEXT = (By.ID, "result-text")

    def select_language(self, language: str):
        select_element = Select(self.find(self.LANGUAGE_SELECT))
        select_element.select_by_visible_text(language)

    def press_submit_btn(self):
        self.click(self.SUBMIT_BTN)

    def get_result_text(self):
        return self.find(self.RESULT_TEXT).text
