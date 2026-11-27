from playwright.sync_api import Page
from pages.base_page import BasePage


# Inputs
class InputPage(BasePage):
    URL = "https://www.qa-practice.com/elements/input/simple"

    def __init__(self, page: Page):
        super().__init__(page)
        self.text_string = page.locator("#id_text_string")
        self.result_text = page.locator("#result-text")
        self.error_text = page.locator("#error_1_id_text_string")

    def enter_and_submit(self, text: str):
        self.text_string.fill(text)
        self.text_string.press("Enter")


# Buttons
class ButtonPage(BasePage):
    URL = "https://www.qa-practice.com/elements/button/simple"

    def __init__(self, page: Page):
        super().__init__(page)
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def submit(self):
        self.submit_btn.click()


# Checkbox
class Checkbox(BasePage):
    URL = "https://www.qa-practice.com/elements/checkbox/single_checkbox"

    def __init__(self, page: Page):
        super().__init__(page)
        self.checkbox = page.locator("#id_checkbox_0")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def check_checkbox(self):
        self.checkbox.check()

    def submit(self):
        self.submit_btn.click()


# Select
class SelectPage(BasePage):
    URL = "https://www.qa-practice.com/elements/select/single_select"

    def __init__(self, page: Page):
        super().__init__(page)
        self.language_select = page.locator("#id_choose_language")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def select_language(self, language: str):
        self.language_select.select_option(language)

    def submit(self):
        self.submit_btn.click()


# New Tab
class NewTabPage(BasePage):
    URL = "https://www.qa-practice.com/elements/new_tab/link"

    def __init__(self, page: Page):
        super().__init__(page)
        self.new_page_link = page.locator("#new-page-link")

    def open_new_tab(self):
        with self.page.context.expect_page() as new_page_info:
            self.new_page_link.click()
        return new_page_info.value


# Text area
class TextareaPage(BasePage):
    URL = "https://www.qa-practice.com/elements/textarea/single"

    def __init__(self, page: Page):
        super().__init__(page)
        self.textarea = page.locator("#id_text_area")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def fill_textarea(self, text: str):
        self.textarea.fill(text)

    def submit(self):
        self.submit_btn.click()


# Alerts
class AlertPage(BasePage):
    URL = "https://www.qa-practice.com/elements/alert/prompt"

    def __init__(self, page: Page):
        super().__init__(page)
        self.click_btn = page.locator(".a-button")
        self.result_text = page.locator("#result-text")

    def trigger_prompt_and_accept(self, text: str):
        self.page.on("dialog", lambda dialog: dialog.accept(text))
        self.click_btn.click()


# Drag-n-Drop
class DragAndDropPage(BasePage):
    URL = "https://www.qa-practice.com/elements/dragndrop/boxes"

    def __init__(self, page: Page):
        super().__init__(page)
        self.draggable = page.locator("#rect-draggable")
        self.droppable = page.locator("#rect-droppable")

    def drag_to_target(self):
        self.draggable.drag_to(self.droppable)

    def drag_asied(self):
        box = self.draggable.bounding_box()
        self.page.mouse.move(box["x"] + box["width"] / 2, box["height"] / 2)
        self.page.mouse.down()
        self.page.mouse.move(box["x"] + 250, box["y"])
        self.page.mouse.up()


# Iframe
class IframePage(BasePage):
    URL = "https://www.qa-practice.com/elements/iframe/iframe_page"

    def __init__(self, page: Page):
        super().__init__(page)
        self.iframe = page.frame_locator("iframe")
        self.iframe_heading = self.iframe.locator("h1")
        self.page_heading = page.locator("h1", has_text="Album example")


# Pop-up
class PopupPage(BasePage):
    URL = "https://www.qa-practice.com/elements/popup/modal"

    def __init__(self, page: Page):
        super().__init__(page)
        self.launch_btn = page.get_by_role("button", name="Launch Pop-up")
        self.popup = page.locator("#content")
        self.checkbox = self.popup.locator("#id_checkbox_0")
        self.send_btn = self.popup.get_by_role("button", name="Send")
        self.result_text = page.locator("#result-text")

    def open_popup(self):
        self.launch_btn.click()

    def check_checkbox(self):
        self.checkbox.check()

    def send(self):
        self.send_btn.click()
