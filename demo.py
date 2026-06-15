"""
[课程内容]: Python实现12306查票购票程序 https://kyfw.12306.cn/otn/leftTicket/init

[授课老师]: 青灯教育-自游  [上课时间]: 20:05  可以点歌 可以问问题

[环境使用]:
    Python 3.10
    Pycharm

[模块使用]:
    requests --> pip install requests
    prettytable --> pip install prettytable
    DrissionPage --> pip install DrissionPage

素材: 找小钰老师微信: python5180 领取
    city.json 城市文件
---------------------------------------------------------------------------------------------------
win + R 输入cmd 输入安装命令 pip install 模块名 (如果你觉得安装速度比较慢, 你可以切换国内镜像源)
先听一下歌 等一下后面进来的同学,20:05正式开始讲课 [有什么喜欢听得歌曲 也可以在公屏发一下]
相对应的安装包/安装教程/激活码/使用教程/学习资料/工具插件 可以加小钰老师微信 python5180
---------------------------------------------------------------------------------------------------

案例分为两部分:
    1. 查票 -> 输入出发城市/目的城市/出发时间 -> 获取车次信息
        采集获取车次信息 (√)
    2. 购票

"""
# 导入数据请求模块
import requests
# 导入制表模块
from prettytable import PrettyTable
# 导入json模块
import json
# 导入自动化模块 (只需要登陆一次 / 登陆输入手机验证码 )
from DrissionPage import ChromiumPage
# 操作键盘
from DrissionPage.common import Keys
# 动作链
from DrissionPage.common import Actions
from password import account, Password
# 导入时间模块
import time
"""购票程序"""
# 打开浏览器
driver = ChromiumPage()
# 访问网站
driver.get('https://kyfw.12306.cn/otn/leftTicket/init')
"""判断是否登陆账号"""
login_user = driver.ele('css:#login_user').text
if login_user == '登录':
    driver.ele('css:#login_user').click()
    # 输入账号
    driver.ele('css:#J-userName').input(account)
    # 输入密码
    driver.ele('css:#J-password').input(Password)
    # 点击登陆
    driver.ele('css:#J-login').click()
    # 输入身份证后四位
    driver.ele('css:#id_card').input('6551')
    # 获取验证码
    driver.ele('css:#verification_code').click()
    # 输入验证码
    code = input('请输入验证码: ')
    # 填写验证码
    driver.ele('css:#code').input(code)
    # 点击确定
    driver.ele('css:#sureClick').click()
else:
    pass
"""根据元素定位, 输入相关内容"""
ac = Actions(driver)
# 输入出发城市
ac.move_to('#fromStationText').click().type('changsha')
driver.ele('css:#fromStationText').input(Keys.ENTER)
# 输入目的城市
ac.move_to('#toStationText').click().type('guangzhou')
driver.ele('css:#toStationText').input(Keys.ENTER)
# 输入时间
driver.ele('css:#train_date').input('2024-04-30')
# 点击查询按钮
driver.ele('css:#query_ticket').click()
# 点击预定按钮
driver.ele('css:#queryLeftTable tr:nth-child(1) .btn72').click()
# 验证等待
time.sleep(1)
# 选择乘车人
driver.ele('css:#normalPassenger_0').click()
# 提交订单
driver.ele('css:#submitOrder_id').click()
time.sleep(2)
# 提交确定
driver.ele('css:#qr_submit_id').click()


# """根据用户自己输入相关信息, 进行查票"""
# # 读取json文件
# f = open('city.json', encoding='utf-8').read()
# # json字符串转成json字典
# city_data = json.loads(f)
# # 输入出发城市
# from_city = input('请输入出发城市:')
# to_city = input('请输入目的城市:')
# date = '2024-04-30'
# """发送请求: 模拟浏览器对于url地址发送请求"""
# # 模拟浏览器
# headers = {
#     'Cookie':'_uab_collina=170454776281977523056051; JSESSIONID=42A220236F5B4E455293756A3D43703A; _jc_save_wfdc_flag=dc; _jc_save_fromStation=%u957F%u6C99%2CCSQ; _jc_save_toStation=%u4E0A%u6D77%2CSHH; route=495c805987d0f5c8c84b14f60212447d; BIGipServerotn=2648113418.64545.0000; guidesStatus=off; highContrastMode=defaltMode; cursorStatus=off; _jc_save_toDate=2024-04-18; _jc_save_fromDate=2024-04-29',
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36'
# }
# # 请求网址
# url = f'https://kyfw.12306.cn/otn/leftTicket/queryG?leftTicketDTO.train_date={date}&leftTicketDTO.from_station={city_data[from_city]}&leftTicketDTO.to_station={city_data[to_city]}&purpose_codes=ADULT'
# # 发送请求
# response = requests.get(url=url, headers=headers)
# """获取数据: 获取服务器返回响应数据"""
# # 获取响应json数据 -> 字典数据
# json_data = response.json()
# # 通过字典键值对取值, 提取车次信息所在 result 列表
# result = json_data['data']['result']
# # 实例化对象
# tb = PrettyTable()
# # 设置字段名
# tb.field_names = [
#     '序号',
#     '车次',
#     '出发时间',
#     '到达时间',
#     '耗时',
#     '特等座',
#     '一等',
#     '二等',
#     '软卧',
#     '硬卧',
#     '硬座',
#     '无座',
# ]
# # 定义序号
# page = 1
# # for循环遍历, 提取列表的元素内容
# for i in result:
#     # 字符串分割
#     index = i.split('|')
#     num = index[3]
#     start_time = index[8]  # 出发时间
#     end_time = index[9]  # 到达时间
#     use_time = index[10]  # 耗时
#     topGrade = index[32]  # 特等座
#     first_class = index[31]  # 一等
#     second_class = index[30]  # 二等
#     hard_sleeper = index[28]  # 硬卧
#     hard_seat = index[29]  # 硬座
#     no_seat = index[26]  # 无座
#     soft_sleeper = index[23]  # 软卧
#     # 添加车次内容
#     tb.add_row([page,
#                 num,
#                 start_time,
#                 end_time,
#                 use_time,
#                 topGrade,
#                 first_class,
#                 second_class,
#                 soft_sleeper,
#                 hard_sleeper,
#                 hard_seat,
#                 no_seat,
#                 ])
#     page += 1
#
#
# print(tb)
# car_num = input('请输入你要购买车次序号: ')
