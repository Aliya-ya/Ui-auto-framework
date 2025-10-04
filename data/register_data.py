from dataclasses import dataclass
from typing import List


@dataclass
class RegisterData:
    """ 注册测试数据 """
    phone: str
    password: str
    confirm_password: str = None
    image_code: str = "8888"
    referrer_phone: str = ""
    expected_result: str = "success"
    description: str = ""

class RegistertestData:
    """ 注册测试数据集合 """

    # 成功注册用例
    SUCCESS_REGISTER = RegisterData(
        phone="18408287846",
        image_code="8888",
        password="123456",
        confirm_password="123456",
        referrer_phone="",
        expected_result="success",
        description="有效信息注册"
    )

    SUCCESS_REGISTER_WITH_REFERRER = RegisterData(
        phone="13584525663",
        image_code="8888",
        password="1223456",
        confirm_password="123456",
        referrer_phone="13800138000",
        expected_result="success",
        description="带推荐人注册"
    )
    # 失败注册用例
    INVALID_PHONE_FORMAT = RegisterData(
        phone="123456",
        image_code="8888",
        password="Test123!",
        confirm_password="Test123!",
        expected_result="failure",
        description="手机格式错误"
    )

    EXISTING_PHONE = RegisterData(
        phone="18408287846",  # 已存在的手机号
        image_code="8888",
        password="Test123!",
        confirm_password="Test123!",
        expected_result="failure",
        description="手机号已存在"
    )

    PASSWORD_TOO_SHORT = RegisterData(
        phone="13800138002",
        image_code="8888",
        password="Test1",
        confirm_password="Test1",
        expected_result="failure",
        description="密码过短"
    )

    PASSWORD_MISMATCH = RegisterData(
        phone="13800138003",
        image_code="8888",
        password="Test123!",
        confirm_password="Different123!",
        expected_result="failure",
        description="密码不匹配"
    )

    EMPTY_PHONE = RegisterData(
        phone="",
        image_code="8888",
        password="Test123!",
        confirm_password="Test123!",
        expected_result="validation_error",
        description="手机号为空"
    )

    EMPTY_PASSWORD = RegisterData(
        phone="13800138004",
        image_code="8888",
        password="",
        confirm_password="",
        expected_result="validation_error",
        description="密码为空"
    )

    # 获取所有测试数据
    @classmethod
    def get_all_test_cases(cls) -> List[RegisterData]:
        return [
            cls.SUCCESS_REGISTER,
            cls.SUCCESS_REGISTER_WITH_REFERRER,
            cls.INVALID_PHONE_FORMAT,
            cls.EXISTING_PHONE,
            cls.PASSWORD_TOO_SHORT,
            cls.PASSWORD_MISMATCH,
            cls.EMPTY_PHONE,
            cls.EMPTY_PASSWORD,
        ]