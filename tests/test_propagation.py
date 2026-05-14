import pytest
import allure
from pages.drag_drop_main_page import DragDropMainPage
from pages.tabs.propagation_tab import PropagationTab


@allure.feature("Drag and Drop")
@allure.story("Propagation")
class TestPropagation:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.main_page = DragDropMainPage(page)
        self.main_page.open()
        frame_locator = self.main_page.get_propagation_frame()
        self.tab = PropagationTab(frame_locator)
        self.tab.wait_for_ready()  # Wait for iframe content before each test

    @allure.title("Draggable element is visible")
    def test_draggable_is_visible(self):
        assert self.tab.draggable().is_visible()

    @allure.title("Outer droppable is visible")
    def test_outer_droppable_visible(self):
        assert self.tab.outer_droppable().is_visible()

    @allure.title("Inner droppable is visible")
    def test_inner_droppable_visible(self):
        assert self.tab.inner_droppable().is_visible()

    @allure.title("Stop propagation checkbox is present")
    def test_stop_propagation_checkbox_exists(self):
        assert self.tab.stop_propagation_checkbox().is_visible()

    @allure.title("Drag to inner zone → both inner and outer highlighted")
    def test_drag_to_inner_highlights_both(self):
        with allure.step("Drag to inner droppable"):
            self.tab.drag_to_inner()
        with allure.step("Both zones should be highlighted"):
            assert self.tab.is_inner_highlighted(), "Inner should be highlighted"
            assert self.tab.is_outer_highlighted(), "Outer should also be highlighted"

    @allure.title("Drag to outer zone only → outer highlighted")
    def test_drag_to_outer_only(self):
        with allure.step("Drag to outer droppable"):
            self.tab.drag_to_outer()
        assert self.tab.is_outer_highlighted()

    @allure.title("Stop propagation ON → only inner highlights")
    def test_stop_propagation_enabled(self):
        with allure.step("Enable stop propagation"):
            self.tab.toggle_stop_propagation()
        with allure.step("Drag to inner"):
            self.tab.drag_to_inner()
        assert self.tab.is_inner_highlighted(), "Inner should be highlighted"
        assert not self.tab.is_outer_highlighted(), "Outer should NOT be highlighted"