from playwright.sync_api import sync_playwright, Playwright
import os
import time
import shutil

# 上下文目录
USER_DATA_DIR = os.path.join(os.path.dirname(__file__), "chrome_user_data")


def run(playwright: Playwright):
    """
    主运行函数
    :param playwright: Playwright实例
    """
    context = playwright.chromium.launch_persistent_context(
        USER_DATA_DIR,
        headless=False,
        #headless=True,
        args=[
            '--disable-blink-features=AutomationControlled',
        ],
        ignore_default_args=['--enable-automation']
    )

    page = context.new_page()
    page.goto("https://aistudio.baidu.com/competition/detail/1190/0/submit-result")
    page.wait_for_load_state("networkidle")
    button = page.locator('button:has-text("+ 结果文件")')
    if button.is_visible():
        button.click()
    time.sleep(5)
    file_input = page.locator('div.a-s-comp-submission-modal-row-ipt.is-match-uploader input[type="file"]')
    file_input.set_input_files(r'E:\下载\Compressed\submission.zip')  # 替换为要上传的文件路径
    page.wait_for_selector('div.a-s-uploader-progress', state='visible')
    print("文件上传中")
    while True:
        progress_inner = page.locator('div.a-s-uploader-progress-inner')
        width = progress_inner.evaluate("el => el.style.width")
        print(f"Progress: {width}")
        if width == "100%":
            break
        time.sleep(1)

    input("按回车继续")

    context.close()

if __name__ == "__main__":
    with sync_playwright() as playwright:
        run(playwright)