from playwright.sync_api import Page, expect

# input_positive
# def test_input_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/input/simple")
#     text_string = page.locator("#id_text_string")
#     text_string.fill("Hello_world")
#     text_string.press("Enter")
#     expect(page.locator("#result-text")).to_have_text("Hello_world")

# input_negative
# def test_input_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/input/simple")
#     text_string = page.locator("#id_text_string")
#     text_string.fill("Hello world!")
#     text_string.press("Enter")
#     expect(page.locator("#error_1_id_text_string")).to_have_text(
#         "Enter a valid string consisting of letters, numbers, underscores or hyphens."
#     )


# buttons_positive
# def test_button_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/button/simple")
#     button = page.locator("#submit-id-submit")
#     expect(button).to_have_text("Click")
#     button.click()
#     expect(page.locator("#result-text")).to_have_text("Submitted")


# button_negative
# def test_button_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/button/simple")
#     expect(page.locator("#result-text")).to_be_hidden()


# checkbox_positive
# def test_checkbox_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/checkbox/single_checkbox")
#     page.locator("#id_checkbox_0").check()
#     page.locator("#submit-id-submit").click()
#     expect(page.locator("#result-text")).to_have_text("select me or not")


# checkbox_negative
# def test_checkbox_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/checkbox/single_checkbox")
#     page.locator("#submit-id-submit").click()
#     expect(page.locator("#result-text")).to_be_hidden()


# select_positive
# def test_select_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/select/single_select")
#     page.locator("#id_choose_language").select_option("Python")
#     page.locator("#submit-id-submit").click()
#     expect(page.locator("#result-text")).to_have_text("Python")


# select_negative
# def test_select_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/select/single_select")
#     page.locator("#submit-id-submit").click()
#     expect(page.locator("#result-text")).to_be_hidden()


# newtab_positive
# def test_newtab_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/new_tab/link")
#     with page.context.expect_page() as new_page_info:
#         page.locator("#new-page-link").click()
#     new_page = new_page_info.value
#     expect(new_page).to_have_url(
#         "https://www.qa-practice.com/elements/new_tab/new_page"
#     )
#     expect(new_page.locator("#result-text")).to_have_text(
#         "I am a new page in a new tab"
#     )


# newtab_negative
# def test_newtab_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/new_tab/link")
#     assert len(page.context.pages) == 1


# textarea_positive
# def test_textarea_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/textarea/single")
#     page.locator("#id_text_area").fill("Hello world!")
#     page.locator("#submit-id-submit").click()
#     expect(page.locator("#result-text")).to_have_text("Hello world!")

# textarea_negative
# def test_textarea_negative(page: Page):
#     page.goto('https://www.qa-practice.com/elements/textarea/single')
#     page.locator("#submit-id-submit").click()
#     expect(page.locator("#result-text")).to_be_hidden()


# alerts_posititve
# def test_alerts_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/alert/prompt")
#     page.on("dialog", lambda dialog: dialog.accept("Hello world!"))
#     page.locator(".a-button").click()
#     expect(page.locator("#result-text")).to_have_text("Hello world!")


# alerts_negative
# def test_alert_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/alert/prompt")
#     page.on("dialog", lambda dialog: dialog.accept(""))
#     page.locator(".a-button").click()
#     expect(page.locator("#result-text")).to_have_text("You entered nothing")


# drag-n-drop-positive
# def test_drag_and_drop_posititve(page: Page):
#     page.goto("https://www.qa-practice.com/elements/dragndrop/boxes")
#     page.locator("#rect-draggable").drag_to(page.locator("#rect-droppable"))
#     expect(page.locator("#rect-droppable")).to_contain_text("Dropped!")


# drag-n-drop-negative
# def test_drag_and_drop_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/dragndrop/boxes")
#     draggable = page.locator("#rect-draggable")
#     box = draggable.bounding_box()

#     page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
#     page.mouse.down()
#     page.mouse.move(box["x"] + 250, box["y"])
#     page.mouse.up()

#     expect(page.locator("#rect-droppable")).not_to_contain_text("Dropped!")


# iframe_positive
# def test_iframe_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/iframe/iframe_page")
#     iframe = page.frame_locator("iframe")
#     expect(iframe.locator("h1")).to_have_text("Album example")


# iframe_negative
# def test_iframe_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/iframe/iframe_page")
#     expect(page.locator("h1", has_text="Album example")).to_be_hidden()


# pop-up-positive
# def test_popup_positive(page: Page):
#     page.goto("https://www.qa-practice.com/elements/popup/modal")
#     page.locator('#content > button').click()
#     popup = page.locator('#content')
#     checkbox = popup.locator('#id_checkbox_0')
#     checkbox.check()
#     button = popup.get_by_role('button', name='Send')
#     button.click()
#     expect(page.locator('#result-text')).to_have_text('select me or not')


# pop-up-negative
# def test_popup_negative(page: Page):
#     page.goto("https://www.qa-practice.com/elements/popup/modal")
#     page.get_by_role("button", name="Launch Pop-Up").click()
#     popup = page.locator("#content")
#     button = popup.get_by_role("button", name="Send")
#     button.click()
#     expect(page.locator("#result-text")).to_have_text("None")
