from playwright.sync_api import sync_playwright
def run(playwright):
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context(
        ignore_https_errors=True,
        viewport={'width': 360, 'height': 640},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36 NetType/WIFI MicroMessenger/7.0.20.1781(0x6700143B) WindowsWechat(0x6309071d) XWEB/8461 Flue",
        extra_http_headers={
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Cookie': 'JSESSIONID=744C7402E92D00D0568380639446C265'
        }
    )
    page = context.new_page()


    page.goto('https://tj100.wx.smartchutou.com/')  # 替换为你要访问的URL
    input()
    # page.get_by_text('密码登录').click()
    # page.fill('input[id="normal_login_by_card_CardNumber"]', '120112200403300919')  # 替换为实际的用户名字段和用户名
    # page.fill('input[id="normal_login_by_card_Password"]', '300919')  # 替换为实际的用户名字段和用户名
    # page.get_by_text('进入学习中心').click()


    input()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)