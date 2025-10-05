import pytest
from data.login_data import TestData


class TestLogin:

    @allure.step("登录操作")
    @pytest.mark.parametrize("test_data", [
        TestData.SUCCESS_LOGIN,
        TestData.INVALID_CREDENTIALS,
        TestData.INVALID_VERIFY_CODE,
        TestData.EMPTY_PASSWORD,
        TestData.EMPTY_USERNAME
    ])
    def test_login_all_scenarios(self, login_page, test_data):
        """测试所有登录场景"""
        print(
            f"   用户名: {test_data.username}, 密码: {test_data.password}, 验证码: {test_data.verify_code}, 预期: {test_data.description}")

        # 执行登录
        login_page.open().login(test_data.username, test_data.password, test_data.verify_code)

        # 验证结果
        if test_data.description == "success":
            login_page.verify_login_success()
            print("成功登录验证通过")
        elif test_data.description == "failure":
            login_page.verify_login_failed()
            print("登录失败验证通过")
        elif test_data.description == "validation_error":
            # 验证仍然在登录页面
            assert "login" in login_page.page.url.lower(), "验证错误时应停留在登录页面"
            print("表单验证错误验证通过")
