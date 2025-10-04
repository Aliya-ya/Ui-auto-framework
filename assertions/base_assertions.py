# assertions/base_assertions.py
from playwright.sync_api import Page


class BaseAssertions:
    """基础断言类"""

    def __init__(self, page: Page):
        self.page = page

    def assert_element_visible(self, selector: str, message: str = None):
        """断言元素可见"""
        if not message:
            message = f"元素 '{selector}' 应该可见"
        assert self.page.is_visible(selector), message

    def assert_element_not_visible(self, selector: str, message: str = None):
        """断言元素不可见"""
        if not message:
            message = f"元素 '{selector}' 应该不可见"
        assert not self.page.is_visible(selector), message

    def assert_url_contains(self, text: str, message: str = None):
        """断言URL包含特定文本"""
        if not message:
            message = f"URL应该包含 '{text}'，当前URL: {self.page.url}"
        assert text in self.page.url, message

    def assert_url_not_contains(self, text: str, message: str = None):
        """断言URL不包含特定文本"""
        if not message:
            message = f"URL不应该包含 '{text}'，当前URL: {self.page.url}"
        assert text not in self.page.url, message

    def assert_title_contains(self, text: str, message: str = None):
        """断言标题包含特定文本"""
        title = self.page.title()
        if not message:
            message = f"页面标题应该包含 '{text}'，当前标题: {title}"
        assert text in title, message

    def assert_text_exists(self, text: str, message: str = None):
        """断言页面中存在文本"""
        if not message:
            message = f"页面中应该存在文本 '{text}'"
        assert self.page.is_visible(f"text={text}"), message

    def assert_text_not_exists(self, text: str, message: str = None):
        """断言页面中不存在文本"""
        if not message:
            message = f"页面中不应该存在文本 '{text}'"
        assert not self.page.is_visible(f"text={text}"), message