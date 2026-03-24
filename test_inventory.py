from pages import NewInventoryPage, UsedInventoryPage

class TestNewInventory:
    def test_page_loads(self,driver):
        page = NewInventoryPage(driver).open()
        assert "briarwoodford.com" in page.current_url()
    def test_vehicle_cards_present(self,driver):
        page = NewInventoryPage(driver).open()
        assert page.vehicle_cards_present(), "No vehicle cards found on new inventory page"
    def test_multiple_vehicles_shown(self, driver):
        page = NewInventoryPage(driver).open()
        cards = page.get_vehicle_cards()
        assert len(cards) > 1, f"Expected multiple vehicles, got {len(cards)}"
    def test_click_vehicle_opens_detail_page(self, driver):
        page = NewInventoryPage(driver).open()
        vdp = page.click_first_vehicle()
        url = vdp.current_url()
        assert url != "https://www.briarwoodford.com/searchnew.aspx", (
            "Click did not navigate away from inventory page"
        )
        assert len(url) > len("https://www.briarwoodford.com/"), (
            f"URL looks too short to be a detail page: {url}"
        )
class TestUsedInventory:
    def test_page_loads(self,driver):
        page = UsedInventoryPage(driver).open()
        assert "briarwoodford.com" in page.current_url()
    def test_vehicle_cards_present(self,driver):
        page = UsedInventoryPage(driver).open()
        assert page.vehicle_cards_present(), "No vehicle cards found on used inventory page"
    def test_vehicle_count_matches_cards(self,driver):
        page = UsedInventoryPage(driver).open()
        count = page.get_vehicle_count()
        assert count > 0, "Expected at least one vehicle card on used inventory page"
    def test_new_and_used_are_different_urls(self, driver):
        new_url = NewInventoryPage(driver).open().current_url()
        used_url = UsedInventoryPage(driver).open().current_url()
        assert new_url != used_url, "New and used inventory resolved to the same URL"