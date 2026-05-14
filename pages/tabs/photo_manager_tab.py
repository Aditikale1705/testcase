class PhotoManagerTab:
    def __init__(self, frame_locator):
        self.frame = frame_locator

    def wait_for_ready(self):
        """Wait until the iframe content is loaded before interacting."""
        self.frame.locator("#gallery").wait_for(state="visible")

    def trash_zone(self):
        return self.frame.locator("#trash")

    def gallery_items(self):
        return self.frame.locator("#gallery li")

    def gallery_item_by_index(self, index: int):
        return self.frame.locator("#gallery li").nth(index)

    def trash_items(self):
        return self.frame.locator("#trash li")

    def drag_photo_to_trash(self, photo_index: int = 0):
        source = self.gallery_item_by_index(photo_index)
        target = self.trash_zone()
        source.drag_to(target)

    def count_gallery_item(self) -> int:
        return self.gallery_items().count()

    def count_trash_item(self) -> int:
        return self.trash_items().count()

    def is_trash_visible(self) -> bool:
        return self.trash_zone().is_visible()