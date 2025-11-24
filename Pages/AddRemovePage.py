from selenium.webdriver.common.by import By

from Pages.BasePage import BasePage

class AddRemovePage(BasePage):
    LINK = "https://the-internet.herokuapp.com/add_remove_elements/"

    BUTTON_ADD_ELEMENT = (By.XPATH, "//button[not(@class='added-manually')]")
    DELETE_BUTTONS = (By.XPATH, "//button[@class='added-manually']")

    def click_add_button(self):
        self.click_on(self.BUTTON_ADD_ELEMENT)

    def delete_all_buttons(self):
        self.click_on_multiple(self.DELETE_BUTTONS)