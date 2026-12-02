from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.elements_pages import (
    InputPage,
    ButtonPage,
    CheckboxPage,
    TextareaPage,
    SelectPage,
)


class MainPage(BasePage):
    PAGE_URL = ""

    TEXT_INPUT_LINK = (By.LINK_TEXT, "Text input")
    SIMPLE_BUTTON_LINK = (By.LINK_TEXT, "Simple button")
    SINGLE_CHECKBOX_LINK = (By.LINK_TEXT, "Single checkbox")
    TEXT_AREA_LINK = (By.LINK_TEXT, "Text area")
    SELECT_INPUT_LINK = (By.LINK_TEXT, "Select input")

    def open_text_input(self):
        self.click(self.TEXT_INPUT_LINK)
        return InputPage(self.driver)

    def open_simple_button(self):
        self.click(self.SIMPLE_BUTTON_LINK)
        return ButtonPage(self.driver)

    def open_single_checkbox(self):
        self.click(self.SINGLE_CHECKBOX_LINK)
        return CheckboxPage(self.driver)

    def open_text_area(self):
        self.click(self.TEXT_AREA_LINK)
        return TextareaPage(self.driver)

    def open_select_input(self):
        self.click(self.SELECT_INPUT_LINK)
        return SelectPage(self.driver)
