class LoginLocators:
    """登录页面元素定位器 - 根据实际元素更新"""

    # 用户名输入框 - 根据实际元素调整
    USERNAME_INPUT = "input[placeholder='手机号/邮箱']"  # 修正placeholder
    USERNAME_INPUT_BY_ID = "#username"  # 使用id定位更可靠
    USERNAME_INPUT_BY_NAME = "[name='username']"  # 使用name定位

    # 密码输入框 - 需要查看实际元素
    PASSWORD_INPUT = "input[type='password']"  # 通用密码框定位
    PASSWORD_INPUT_BY_ID = "#password"  # 可能的id
    PASSWORD_INPUT_BY_NAME = "[name='password']"  # 可能的name

    # 验证码输入框
    VERIFY_CODE_INPUT = "input[placeholder='验证码']"
    VERIFY_CODE_INPUT_BY_ID = "#verify_code"
    VERIFY_CODE_INPUT_BY_NAME = "[name='verify_code']"

    # 登录按钮
    LOGIN_BUTTON = "a[name='sbtbutton']"  # 通过name属性定位
    LOGIN_BUTTON_BY_CLASS = "a.J-login-submit"  # 通过class定位
    LOGIN_BUTTON_BY_TEXT = "text=登    录"  # 通过文本定位（注意有空格）
    LOGIN_BUTTON_BY_CONTAINER = ".login_bnt a"  # 通过容器class定位

    # 忘记密码链接
    FORGET_PASSWORD_LINK = "text=忘记密码"

    # 立即注册链接
    REGISTER_LINK = "text=立即注册"