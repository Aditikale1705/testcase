class PropagationTab:
    def __init__(self, frame_locator):
        self.frame = frame_locator

    def wait_for_ready(self):
        """Wait until the iframe content is loaded before interacting."""
        self.frame.locator("#draggable").wait_for(state="visible")

    def draggable(self):
        return self.frame.locator("#draggable")

    def outer_droppable(self):
        return self.frame.locator("#droppable1")

    def inner_droppable(self):
        return self.frame.locator("#droppable2")

    def outer_text(self):
        return self.frame.locator("#droppable1 > p").first

    def inner_text(self):
        return self.frame.locator("#droppable2 > p").first

    def stop_propagation_checkbox(self):
        return self.frame.locator("#stop")

    def drag_to_inner(self):
        self.draggable().drag_to(self.inner_droppable())

    def drag_to_outer(self):
        self.draggable().drag_to(self.outer_droppable())

    def toggle_stop_propagation(self):
        self.stop_propagation_checkbox().click()

    def get_outer_text(self) -> str:
        return self.outer_text().inner_text().strip()

    def get_inner_text(self) -> str:
        return self.inner_text().inner_text().strip()

    def is_outer_highlighted(self) -> bool:
        cls = self.outer_droppable().get_attribute("class")
        return "ui-state-highlight" in (cls or "")

    def is_inner_highlighted(self) -> bool:
        cls = self.inner_droppable().get_attribute("class")
        return "ui-state-highlight" in (cls or "")