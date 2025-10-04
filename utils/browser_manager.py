from playwright.sync_api import sync_playwright
from config.config import Config


class BrowserManager:
    """浏览器管理"""

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None

    def start_browser(self):
        """启动浏览器"""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright[Config.BROWSER].launch(
            headless=Config.HEADLESS,
            slow_mo=Config.SLOW_MO
        )
        self.context = self.browser.new_context()
        return self.context.new_page()

    def close_browser(self):
        """关闭浏览器"""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()