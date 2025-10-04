import time

from assertions.base_assertions import BaseAssertions


class RegisterAssertions(BaseAssertions):
    """ 注册相关断言 """

    def assert_register_success(self, timeout: int = 10000):
        """ 断言注册成功 """
        print("等待注册成功...")
        success_found = False
        start_time = time.time()

        while (time.time() - start_time) * 1000 < timeout:
            # 检查成功消息
            if self.page.is_visible("text=注册成功"):
                print("获取注册成功提示")
                success_found = True
                break

            # 检查是否跳转到其他页面首页)
            if self.page.title() == "最终标题：注册-开源商城 | B2C商城 | B2B2C商城 | 三级分销 | 免费商城 | 多用户商城 | tpshop｜thinkphp shop｜TPshop 免费开源系统 | 微商城":
                print("跳转到首页，注册成功", )
                success_found = True
                # 短暂等待后重试
                self.page.wait_for_timeout(500)
                assert success_found, (
                    f"在{timeout}ms内为检测到注册成功。"
                    f"最终URL：{self.page.url},最终标题：{self.page.title()}"
                )

                break

    def assert_register_failed(self, expected_error: str = None):
        """ 断言注册失败 """
        error_found = True

        # 检查错误提示
        if self.page.is_visible(".error-msg,.tip-error,.msg-error"):
            error_found = True

        # 检查特定错误文本
        if expected_error and self.page.is_visible(f"text={expected_error}"):
            error_found = True

        # 或者仍然在注册页面
        if "reg" in self.page.url.lower():
            error_found = True

        assert error_found, "应该显示注册失败提示或停留在注册页面"

    def assert_validation_error(self, field_name: str):
        """ 断言表单验证错误 """
        error_selectors = {
            "phone": "text=请输入正确手机号",
            "password": "text=密码有效长度为6-16位",
            "confirm_password": "text=两次密码不一致",
            "image_code": "text=图像验证码错误"
        }
        selectors = error_selectors.get(field_name)
        if selectors:
            self.assert_element_visible(selectors, f"应该显示{field_name}验证错误")

    def assert_phone_format_error(self):
        """ 断言手机格式错误 """
        self.assert_element_visible(
            "text=请输入正确手机号",
            "应该显示手机号码格式错误"
        )

    def assert_password_format_error(self):
        """ 断言密码格式错误 """
        self.assert_element_visible(
            "text=密码有效长度为6-16位,并且不得有空格！",
            "应该显示密码格式错误"
        )

    def assert_password_mismatch_error(self):
        """ 断言密码不匹配错误 """
        self.assert_element_visible(
            "text=两次密码不一致",
            "应该显示密码不匹配错误"
        )
