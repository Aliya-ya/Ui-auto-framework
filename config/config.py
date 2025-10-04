class Config:
    """框架配置"""

    # 基础URL
    BASE_URL = "https://hmshop-test.itheima.net"
    LOGIN_URL = f"{BASE_URL}/Home/user/login.html"
    REGISTER_URL = f"{BASE_URL}/Home/user/reg.html"

    # Playwright配置
    BROWSER = "chromium"  # chromium, firefox, webkit
    HEADLESS = False  # 是否无头模式
    SLOW_MO = 100  # 操作延迟(毫秒)
    TIMEOUT = 30000  # 超时时间
