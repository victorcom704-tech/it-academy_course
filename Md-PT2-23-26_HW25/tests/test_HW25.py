from playwright.sync_api import Page, expect


# inputs
def test_input_positive(input_page):
    input_page.open()
    input_page.enter_and_submit("Hello_world")
    expect(input_page.result_text).to_have_text("Hello_world")


def test_input_negative(input_page):
    input_page.open()
    input_page.enter_and_submit("Hello world!")
    expect(input_page.error_text).to_have_text(
        "Enter a valid string consisting of letters, numbers, underscores or hyphens."
    )


# buttons
def test_button_positive(button_page):
    button_page.open()
    expect(button_page.submit_btn).to_have_text("Click")
    button_page.submit()
    expect(button_page.result_text).to_have_text("Submitted")


def test_button_negative(button_page):
    button_page.open()
    expect(button_page.result_text).to_be_hidden()


# checkbox
def test_checkbox_positive(checkbox_page):
    checkbox_page.open()
    checkbox_page.check_checkbox()
    checkbox_page.submit()
    expect(checkbox_page.result_text).to_have_text("select me or not")


def test_checkbox_negative(checkbox_page):
    checkbox_page.open()
    checkbox_page.submit()
    expect(checkbox_page.result_text).to_be_hidden()


# select
def test_select_positive(select_page):
    select_page.open()
    select_page.select_language("Python")
    select_page.submit()
    expect(select_page.result_text).to_have_text("Python")


def test_select_negative(select_page):
    select_page.open()
    select_page.submit()
    expect(select_page.result_text).to_be_hidden()


# newtab
def test_newtab_positive(new_tab_page):
    new_tab_page.open()
    new_page = new_tab_page.open_new_tab()
    expect(new_page).to_have_url(
        "https://www.qa-practice.com/elements/new_tab/new_page"
    )
    expect(new_page.locator("#result-text")).to_have_text(
        "I am a new page in a new tab"
    )


def test_newtab_negative(new_tab_page):
    new_tab_page.open()
    assert len(new_tab_page.page.context.pages) == 1


# textarea
def test_textarea_positive(textarea_page):
    textarea_page.open()
    textarea_page.fill_textarea("Hello world!")
    textarea_page.submit()
    expect(textarea_page.result_text).to_have_text("Hello world!")


def test_textarea_negative(textarea_page):
    textarea_page.open()
    textarea_page.submit()
    expect(textarea_page.result_text).to_be_hidden()


# alerts
def test_alerts_positive(alert_page):
    alert_page.open()
    alert_page.trigger_prompt_and_accept("Hello world!")
    expect(alert_page.result_text).to_have_text("Hello world!")


def test_alert_negative(alert_page):
    alert_page.open()
    alert_page.trigger_prompt_and_accept("")
    alert_page.trigger_prompt_and_accept("")
    expect(alert_page.result_text).to_have_text("You entered nothing")


# drag-n-drop
def test_drag_and_drop_posititve(drag_and_drop_page):
    drag_and_drop_page.open()
    drag_and_drop_page.drag_to_target()
    expect(drag_and_drop_page.droppable).to_contain_text("Dropped!")


def test_drag_and_drop_negative(drag_and_drop_page):
    drag_and_drop_page.open()
    drag_and_drop_page.drag_asied()
    expect(drag_and_drop_page.droppable).not_to_contain_text("Dropped!")


# iframe
def test_iframe_positive(iframe_page):
    iframe_page.open()
    expect(iframe_page.iframe_heading).to_have_text("Album example")


def test_iframe_negative(iframe_page):
    iframe_page.open()
    expect(iframe_page.page_heading).to_be_hidden()


# pop-up
def test_popup_positive(popup_page):
    popup_page.open()
    popup_page.open_popup()
    popup_page.check_checkbox()
    popup_page.send()
    expect(popup_page.result_text).to_have_text("select me or not")


def test_popup_negative(popup_page):
    popup_page.open()
    popup_page.open_popup()
    popup_page.send()
    expect(popup_page.result_text).to_have_text("None")
