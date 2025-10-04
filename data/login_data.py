# data/login_data.py
from dataclasses import dataclass
from typing import List


@dataclass
class LoginData:
    """登录测试数据"""
    username: str
    password: str
    verify_code: str = "8888"
    expected_result: str = "success"  # success, failure, validation_error
    description: str = ""


class TestData:
    """测试数据集合"""

    # 成功登录用例
    SUCCESS_LOGIN = LoginData(
        username="18408287846",
        password="123456",
        verify_code="8888",
        expected_result="success",
        description="有效凭据登录"
    )

    # 失败登录用例
    INVALID_CREDENTIALS = LoginData(
        username="wrong_user",
        password="wrong_password",
        verify_code="8888",
        expected_result="failure",
        description="错误用户名密码"
    )

    INVALID_VERIFY_CODE = LoginData(
        username="test_user@example.com",
        password="correct_password",
        verify_code="9999",
        expected_result="failure",
        description="错误验证码"
    )

    # 空数据用例
    EMPTY_USERNAME = LoginData(
        username="",
        password="correct_password",
        verify_code="8888",
        expected_result="validation_error",
        description="用户名为空"
    )

    EMPTY_PASSWORD = LoginData(
        username="test_user@example.com",
        password="",
        verify_code="8888",
        expected_result="validation_error",
        description="密码为空"
    )

    # 获取所有测试数据
    @classmethod
    def get_all_test_cases(cls) -> List[LoginData]:
        return [
            cls.SUCCESS_LOGIN,
            cls.INVALID_CREDENTIALS,
            cls.INVALID_VERIFY_CODE,
            cls.EMPTY_USERNAME,
            cls.EMPTY_PASSWORD
        ]