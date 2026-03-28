# -*- coding: utf-8 -*-
# @Author  : caiweichao
# @explain : 测试夹具
import platform
import os
import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

from util.basic.analysis_yaml import AnalysisYaml
from util.auto_test.ui_test.basic_page import BasicPage
from config.constants_path import BASE_PATH

config = AnalysisYaml().get_date('SELENIUM_CONFIG')


def pytest_collection_modifyitems(items):
    """
    测试用例收集完成时，将收集到的item的name和nodeid的中文显示在控制台上
    """
    for item in items:
        item.name = item.name.encode("utf-8").decode("unicode_escape")
        item._nodeid = item.nodeid.encode("utf-8").decode("unicode_escape")


def get_driver(is_debug=False):
    global driver
    # 判断系统是否是linux如果是就返回true
    ishandless = True if platform.system() == 'Linux' else False
    option = webdriver.ChromeOptions()
    # 服务器使用或者远程调试 本地调试时is_debug改为 True
    if is_debug or ishandless:
        option.add_argument('--headless')
        option.add_argument('--no-sandbox')
        option.add_argument('--disable-gpu')
        option.add_argument('--disable-dev-shm-usage')
        option.add_argument('--hide-scrollbars')
        option.add_argument('--window-size=1920,1080')
        option.add_argument('--disable-blink-features=AutomationControlled')
        option.add_experimental_option('useAutomationExtension', False)
        option.add_experimental_option('excludeSwitches', ['enable-automation'])
        # command_executor 自己的 selenium grid 地址
        driver = webdriver.Remote(command_executor='http://127.0.0.1:5444/wd/hub', options=option)
        driver.implicitly_wait(config['ALL_TIMEOUT'])
    # 本地调试使用
    else:
        # try:
        #     # 优先尝试自动下载驱动（如果你挂了全局代理这里就能瞬间秒开）
        #     driver_path = ChromeDriverManager().install()
        #     driver = webdriver.Chrome(service=webdriver.ChromeService(executable_path=driver_path), options=option)
        # except Exception as e:
        #     # 如果由于网络原因卡死超时或报错，立刻降级使用项目本地固定的驱动
        #     print(f"\n[Warning] 自动下载 ChromeDriver 失败，切换为本地驱动: {e}")
        #     local_driver_path = os.path.join(BASE_PATH, 'drivers', 'chromedriver.exe')
        #     driver = webdriver.Chrome(service=webdriver.ChromeService(executable_path=local_driver_path), options=option)

        local_driver_path = os.path.join(BASE_PATH, 'drivers', 'chromedriver.exe')
        driver = webdriver.Chrome(service=webdriver.ChromeService(executable_path=local_driver_path), options=option)
        driver.maximize_window()
    return driver


# 类级别登录测试夹具
@pytest.fixture(scope='class')
def login_class():
    _driver = get_driver()
    # 封装自己的登录逻辑
    yield _driver
    _driver.quit()


# 方法级别登录测试夹具
@pytest.fixture()
def login_fixture():
    _driver = get_driver()
    # 封装自己的登录逻辑
    yield _driver
    BasicPage(_driver).set_img_case()
    _driver.quit()


@pytest.fixture()
def img():
    # 绑定在测试用例上会自动截图
    # 如果登录是fixture就不用使用这个装饰器，如果是 class 级别的登录装饰器需要在测试类上绑定次方法
    yield None
    BasicPage(driver).set_img_case()
