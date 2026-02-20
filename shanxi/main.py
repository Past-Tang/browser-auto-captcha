import time
from playwright.sync_api import sync_playwright
import ddddocr

ocr = ddddocr.DdddOcr()

def login(idcard, realname):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://jinzhonggx.dongao.cn/")
        try:
            page.get_by_text("我知道了").click(force=True, timeout=3100)
            print("找到并点击了'我知道了'按钮")
        except: pass

        page.click("text=登录")
        page.wait_for_selector('#longinform')
        page.fill('#idcard', idcard)
        page.fill('#realname', realname)

        while True:
            captcha_img = page.locator('#captchaImage')
            captcha_img.screenshot(path="captcha.jpg")
            image = open("captcha.jpg", "rb").read()
            result = ocr.classification(image)
            page.fill('#captcha', result)
            page.click('#mybutton')
            page.wait_for_timeout(2000)  # 等待2秒,给予足够的时间加载
            if page.url != "https://jinzhonggx.dongao.cn/":
                print("登录成功!")
                break
            else:
                print("登录失败，可能是验证码错误，重试...")
                page.click('#captchaImage')
                page.wait_for_timeout(1000)

        if page.url != "https://jinzhonggx.dongao.cn/":
            try:
                page.click('div.tan-center div.btn-box div.btn:text("我知道了")', timeout=5000)
            except: pass
            page.wait_for_selector('.table.all.table-radius')
            rows = page.query_selector_all('#yearShowBody tr')
            for row in rows:
                study_button = row.query_selector('a.operate-a.active')
                if study_button and "继续学习" in study_button.inner_text():
                    page.click("text=继续学习")
                    break
            time.sleep(3)

            while True:
                rows = page.query_selector_all('.table.all.table-radius tbody tr')
                if not rows:
                    print("没有找到课程列表,可能已经学习完毕")
                    break

                for row in rows:
                    序号 = row.query_selector('td:nth-child(1)').inner_text()
                    课程名称 = row.query_selector('td:nth-child(2)').inner_text()
                    总学时 = row.query_selector('td:nth-child(3)').inner_text()
                    已学学时 = row.query_selector('td:nth-child(4)').inner_text()
                    学习时长 = row.query_selector('td:nth-child(5)').inner_text()
                    学习状态 = row.query_selector('td:nth-child(6)').inner_text()
                    操作_元素 = row.query_selector('td:nth-child(7) a.operate-a.active')
                    操作 = 操作_元素.inner_text() if 操作_元素 and 操作_元素.inner_text() in ["开始学习", "继续学习"] else "无操作"




                    if 操作 in ["开始学习", "继续学习"]:
                        print(f"正在开始学习课程: {课程名称}")
                        if 操作 == "开始学习":
                            with context.expect_page() as new_page_info:
                                操作_元素.click()
                            new_page = new_page_info.value
                            new_page.wait_for_load_state('networkidle')
                            page.wait_for_selector('.start-study')
                            page.click('.start-study')
                            new_page.close()  # 关闭新页面
                            print(f"成功跳转到学习页面: {new_page.title()}")
                            videoprocess(context.pages[-1])
                            page.bring_to_front()
                            print(f"返回到主页面，继续处理其他课程")

                        if 操作 == "继续学习":
                            with context.expect_page() as new_page_info:
                                操作_元素.click()
                            new_page = new_page_info.value
                            new_page.wait_for_load_state('networkidle')
                            if True:
                                print(f"成功跳转到学习页面: {new_page.title()}")
                                videoprocess(new_page)
                                new_page.close()  # 关闭新页面
                            page.bring_to_front()
                            print(f"返回到主页面，继续处理其他课程")

                    input()
                else:
                    break

        input("按Enter键退出...")
        browser.close()






def videoprocess(new_page):
    print("开始处理视频")
    print(new_page.title())
    time.sleep(2)  # 模拟学习时间


# 使用示例
if __name__ == "__main__":
    idcard = "14243319791111074X"
    realname = "李旭萍"
    login(idcard, realname)