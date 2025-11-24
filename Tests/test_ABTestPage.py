import pytest

from Pages.ABTestPage import ABTestPage
from Tests.test_base import BaseTest


class TestABTest(BaseTest):
    abTestPage = None

    def setup_method(self):
        global abTestPage
        abTestPage = ABTestPage(self.driver)
        self.driver.get(abTestPage.LINK)

    def test_abtest_header_text(self):
        global abTestPage
        assert abTestPage.get_abtest_header_text() == "A/B Test Control" or abTestPage.get_abtest_header_text() == "A/B Test Variation 1"

    def test_abtest_text(self):
        global abTestPage
        assert abTestPage.get_abtest_text() == "Also known as split testing. This is a way in which businesses are able to simultaneously test and learn different versions of a page to see which text and/or functionality works best towards a desired outcome (e.g. a user action such as a click-through)."