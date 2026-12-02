from pages.main_page import MainPage
from pages.elements_pages import (
    InputPage,
    ButtonPage,
    CheckboxPage,
    TextareaPage,
    SelectPage,
)


# Text Input (позитивный + негативный с главной)
def test_text_input_positive(driver):
    input_page = InputPage(driver)
    input_page.open()
    input_page.enter_and_submit("Hello_world")
    assert input_page.get_result_text() == "Hello_world"


def test_text_input_negative_from_main(driver):
    main_page = MainPage(driver)
    main_page.open()
    input_page = main_page.open_text_input()
    input_page.enter_and_submit("Hello world!")
    assert (
        input_page.get_error_text()
        == "Enter a valid string consisting of letters, numbers, underscores or hyphens."
    )


# Simple Button (напрямую + с главной)
def test_simple_button(driver):
    button_page = ButtonPage(driver)
    button_page.open()
    button_page.press_click_btn()
    assert button_page.get_result_text() == "Submitted"


def test_simple_button_from_main(driver):
    main_page = MainPage(driver)
    main_page.open()
    button_page = main_page.open_simple_button()
    button_page.press_click_btn()
    assert button_page.get_result_text() == "Submitted"


# Single CheckBox (позитивный с главной + негативный)
def test_single_checkbox_from_main(driver):
    main_page = MainPage(driver)
    main_page.open()
    checkbox_page = main_page.open_single_checkbox()
    checkbox_page.check_checkbox()
    checkbox_page.press_submit_btn()
    assert checkbox_page.get_result_text() == "select me or not"


def test_single_checkbox_negative(driver):
    checkbox_page = CheckboxPage(driver)
    checkbox_page.open()
    checkbox_page.press_submit_btn()
    assert len(driver.find_elements(*CheckboxPage.RESULT_TEXT)) == 0


# Text Area (позитивный с главной + негативный)
def test_text_area_from_main(driver):
    main_page = MainPage(driver)
    main_page.open()
    textarea_page = main_page.open_text_area()
    textarea_page.fill_textarea("Hello Selenium!")
    textarea_page.press_submit_btn()
    assert textarea_page.get_result_text() == "Hello Selenium!"


def test_text_area_negative(driver):
    textarea_page = TextareaPage(driver)
    textarea_page.open()
    textarea_page.press_submit_btn()
    assert len(driver.find_elements(*TextareaPage.RESULT_TEXT)) == 0


# Select Input (позитивный с главной + негативный)
def test_select_input_from_main(driver):
    main_page = MainPage(driver)
    main_page.open()
    select_page = main_page.open_select_input()
    select_page.select_language("Python")
    select_page.press_submit_btn()
    assert select_page.get_result_text() == "Python"


def test_select_input_negative(driver):
    select_page = SelectPage(driver)
    select_page.open()
    select_page.press_submit_btn()
    assert len(driver.find_elements(*SelectPage.RESULT_TEXT)) == 0
