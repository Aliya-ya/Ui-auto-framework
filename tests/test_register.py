import pytest

from assertions.register_assertions import RegisterAssertions
from data.register_data import RegistertestData


class TestRegister:
    """注册测试"""

    @allure.step("注册操作")
    @pytest.mark.parametrize("test_data", RegistertestData.get_all_test_cases())
    def test_register_all_cases(self, register_page, test_data):
        """测试所有注册场景"""
        print(f"测试: {test_data.description}")

        register_page.open()
        register_page.register(
            phone=test_data.phone,
            image_code=test_data.image_code,
            password=test_data.password,
            confirm_password=test_data.confirm_password,
            referrer_phone=test_data.referrer_phone
        )

        register_page.page.wait_for_timeout(3000)
        register_assertions = RegisterAssertions(register_page.page)
        if test_data.expected_result == "success":
            register_assertions.assert_register_success()
            print("注册成功")
        else:
            register_assertions.assert_register_failed()
            print("注册失败验证通过")
