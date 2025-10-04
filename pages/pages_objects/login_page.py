from playwright.sync_api import Page
from assertions.login_assertions import LoginAssertions
from config.config import Config
from ..element_locators.login_locators import LoginLocators


class LoginPage:
    """登录页面对象"""

    def __init__(self, page: Page):
        self.page = page
        self.locators = LoginLocators()
        self.assertions = LoginAssertions(page)

    def open(self):
        """打开登录页面"""
        self.page.goto(Config.LOGIN_URL)
        return self

    def input_username(self, username: str):
        """输入用户名"""
        self.page.fill(self.locators.USERNAME_INPUT, username)
        return self

    def input_password(self, password: str):
        """输入密码"""
        self.page.fill(self.locators.PASSWORD_INPUT, password)
        return self

    def input_verify_code(self, verify_code: str = "8888"):
        """输入验证码"""
        self.page.fill(self.locators.VERIFY_CODE_INPUT, verify_code)
        return self

    def click_login(self):
        """点击登录按钮"""
        self.page.click(self.locators.LOGIN_BUTTON)

    def click_forget_password(self):
        """点击忘记密码"""
        self.page.click(self.locators.FORGET_PASSWORD_LINK)

    def click_register(self):
        """点击立即注册"""
        self.page.click(self.locators.REGISTER_LINK)

    def login(self, username: str, password: str, verify_code: str = "8888"):
        """完整的登录流程"""
        (self.input_username(username)
         .input_password(password)
         .input_verify_code(verify_code)
         .click_login())

    def verify_login_success(self):
        """验证登录成功"""
        self.assertions.assert_login_success()
        return self

    def verify_login_failed(self, error_type="general"):
        """验证登录失败"""
        self.assertions.assert_login_failed(error_type)
        return self

    def verify_login_form_displayed(self):
        """验证登录表单显示"""
        self.assertions.assert_login_form_visible()
        return self