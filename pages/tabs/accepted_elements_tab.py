class AcceptedElementsTab:
    def __init__(self, frame_locator):
        self.frame = frame_locator

    def accept_draggable(self):     # Draggable
        return self.frame.locator("#draggable")

    def deny_draggable(self):       # Not draggable
        return self.frame.locator("#draggable2")

    def drop_zone(self):
        return self.frame.locator("#droppable")

    def drop_zone_text(self):
        return self.frame.locator("#droppable p")

    def drag_accepted_item(self):
        self.accept_draggable().drag_to(self.drop_zone())  # FIX: was accept_draggable() (missing self.) and self.drop_zone (missing parentheses)

    def drag_denied_item(self):
        self.deny_draggable().drag_to(self.drop_zone())

    def get_drop_zone_text(self) -> str:
        return self.drop_zone_text().inner_text().strip()

    def is_drop_zone_highlighted(self) -> bool:
        class_attr = self.drop_zone().get_attribute("class")
        return "ui-state-highlight" in (class_attr or "")