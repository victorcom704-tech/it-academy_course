import pytest
from playwright.sync_api import Page
from pages.elements_page import (
    InputPage,
    ButtonPage,
    Checkbox,
    SelectPage,
    NewTabPage,
    TextareaPage,
    AlertPage,
    DragAndDropPage,
    IframePage,
    PopupPage,
)


@pytest.fixture
def input_page(page: Page):
    return InputPage(page)


@pytest.fixture
def button_page(page: Page):
    return ButtonPage(page)


@pytest.fixture
def checkbox_page(page: Page):
    return Checkbox(page)


@pytest.fixture
def select_page(page: Page):
    return SelectPage(page)


@pytest.fixture
def new_tab_page(page: Page):
    return NewTabPage(page)


@pytest.fixture
def textarea_page(page: Page):
    return TextareaPage(page)


@pytest.fixture
def alert_page(page: Page):
    return AlertPage(page)


@pytest.fixture
def drag_and_drop_page(page: Page):
    return DragAndDropPage(page)


@pytest.fixture
def iframe_page(page: Page):
    return IframePage(page)


@pytest.fixture
def popup_page(page: Page):
    return PopupPage(page)
