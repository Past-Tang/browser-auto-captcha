import poplib
import time
import random
import ultralytics
from playwright.sync_api import Playwright, sync_playwright, expect,Mouse
import cv2
import numpy as np
import re


def Out(info):
    t = time.gmtime()
    print(time.strftime(f"[%Y-%m-%d %H:%M:%S]:{info}", t))


def GetMails():
    server = poplib.POP3('imap.163.com')
    server.user('pastwill@163.com')
    server.pass_('HVBRGKMMWCRWKVOR')
    resp, mails, octets = server.list()
    index = len(mails)
    _, lines, _ = server.retr(index)
    server.quit()
    return lines[-2].decode('utf-8')


def get_track(distance):  # distance为传入的总距离
    track = []
    current = 0
    mid = distance * 4 / 5
    t = 0.2
    v = 1
    while current < distance:
        if current < mid:
            a = 4
        else:
            a = -3
        v0 = v
        v = v0 + a * t
        move = v0 * t + 1 / 2 * a * t * t
        current += move
        track.append(round(move))
    return track




def run(playwright: Playwright) -> None:
    Out("主进程启动！")
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://studio.ixigua.com/")
    Out("检测登录状态.....")
    if '<div class="login-btn">登录 / 注册</div>' in page.content():
        Out("未登录，开始登录")
        page.click('text=登录 / 注册')
        page.locator(
            'xpath=//*[@id="BD_Login_Form"]/div/article/article/div[1]/div[1]/div[2]/article/div[1]/div/input').fill(
            "18812619129")
        page.click('text=获取验证码')
        time.sleep(3)
        a = ultralytics.YOLO('best.pt')
        if 'vc_captcha_wrapper' in page.content():
            Out("启动验证码识别程序")
            while True:
                frame = page.frame_locator('//*[@id="vc_captcha_wrapper"]/iframe')  # 定位验证码
                img_bytes = frame.locator('xpath=/html/body/div/div/div/div/div[3]/canvas').screenshot()


                x = a.predict(cv2.imdecode(np.frombuffer(img_bytes, np.uint8), cv2.IMREAD_COLOR), conf=0.8)
                xywh = x[0].boxes.xywh.tolist()


                s = frame.locator('xpath=//*[@id="vc_captcha_box"]/div/div/div[4]/div/div[2]/div[2]')


                box = s.bounding_box()
                print(box)

                page.mouse.move(box["x"], box["y"] + 2)
                page.mouse.down()
                x = box["x"]
                tracks = get_track(xywh[0][0] - random.randint(28, 35))
                print(tracks)
                for track in tracks:
                    page.mouse.move(x + track, 0, steps=10)
                    x += track
                page.mouse.up()
                time.sleep(2)
                if 's后重新发送' in page.content():
                    time.sleep(40)
                    print(GetMails())
                    page.locator(
                        'xpath=//*[@id="BD_Login_Form"]/div/article/article/div[1]/div[1]/div[2]/article/div[2]/div/div/input').fill(
                        str(GetMails()))
                    break
    else:
        page.goto("https://studio.ixigua.com/")
        print(page.locator('//*[@id="app"]/div/div[1]/div[2]/text()'))

    time.sleep(10000)
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
