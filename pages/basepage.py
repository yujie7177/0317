from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

class BasePage:
    
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # 默认显式等待 10 秒
        
    def open(self, url: str):
        """打开指定 URL"""
        self.driver.get(url)

    def find_element(self, locator: tuple):
        """
        使用显式等待查找单个元素
        :param locator: 定位器，如 (By.NAME, "q")
        :return: WebElement
        """
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise NoSuchElementException(f"元素未找到: {locator}")

    def find_elements(self, locator: tuple):
        """查找多个元素"""
        try:
            return self.wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            return []

    def click(self, locator: tuple):
        """点击元素"""
        element = self.find_element(locator)
        element.click()

    def type_text(self, locator: tuple, text: str):
        """在输入框中输入文本"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        
    def get_text(self, locator: tuple):
        """获取文本"""
        element = self.find_element(locator)
        return element.text

    def get_title(self) -> str:
        """获取当前页面标题"""
        return self.driver.title

    def is_element_displayed(self, locator: tuple) -> bool:
        """判断元素是否可见"""
        try:
            return self.find_element(locator).is_displayed()
        except:
            return False

    def wait_for_url_contains(self, keyword: str, timeout: int = 10):
        """等待 URL 包含某个关键词"""
        self.wait.until(EC.url_contains(keyword))

    def take_screenshot(self, filename: str = "screenshot.png"):
        """截图并保存"""
        self.driver.save_screenshot(filename)
        print(f"截图已保存: {filename}")