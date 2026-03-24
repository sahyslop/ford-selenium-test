from pages import HomePage

from selenium.webdriver.common.by import By

class TestHomePageLoads:
    def test_page_title_is_not_empty(self,driver):
        page = HomePage(driver).open()
        assert page.title() != "", "Page title is empty"
    def test_url_is_correct(self,driver):
        page = HomePage(driver).open()
        assert "briarwoodford.com" in page.current_url(),(
            f"Unexpected URL: {page.current_url()}"
        )
    def test_phone_number_is_present(self,driver):
        page = HomePage(driver).open()
        phone_number = page.get_phone_number()
        assert phone_number, "no phone number found on homepage"
        digits = [c for c in phone_number if c.isdigit()]
        assert len(digits) >= 10, "Phone number is not valid: {phone_number}"
    def test_logo_is_visible(self,driver):
        page = HomePage(driver).open()
        assert page.logo_is_visible(), "Logo is not visible on homepage"
    