import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.driver_cache import DriverCacheManager


@pytest.fixture(scope='function')
def driver():
    custom_path = os.path.join(os.getcwd(), "drivers")
    cache_manager = DriverCacheManager(root_dir=custom_path)
    driver_path = ChromeDriverManager(cache_manager=cache_manager).install()

    service = ChromeService(executable_path=driver_path)

    chrome_options = ChromeOptions()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=chrome_options)  # type: ignore
    
    yield driver
    driver.quit()
