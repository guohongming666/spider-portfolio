
import csv
import json
import random
import time

import requests

# ==================== 1. 配置请求参数 ====================

# 百度财经股票讨论接口URL
url = "https://finance.pae.baidu.com/vapi/v1/stocktalklist"

# 请求头（模拟浏览器访问）
headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=0, i",
    "sec-ch-ua": "\"Chromium\";v=\"148\", \"Google Chrome\";v=\"148\", \"Not/A)Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "none",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
}

# Cookie（登录态，需定期更新）
cookies = {
    "BIDUPSID": "YOUR_COOKIE_VALUE",
    "PSTM": "YOUR_COOKIE_VALUE",
    "MAWEBCUID": "YOUR_COOKIE_VALUE",
    "BAIDUID": "YOUR_COOKIE_VALUE",
    "BDUSS": "YOUR_COOKIE_VALUE",
    "BDUSS_BFESS": "YOUR_COOKIE_VALUE",
    "MCITY": "YOUR_COOKIE_VALUE",
    "BDORZ": "YOUR_COOKIE_VALUE",
    "H_WISE_SIDS_BFESS": "YOUR_COOKIE_VALUE",
    "BDSFRCVID_BFESS": "YOUR_COOKIE_VALUE",
    "H_BDCLCKID_SF_BFESS": "YOUR_COOKIE_VALUE",
    "BAIDUID_BFESS": "YOUR_COOKIE_VALUE",
    "H_PS_PSSID": "YOUR_COOKIE_VALUE",
    "BA_HECTOR": "YOUR_COOKIE_VALUE",
    "H_WISE_SIDS": "YOUR_COOKIE_VALUE",
    "ZFY": "YOUR_COOKIE_VALUE",
    "ab_sr": "YOUR_COOKIE_VALUE",
    "ppfuid": "YOUR_COOKIE_VALUE"
}

# 请求参数：code=股票代码，name=股票名称，pn=页码（每页10条）
params = {
    "from_smart_app": "0",
    "code": "000651",          # 格力电器股票代码
    "name": "格力电器",
    "market": "ab",
    "finance_type": "stock",
    "method": "taglist",
    "rn": "10",                # 每页条数
    "pn": "0",                 # 页码偏移量
    "sub_tab": "all",
    "finClientType": "pc"
}

# ==================== 2. 采集数据并保存 ====================

# 打开CSV文件，写入表头
with open('格力电器1.csv', 'a', encoding='utf-8', newline='') as wf:
    writer = csv.writer(wf)
    writer.writerow(['作者', '时间', '平台', '内容'])

    # 循环翻页采集，共采集200页
    for i in range(200):
        # 设置当前页码：pn 每页递增10
        params['pn'] = i * 10

        # 发送GET请求
        response = requests.get(url, headers=headers, cookies=cookies, params=params)

        # 将响应JSON文本转为字典
        datas = json.loads(response.text)

        # 解析每条讨论数据
        for data in datas['Result']['list']:
            author = data["author"]['name']              # 作者昵称
            date = data['create_show_time']              # 发布时间
            provider = data['provider']                  # 来源平台
            # 讨论内容
            content_items = data['content']['items']
            content = content_items[0]['data']

            # 写入CSV并打印
            writer.writerow([author, date, provider, content])
            print('已保存数据：', author, date, provider, content)

        # 随机延时3~5秒，防止被封
        time.sleep(random.uniform(3, 5))

        print('第', i, '页数据已保存完成')
        print('-' * 50)
