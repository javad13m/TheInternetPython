from selenium.webdriver.common.by import By

from Pages.BasePage import BasePage

class ABTestPage(BasePage):
    LINK = "https://the-internet.herokuapp.com/abtest"

    HEADER_ABTEST = (By.XPATH, "//div[@class='example']//h3")
    TEXT_ABTEST = (By.XPATH, "//div[@class='example']//p")

    def setup_method(self):
        self.abTestPage = ABTestPage(self.driver)

    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get("https://the-internet.herokuapp.com/abtest")

    def get_abtest_header_text(self):
        return self.get_element_text(self.HEADER_ABTEST)

    def get_abtest_text(self):
        return self.get_element_text(self.TEXT_ABTEST)