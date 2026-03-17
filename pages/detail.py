from selenium.webdriver.common.by import By
from pages.basepage import BasePage


class DetailPage(BasePage):

    # 定义页面元素的定位器

    BUTTON_4XL = (By.XPATH, "//div[@class='h-col product-detail-list']/div[@class='sku-select']/ul[@class='h-clearfix sku-select-sizes']/li[text()='4XL']")
    Text_size = (By.XPATH, "//div[@class='h-col product-detail-list']/div[@class='sku-select']/label[2]/span")

    def __init__(self, driver):
        super().__init__(driver)

    def open_detail(self, url):
        self.open(url)

    def click_4xl(self):
        self.click(self.BUTTON_4XL) # type: ignore
    
    def size_text(self):
        return self.get_text(self.Text_size) # type: ignore
