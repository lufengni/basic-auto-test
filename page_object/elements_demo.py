# -*- coding: utf-8 -*-
# @Author  : caiweichao
# @explain : 项目元素选择器demo
from selenium.webdriver.common.by import By as by


class PageBaiduElements:
    url = "https://www.baidu.com/"
    # 百度搜索内如输入框
    # input = (by.XPATH, '//input[@id="kw"]')
    input = (by.XPATH, '//textarea[@id="chat-textarea"]')
    # baidu一下
    # baiduButton = (by.XPATH, '//input[@id="su"]')
    baiduButton = (by.XPATH, '//button[@id="chat-submit-button"]')

