class RegisterLocators:
    """ 注册页面元素定位器 """

    # 手机号码输入框
    PHONE_INPUT = "input[placeholder='请输入手机号码']"
    PHONE_INPUT_BY_NAME = "input[name='username']"
    PHONE_INPUT_BY_ID = "input[id='username']"

    # 图形验证码输入框
    IMAGE_CODE_INPUT = "input[placeholder='图像验证码']"
    IMAGE_CODE_BY_NAME = "input[name='verify_code']"

    # 设置密码输入框
    PASSWORD_INPUT = "input[placeholder='6-16位大小写英文字母、数字或符号的组合']"
    PASSWORD_ID = "input[id='password']"

    # 确认密码输入框
    CONFIRM_PASSWORD_INPUT = "input[placeholder='请再次输入密码']"
    CONFIRM_PASSWORD_ID = "input[id='password2']"

    # 推荐人手机号输入框
    REFERRER_PHONE_INPUT = "input[placeholder='请输入手机号码']"
    REFERRER_PHONE_NAME = "input[name='invite']"

    # 注册按钮
    REGISTER_BUTTON_CSS = ".regbtn.J_btn_agree"
    REGISTER_BUTTON = "text=同意协议并注册"

    # 错误提示
    ERROR_POPUP_TITLE = "text=信息"

    # 成功提示
    SUCCESS_POPUP_CONTENT = "text=注册成功"
