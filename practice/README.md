# 爬虫练习集

11 个按站点逐个完成的爬虫小练习。与上级目录的《作品集》相比，这里更偏"把某一种采集手法跑通"：有的走静态页面解析，有的走接口，有的必须驱动浏览器。

每个目录结构一致：一个采集脚本 + 一份 `任务文档.md`（说明目标站点与要采的字段）+ 该次运行产出的示例数据。

| 项目 | 目标站点 | 采集内容 | 技术栈 |
| --- | --- | --- | --- |
| 博客园信息采集 | cnblogs.com | 首页文章列表：链接、标题、作者、评论数、推荐数、浏览量，导出 Excel | `requests` + `bs4` + `pandas` |
| 古文岛 | gushiwen.cn | 古籍按书籍/章节抓取全文并合并落盘（示例：《黄帝内经》） | `requests` + `lxml` |
| 周大生门店采集 | chowtaiseng.com | 用 `cityList.json` 城市字典逐城枚举门店列表（含分页） | `requests` + `pandas` |
| 小红书采集项目 | xiaohongshu.com | 驱动浏览器采集搜索结果中的笔记数据 | `DrissionPage` + `pandas` + `pyautogui` |
| 微博热搜榜数据采集 | weibo.com | 热搜时间线接口：排名、热度、标题 | `requests` |
| 微博爬虫 | m.weibo.cn | 浏览器登录并同步 Cookie 后调移动端接口采集 | `DrissionPage` + `requests` |
| 热门网站数据 | top.chinaz.com | 行业榜单站点排名数据，导出 Excel | `requests` + `lxml` + `openpyxl` |
| 股票抓取 | finance.pae.baidu.com | 个股讨论/行情接口数据，导出 CSV | `requests` |
| 腾讯新闻 | i.news.qq.com | 热榜模块列表，用 `jsonpath` 提取字段，导出 Excel | `requests` + `jsonpath` |
| 豆瓣榜单采集 | movie.douban.com | 电影 Top250 多页采集 | `requests` + `bs4` |
| 豆瓣狐妖小红娘评论采集 | movie.douban.com | 剧集影评多页采集 | `requests` + `lxml` |

## 安装依赖

```bash
pip install -r practice/requirements.txt
```

> 小红书、微博爬虫两个项目依赖本机浏览器（`DrissionPage` 会拉起 Chrome/Edge），且需要人工完成登录；`pyautogui` 还需要可交互的桌面环境，不适合在无头服务器上跑。

## 关于 Cookie

微博、豆瓣、百度、腾讯等站点需要登录态，原脚本里写的是本机抓到的真实 Cookie。**本仓库里的 Cookie 全部已替换为占位符**，例如：

```python
cookies = {
    "dbcl2": "YOUR_COOKIE_VALUE",
    ...
}
```

运行前请自己从浏览器 F12 → Network → 请求头里复制 Cookie 填进去，并且不要把填好的文件提交回仓库。Cookie 有有效期，失效后报错属于正常现象。

## 免责声明

所有代码仅用于编程学习与技术研究。请自行遵守目标站点的 `robots.txt`、服务条款与相关法律法规，控制请求频率，不要用于商业用途或大规模抓取。因使用不当产生的后果由使用者自行承担。
