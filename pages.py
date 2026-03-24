from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import driver

BASE_URL = "https://briarwoodford.com"
TIMEOUT = 15 
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open (self, path = "/"):
        self.driver.get(BASE_URL + path)
        return self
    def title(self):
        return self.driver.title
    def current_url(self):
        return self.driver.current_url
    def find(self,by,value):
        return self.wait.until(
            EC.presence_of_element_located((by,value))
        )
    def find_clickable(self,by,value):
        return self.wait.until(
            EC.element_to_be_clickable((by,value))
        )
    def is_element_present(self,by,value, timeout=10):
        try:
            WebDriverWait(self,driver,timeout).until(
                EC.presence_of_leement_located((by,value))
            )
            return True
        except Exception:
                return False
class HomePage(BasePage):
    NAV_NEW = (By.PARTIAL_LINK_TEXT, "New") # tuple with two elements, first is the method to locate, second is the value to locate
    NAV_USED = (By.PARTIAL_LINK_TEXT, "Used") # partial_link_text finds any element with specified text
    NAV_SERVICE= (By.PARTIAL_LINK_TEXT, "Service")
    PHONE_LINK = (By.XPATH, "//a[starts-with(@href, 'tel:')]")
    LOGO = (By.CSS_SELECTOR, "img[src*='dealer-17694/logo']")
    def open(self):
        return super().open("/")
    def navigate_to_new_inventory(self):
        self.find_clickable(*self.NAV_NEW).click() # * unpacks tuple into two args
        return self
    def navigate_to_used_inventory(self):
        self.find_clickable(*self.NAV_USED).click()
        return self
    def get_phone_number(self):
        el = self.find(*self.PHONE_LINK)
        return el.get_attribute("href").replace("tel:","").strip()
    def logo_is_visible(self):
        try:
            self.find(By.CSS_SELECTOR, "img[src*='dealer-17694/logo']")
            return True
        except Exception:
            return False
class NewInventoryPage(BasePage):
    URL_PATH = "/searchnew.aspx"
    
    VEHICLE_CARDS = (By.CSS_SELECTOR, ".vehicle-card")
    VEHICLE_PRICE = (By.CSS_SELECTOR, ".price")
    VEHICLE_TITLE = (By.CSS_SELECTOR, ".vehicle-title")

    def open(self):
        return super().open(self.URL_PATH)
    def get_vehicle_cards(self):
        self.wait.until(EC.presence_of_all_elements_located(self.VEHICLE_CARDS))
        return self.driver.find_elements(*self.VEHICLE_CARDS)
    def vehicle_cards_present(self):
        try:
            self.wait.until(
                EC.presence_of_all_elements_located(self.VEHICLE_CARDS)
            )
            return True
        except Exception:
            return False
    def click_first_vehicle(self):
        cards = self.get_vehicle_cards()
        if not cards:
            raise AssertionError("No vehicle cards found")
        link = cards[0].find_element(By.CSS_SELECTOR, "a.vehicle-title")
        self.driver.execute_script("arguments[0].click();", link)
        return VehicleDetailPage(self.driver)
    
class UsedInventoryPage(BasePage):

    URL_PATH = "/searchused.aspx"

    VEHICLE_CARDS = (By.CSS_SELECTOR, ".vehicle-card")

    def open(self):
        return super().open(self.URL_PATH)

    def vehicle_cards_present(self):
        try:
            self.wait.until(
                EC.presence_of_all_elements_located(self.VEHICLE_CARDS)
            )
            return True
        except Exception:
            return False
    def get_vehicle_count(self):
        try:
            cards = self.driver.find_elements(*self.VEHICLE_CARDS)
            return len(cards)
        except Exception:
            return 0
class VehicleDetailPage(BasePage):
    VEHICLE_TITLE = (By.CSS_SELECTOR, "h1")
    PRICE         = (By.CSS_SELECTOR, ".price")
    IMAGE         = (By.CSS_SELECTOR, ".gallery img, .vehicle-image img")
    def title_is_present(self):
        return self.is_element_present(*self.VEHICLE_TITLE)
    def price_is_present(self):
        return self.is_element_present(*self.PRICE)
    def image_is_present(self):
        return self.is_element_present(*self.IMAGE)
    def get_price_text(self):
        el = self.find(*self.PRICE)
        return el.text.strip()