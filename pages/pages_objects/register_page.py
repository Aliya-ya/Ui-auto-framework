from playwright.sync_api import Page

from config.config import Config
from ..element_locators.register_locators import RegisterLocators


class RegisterPage:
    """ 注册页面对象 """

    def __init__(self, page: Page):
        self.page = page
        self.locators = RegisterLocators()

    def open(self):
        """ 打开注册页面 """
        self.page.goto(Config.REGISTER_URL)
        # 等待关键元素加载
        self.page.wait_for_selector(self.locators.PHONE_INPUT, timeout=1000)
        return self

    def input_phone(self, phone: str):
        """ 输入手机号码 """
        self.page.fill(self.locators.PHONE_INPUT, phone)
        return self

    def input_image_code(self, image_code: str = '8888'):
        """ 输入图像验证码 """
        self.page.fill(self.locators.IMAGE_CODE_INPUT, image_code)
        return self

    def input_password(self, password: str):
        """ 设置密码 """
        self.page.fill(self.locators.PASSWORD_INPUT, password)
        return self

    def input_confirm_password(self, password2: str):
        """ 确认密码 """
        self.page.fill(self.locators.CONFIRM_PASSWORD_INPUT, password2)
        return self

    def input_referrer_phone(self, referrer_phone: str):
        """输入推荐人手机号"""
        if referrer_phone and referrer_phone.strip():  # 检查非空且非纯空格
            self.page.fill(self.locators.REFERRER_PHONE_INPUT, referrer_phone.strip())
        return self

    def click_register(self):
        """ 点击注册按钮 """
        self.page.click(self.locators.REGISTER_BUTTON_CSS)
        return self

    def register(self, phone: str, password: str, confirm_password: str, image_code: str = '8888',
                 referrer_phone: str = None):
        """ 完整的注册流程"""
        (self.input_phone(phone)
         .input_image_code(image_code)
         .input_password(password)
         .input_confirm_password(confirm_password)
         .input_referrer_phone(referrer_phone)
         .click_register())
        return self

    def get_error_message(self):
        """ 获取错误提示信息 """
        try:
            error_element = self.page.locator(self.locators.ERROR_POPUP_TITLE)
            if error_element.count() > 0:
                return error_element.first.text_content().strip()
        except:
            pass
        return None

    def get_success_message(self):
        """ 获取成功提示信息 """
        try:
            success_element = self.page.locator(self.locators.SUCCESS_POPUP_CONTENT)
            if success_element.count() > 0:
                return success_element.first.text_content().strip()
        except:
            pass
        return None

    def is_register_successful(self):
        """ 判断注册是否成功 """
        # 检查成功消息或页面跳转
        success_msg = self.get_success_message()
        if success_msg:
            return True

        # 检查是否离开了注册页面
        if "reg" not in self.page.url.lower() and "login" not in self.page.url.lower():
            return True
        return False
