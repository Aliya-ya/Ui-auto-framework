# assertions/login_assertions.py
from .base_assertions import BaseAssertions
from playwright.sync_api import expect


class LoginAssertions(BaseAssertions):
    """登录相关断言"""

    def assert_login_success(self, timeout: int = 10000):
        """断言登录成功 - 使用Playwright的expect"""
        try:
            # 使用expect等待"我的商城"出现
            expect(self.page.locator("text=我的商城")).to_be_visible(timeout=timeout)
            print("使用expect成功验证'我的商城'元素可见")
            success_found = True
        except Exception as e:
            print(f"expect等待失败: {e}")
            success_found = False

        # 检查是否离开了登录页面
        login_page_gone = "login" not in self.page.url.lower()

        assert success_found and login_page_gone, (
            f"登录失败。找到'我的商城': {success_found}, 离开登录页: {login_page_gone}"
        )

    def assert_login_failed(self, error_type="general"):
        """断言登录失败"""
        error_messages = {
            "general": "用户名或密码错误",
            "verify_code": "验证码错误",
            "account_not_exist": "账号不存在"
        }

        expected_error = error_messages.get(error_type, "用户名或密码错误")

        # 检查错误提示
        error_found = self.page.is_visible(f"text={expected_error}")

        # 或者检查是否还在登录页面
        still_on_login_page = "login" in self.page.url.lower()

        assert error_found or still_on_login_page, (
            f"应该显示错误提示 '{expected_error}' 或停留在登录页面。"
            f"当前URL: {self.page.url}"
        )

    def assert_login_form_visible(self):
        """断言登录表单可见"""
        form_elements = ["#username", "input[type='password']", "#verify_code"]
        for element in form_elements:
            self.assert_element_visible(
                element,
                f"登录表单元素 '{element}' 应该可见"
            )

    def assert_login_form_not_visible(self):
        """断言登录表单不可见"""
        form_elements = ["#username", "input[type='password']", "#verify_code"]
        for element in form_elements:
            self.assert_element_not_visible(
                element,
                f"登录成功后，表单元素 '{element}' 应该不可见"
            )

    def assert_redirected_to_home(self):
        """断言跳转到首页"""
        home_indicators = [
            "text=我的商城",
            "text=首页",
        ]

        home_found = any(self.page.is_visible(selector) for selector in home_indicators)
        assert home_found, "登录后应该跳转到首页"
