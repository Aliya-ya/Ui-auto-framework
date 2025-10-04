from playwright.sync_api import Page, expect


class BasePage:
    """页面基类"""

    def __init__(self, page: Page):
        self.page = page

    def wait_for_selector(self, selector, timeout=10000):
        """等待元素出现"""
        return self.page.wait_for_selector(selector, timeout=timeout)

    def click(self, selector):
        """点击元素"""
        self.page.click(selector)

    def fill(self, selector, text):
        """填充文本"""
        self.page.fill(selector, text)

    def should_contain_text(self, text):
        """验证页面包含文本"""
        expect(self.page).to_have_text(text)