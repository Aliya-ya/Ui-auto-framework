import pytest
from playwright.sync_api import Page
from pages.pages_objects.register_page import RegisterPage
from utils.browser_manager import BrowserManager
from pages.pages_objects.login_page import LoginPage


@pytest.fixture(scope="function")
def page():
    """为每个测试函数提供新的页面"""
    browser_manager = BrowserManager()
    page = browser_manager.start_browser()
    yield page
    browser_manager.close_browser()


# 处理异常弹窗
@pytest.fixture(autouse=True)
def handle_layui_popup_after_test(page: Page):
    """每个测试后自动处理 layui 弹窗"""
    yield
    try:
        # 检查是否有异常弹窗
        popup_visible = page.is_visible(".layui-layer-title:has-text('信息')")
        if popup_visible:
            print("检测到 layui 信息弹窗，正在处理...")

            # 点击确定按钮
            confirm_btn = page.locator(".layui-layer-btn0")
            if confirm_btn.is_visible():
                confirm_btn.click()
                print("已点击确定按钮关闭弹窗")

                # 等待弹窗消失
                page.wait_for_selector(".layui-layer-title", state="hidden", timeout=3000)
            else:
                print("未找到确定按钮")

    except Exception as e:
        print(f"处理弹窗时出错: {e}")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """测试报告钩子，确保失败时也处理弹窗"""
    outcome = yield
    report = outcome.get_result()

    if report.failed and "page" in item.funcargs:
        page = item.funcargs["page"]
        try:
            # 失败时也处理弹窗
            if page.is_visible(".layui-layer-title:has-text('信息')"):
                page.click(".layui-layer-btn0")
                page.wait_for_timeout(1000)
        except:
            pass


@pytest.fixture
def login_page(page):
    """提供登录页面实例"""
    return LoginPage(page)


@pytest.fixture
def register_page(page):
    """提供注册页面实例"""
    return RegisterPage(page)
