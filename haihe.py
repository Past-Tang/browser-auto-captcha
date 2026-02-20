import time

from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(channel="msedge",headless = False)
    context = browser.new_context(ignore_https_errors=True,permissions=["camera"])
    page = context.new_page()
    page.goto('https://tj.100.wang/#/login')  # 替换为你要访问的URL
    page.get_by_text('密码登录').click()
    page.fill('input[id="normal_login_by_card_CardNumber"]', '120112200403300919')  # 替换为实际的用户名字段和用户名
    page.fill('input[id="normal_login_by_card_Password"]', '300919')  # 替换为实际的用户名字段和用户名
    page.get_by_text('进入学习中心').click()
    page.wait_for_timeout(2000)
    image_selector = 'img[alt="头像"]'
    page.wait_for_selector(image_selector)
    page.click(image_selector)
    print("点击 alt 为 '头像' 的图片")

    try:
        image_selector = "div.guide_skip_1 img"
        page.wait_for_selector(image_selector)
        page.click(image_selector)
        print("点击 guide_skip_1 图片")
    except:
        pass

    page.get_by_text('继续学习').click()
    page.wait_for_timeout(2000)
    elements = page.query_selector_all('div[class="ant-collapse-header"]')
    for element in elements[1:]:
        element.click()
        page.wait_for_timeout(1000)

    # # 使用父级元素定位pointer
    # parent_selector = 'div.ant-collapse-content-box'
    # child_selector = 'div.pointer'
    #
    # parent_elements = page.query_selector_all(parent_selector)
    # for parent in parent_elements:
    #     course_elements = parent.query_selector_all(child_selector)
    #     for course in course_elements:
    #         if '已看完'not in course.text_content():
    #             a=course.query_selector('//span/text()')
    #             print(a)

    # 根据文本内容选择所有元素
    elements = page.get_by_text('%').all()

    # 打印出元素文本
    for ele in elements:
        ele.click()
        page.wait_for_selector('video')
        while True:
            try:
                page.get_by_text('确定').click(timeout=1000)
                print("检测到人脸弹窗")
            except:
                pass

            try:
                if page.frames[1]:
                    button_selectors = ['#openvideo', '#paizhao', '#tijiaobidui']
                    for selector in button_selectors:
                        page.frames[1].wait_for_selector(selector)
                        page.frames[1].click(selector)
                        page.wait_for_timeout(3000)  # 等待 3 秒
                    print('通过人脸识别')
                    continue
            except:
                pass
            progress = page.evaluate("""
                            () => {
                                const video = document.querySelector('video');
                                return {
                                    currentTime: video.currentTime,
                                    duration: video.duration
                                };
                            }
                        """)
            current_time = progress['currentTime']
            duration = progress['duration']
            print(f"当前播放时间: {progress['currentTime']} 秒" + '/' + f"视频总时长: {progress['duration']} 秒")
            if current_time >= duration:
                print("视频播放结束")
                break


    browser.close()

with sync_playwright() as playwright:
    run(playwright)