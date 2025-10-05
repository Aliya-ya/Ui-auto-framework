# utils/logger.py
import logging
import sys
from datetime import datetime


def setup_logger():
    """设置日志配置"""
    logger = logging.getLogger('ui_automation')
    logger.setLevel(logging.INFO)

    # 避免重复添加handler
    if logger.handlers:
        return logger

    # 格式
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # 控制台输出
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 文件输出
    file_handler = logging.FileHandler(
        f"logs/automation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


# 在页面对象中使用
class LoginPage:
    def __init__(self, page):
        self.page = page
        self.logger = setup_logger()

    def login(self, username, password):
        self.logger.info(f"开始登录操作，用户名: {username}")
        try:
            self.input_username(username)
            self.logger.debug("用户名输入完成")

            self.input_password(password)
            self.logger.debug("密码输入完成")

            self.click_login()
            self.logger.info("登录操作执行完成")
        except Exception as e:
            self.logger.error(f"登录失败: {e}")
            raise