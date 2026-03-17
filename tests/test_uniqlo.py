import pytest
from pages.detail import DetailPage

def test1(driver):
    page = DetailPage(driver)
    page.open_detail(url="https://www.uniqlo.cn/product-detail.html?productCode=u0000000067702")
    page.click_4xl()
    text = page.size_text()
    assert '4XL' in text , f"实际值为{text},预期值为{'4XL'}"