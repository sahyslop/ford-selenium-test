BASE_URL = "https://www.briarwoodford.com"
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
	parser.addoption(
	"--headless",
	action="store_true",
	default=False,
	help="Run Chrome in headless mode",
	)
@pytest.fixture(scope="function")
def driver(request):
	options = Options()
	
	if request.config.getoption("--headless"):
		options.add_argument("--headless=new")
		options.add_argument("--no-sandbox")
		options.add_argument("--disable-dev-shm-usage")
	options.add_argument("--windows-size=1920,1080")
	options.add_argument("disable-notifications")
	options.add_argument("--ignore-certificate-errors")

	driver = webdriver.Chrome(options=options)
	driver.implicitly_wait(5)
	
	yield driver

	driver.quit()
