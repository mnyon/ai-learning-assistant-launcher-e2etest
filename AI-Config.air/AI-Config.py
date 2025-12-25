# -*- encoding=utf8 -*-
__author__ = "Henan"

from airtest.core.api import *
from pywinauto import mouse

#auto_setup(__file__)
auto_setup(__file__, devices=["Windows:///?title_re=AI学习助手启动器.*"])
dev = connect_device("Windows:///?title_re=AI学习助手启动器.*")


def ai_config_test():
    # 点击 大模型 开始 按钮
    touch((1155,948))
    sleep(1)
    # 点击 大模型API配置 按钮
    touch((1227,68))
    sleep(1)
    # 点击 deepseek-chat 对话模型 编辑 按钮
    touch((1552,292))
    sleep(1)
    # 向下滑动行为 - 查看到完整的配置表格
    dev.mouse.scroll(coords=(1150, 638), wheel_dist=-1)
    sleep(1)
    # 选中API密钥框
    touch((337,743),duration=1)
    sleep(1)
    # 输入测试API密钥
    text("123456789")
    snapshot(msg="API 密钥应该为填写状态。")
    sleep(1)
    # 点击 取消 按钮
    touch((377,1038))
    sleep(1)
    # 向下滑动行为 - 查看到返回按钮
    dev.mouse.scroll(coords=(1150, 638), wheel_dist=1)
    # 点击 返回 按钮
    touch((1628,90))
    snapshot(msg="应当返回大模型配置界面。")
    sleep(1)
    # 点击 返回 按钮
    touch((85,65))
    snapshot(msg="应当返回启动器主界面。")

ai_config_test()
#dev.mouse.scroll(coords=(1150, 638), wheel_dist=-1)
