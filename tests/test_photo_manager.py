import pytest
import allure
from pages.drag_drop_main_page import DragDropMainPage
from pages.tabs.photo_manager_tab import PhotoManagerTab


@allure.feature("Drag and Drop")
@allure.story("Photo Manager")
class TestPhotoManager:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.main_page = DragDropMainPage(page)
        self.main_page.open()
        frame_locator = self.main_page.get_photo_manager_frame()
        self.tab = PhotoManagerTab(frame_locator)
        self.tab.wait_for_ready()  # Wait for iframe content before each test

    @allure.title("Trash zone is visible on page load")
    def test_trash_zone_is_visible(self):
        with allure.step("Check trash zone is displayed"):
            assert self.tab.is_trash_visible(), "Trash zone should be visible"

    @allure.title("Gallery contains photos on page load")
    def test_gallery_has_photos(self):
        with allure.step("Count gallery items"):
            count = self.tab.count_gallery_item()
        assert count > 0, f"Expected photos in gallery, got {count}"

    @allure.title("Trash is empty on page load")
    def test_trash_is_empty_initially(self):
        with allure.step("Count items in trash"):
            count = self.tab.count_trash_item()
        assert count == 0, f"Trash should be empty initially, got {count}"

    @allure.title("Drag first photo to trash")
    def test_drag_first_photo_to_trash(self):
        with allure.step("Drag first photo to trash"):
            self.tab.drag_photo_to_trash(photo_index=0)
        with allure.step("Verify item is in trash"):
            assert self.tab.count_trash_item() == 1

    @allure.title("Drag second photo to trash")
    def test_drag_second_photo_to_trash(self):
        with allure.step("Drag second photo to trash"):
            self.tab.drag_photo_to_trash(photo_index=1)
        with allure.step("Verify item is in trash"):
            assert self.tab.count_trash_item() >= 1

    @allure.title("Drag multiple photos to trash sequentially")
    def test_drag_multiple_photos_to_trash(self):
        with allure.step("Get total gallery count"):
            total = self.tab.count_gallery_item()
        with allure.step("Drag all photos"):
            for _ in range(total):
                self.tab.drag_photo_to_trash(photo_index=0)
        with allure.step("All photos should be in trash"):
            assert self.tab.count_trash_item() == total