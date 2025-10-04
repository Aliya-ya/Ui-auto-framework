from playwright.sync_api import Page


class HomePage:
    """首页/登录后页面对象"""

    def __init__(self, page: Page):
        self.page = page

    def is_login_successful(self):
        """通过'我的商城'元素判断登录是否成功"""
        my_mall_selectors = [
            "text=我的商城",
            "a[href*='/Home/User/index.html']",
            ".index"  # 我的商城的class
        ]

        for selector in my_mall_selectors:
            if self.page.is_visible(selector):
                print(f"找到登录成功元素: {selector}")
                return True
        return False
