from Pages.AddRemovePage import AddRemovePage
from Tests.test_base import BaseTest


class TestABTest(BaseTest):
    addRemovePage = None

    def setup_method(self):
        global addRemovePage
        addRemovePage = AddRemovePage(self.driver)
        self.driver.get(addRemovePage.LINK)

    def test_add_button(self):
        global addRemovePage
        addRemovePage.click_add_button()
        assert addRemovePage.is_visible(addRemovePage.DELETE_BUTTONS)

    def test_delete_all_buttons(self):
        global addRemovePage
        for i in range(0, 10):
            addRemovePage.click_add_button()
        addRemovePage.delete_all_buttons()
        assert not addRemovePage.exist(addRemovePage.DELETE_BUTTONS)