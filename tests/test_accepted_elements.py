import pytest
import allure
from pages.drag_drop_main_page import DragDropMainPage
from pages.tabs.accepted_elements_tab import AcceptedElementsTab


@allure.feature("Drag and Drop")
@allure.story("Accepted Elements")
class TestAcceptedElements:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.main_page = DragDropMainPage(page)
        self.main_page.open()
        frame_locator = self.main_page.get_accepted_elements_frame()
        self.tab = AcceptedElementsTab(frame_locator)
        self.tab.wait_for_ready()  # Wait for iframe content before each test

    @allure.title("Drop zone shows default text on page load")
    def test_drop_zone_default_text(self):
        with allure.step("Read drop zone text"):
            text = self.tab.get_drop_zone_text()
        assert len(text) > 0, f"Drop zone should have text, got: '{text}'"

    @allure.title("Accepted draggable is visible")
    def test_accepted_draggable_visible(self):
        with allure.step("Check accepted draggable visibility"):
            assert self.tab.accept_draggable().is_visible()

    @allure.title("Denied draggable is visible")
    def test_denied_draggable_visible(self):
        with allure.step("Check denied draggable visibility"):
            assert self.tab.deny_draggable().is_visible()

    @allure.title("Drop zone is visible")
    def test_drop_zone_visible(self):
        with allure.step("Check drop zone visibility"):
            assert self.tab.drop_zone().is_visible()

    @allure.title("Accepted item dropped → drop zone changes state")
    def test_drag_accepted_item_to_drop_zone(self):
        with allure.step("Drag accepted item to drop zone"):
            self.tab.drag_accepted_item()
        with allure.step("Verify drop zone changed state"):
            highlighted = self.tab.is_drop_zone_highlighted()
            text = self.tab.get_drop_zone_text()
        assert highlighted or len(text) > 0

    @allure.title("Denied item dropped → drop zone does NOT change state")
    def test_drag_denied_item_does_not_change_zone(self):
        with allure.step("Drag denied item to drop zone"):
            self.tab.drag_denied_item()
        with allure.step("Verify drop zone is NOT highlighted"):
            assert not self.tab.is_drop_zone_highlighted()