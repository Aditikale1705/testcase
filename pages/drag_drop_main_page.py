from pages.base_page import BasePage

URL = "https://www.globalsqa.com/demo-site/draganddrop/"

INTERACTION_LINKS = {
    "Sortable":        "https://www.globalsqa.com/demo-site/sorting/",
    "Drag And Drop":   "https://www.globalsqa.com/demo-site/draganddrop/",
    "Select Elements": "https://www.globalsqa.com/demo-site/select-elements/",
    "Draggable Boxes": "https://www.globalsqa.com/demo-site/draggableboxes/",
    "DropDown Menu":   "https://www.globalsqa.com/demo-site/select-dropdown-menu/",
}

WIDGET_LINKS = {
    "Tooltip":            "https://www.globalsqa.com/demo-site/tooltip/",
    "Sliders":            "https://www.globalsqa.com/demo-site/sliders/",
    "Spinner":            "https://www.globalsqa.com/demo-site/spinner/",
    "DatePicker":         "https://www.globalsqa.com/demo-site/datepicker/",
    "Progress Bar":       "https://www.globalsqa.com/demo-site/progress-bar/",
    "Dialog Boxes":       "https://www.globalsqa.com/demo-site/dialog-boxes/",
    "Auto Complete":      "https://www.globalsqa.com/demo-site/auto-complete/",
    "Accordion And Tabs": "https://www.globalsqa.com/demo-site/accordion-and-tabs/",
}

MISCELLANEOUS_LINKS = {
    "AlertBox":                           "https://www.globalsqa.com/demo-site/alertbox/",
    "Toolbar":                            "https://www.globalsqa.com/demo-site/toolbar/",
    "Sample Page Test":                   "https://www.globalsqa.com/samplepagetest/",
    "Frames And Windows":                 "https://www.globalsqa.com/demo-site/frames-and-windows/",
    "AngularJS Protractor Practice Site": "https://www.globalsqa.com/angularjs-protractor-practice-site/",
}


class DragDropMainPage(BasePage):

    def open(self):
        self.goto(URL)

    def get_photo_manager_frame(self):
        return self.page.frame_locator("iframe[src*='photo-manager']")

    def get_accepted_elements_frame(self):
        return self.page.frame_locator("iframe[src*='accepted-elements']")

    def get_propagation_frame(self):
        return self.page.frame_locator("iframe[src*='propagation']")