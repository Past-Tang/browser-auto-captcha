<div align="center">
  <img src="assets/logo.svg" alt="Browser Auto Captcha Solver" width="680"/>

  # Browser Auto Captcha Solver

  **浏览器自动化与验证码识别工具集**

  [![Python](https://img.shields.io/badge/Python-3.8+-3776ab?style=flat-square&logo=python&logoColor=white)](https://python.org)
  [![Playwright](https://img.shields.io/badge/Playwright-Automation-2ead33?style=flat-square)](https://playwright.dev)
  [![YOLO](https://img.shields.io/badge/YOLO-Object_Detection-ff6f00?style=flat-square)](https://docs.ultralytics.com)
  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
</div>

---

## 项目概述

Browser Auto Captcha Solver 是一个基于 Playwright 的浏览器自动化与验证码识别工具集。项目包含多个实战案例，涵盖 YOLO 深度学习滑块验证码识别、ddddocr 图形验证码 OCR、在线教育平台自动刷课（视频播放 + 人脸识别弹窗处理）、西瓜视频创作者平台自动登录、百度 AI Studio 文件自动上传等场景。所有案例均使用 Playwright 作为浏览器自动化框架，支持反检测配置。

## 技术栈

- **Playwright**: 浏览器自动化框架（Chromium / Edge）
- **ultralytics (YOLO)**: 滑块验证码目标检测模型
- **ddddocr**: 图形验证码 OCR 识别
- **OpenCV (cv2)**: 图像处理与验证码截图解析
- **poplib**: POP3 邮箱验证码自动获取
- **NumPy**: 图像数据处理

## 功能特性

### 验证码识别
- **YOLO 滑块验证码** -- 使用预训练 YOLO 模型检测滑块目标位置，模拟人类拖动轨迹（加速-减速）完成滑块验证
- **ddddocr 图形验证码** -- 截图验证码图片，通过 OCR 识别字符，自动填入并重试直到成功
- **拖动轨迹模拟** -- 物理加速度模型生成拖动轨迹（前 4/5 加速，后 1/5 减速），模拟真实人类操作

### 在线教育自动刷课
- **海河教育平台** (`haihe.py`) -- 自动登录、展开课程列表、逐个播放视频、监控播放进度、处理人脸识别弹窗（自动点击摄像头按钮完成验证）
- **山西继续教育** (`shanxi_education/main.py`) -- 自动登录（ddddocr 验证码识别）、遍历课程列表、自动开始/继续学习、视频播放处理

### 平台自动化
- **西瓜视频创作者** (`xigua_video_login.py`) -- 自动登录西瓜视频创作者平台，YOLO 滑块验证码识别，POP3 邮箱自动获取验证码
- **百度 AI Studio** (`headless_browser/Browser_main.py`) -- 持久化浏览器上下文，自动上传竞赛提交文件，监控上传进度
- **微信内嵌页面** (`wechat_browser.py`) -- 模拟微信浏览器 User-Agent 和 Cookie 访问微信内嵌网页

### 反检测配置
- **禁用自动化标识** -- `--disable-blink-features=AutomationControlled`
- **持久化上下文** -- 保存浏览器登录状态，避免重复登录
- **自定义 User-Agent** -- 模拟微信、Chrome 等不同浏览器环境

## 安装说明

1. 克隆仓库到本地：
   ```bash
   git clone https://github.com/Past-Tang/browser-auto-captcha.git
   cd browser-auto-captcha
   ```

2. 安装依赖：
   ```bash
   pip install playwright ultralytics ddddocr opencv-python numpy
   playwright install chromium
   ```

## 使用方法

### 海河教育平台自动刷课
```bash
python haihe.py
```

### 山西继续教育自动刷课
```bash
cd shanxi_education
python main.py
```

### 西瓜视频自动登录
```bash
python xigua_video_login.py
```

### 百度 AI Studio 文件上传
```bash
cd headless_browser
python Browser_main.py
```

### YOLO 验证码检测测试
```bash
cd yolo_captcha
python yolo_predict_test.py
```

## 项目结构

```
browser-auto-captcha/
├── haihe.py                     # 海河教育平台自动刷课（92行）
├── xigua_video_login.py         # 西瓜视频创作者平台自动登录（109行）
├── email_helper.py              # POP3 邮箱验证码获取（13行）
├── wechat_browser.py            # 微信内嵌页面模拟（30行）
├── best.pt                      # YOLO 滑块验证码检测模型
├── shanxi_education/            # 山西继续教育
│   ├── main.py                  # 自动登录 + 刷课（120行）
│   └── captcha.jpg              # 验证码截图缓存
├── yolo_captcha/                # YOLO 验证码识别
│   ├── yolo_predict_test.py      # YOLO 模型测试脚本（8行）
│   └── best.pt                  # YOLO 模型权重
├── headless_browser/            # 持久化浏览器自动化
│   ├── Browser_main.py          # 百度 AI Studio 文件上传（50行）
│   └── headless_browser.zip     # 打包文件
├── assets/
│   └── logo.svg                 # 项目 Logo
├── LICENSE                      # MIT 许可证
└── README.md
```

## 验证码识别方案

| 类型 | 技术 | 模型/库 | 应用场景 |
|:---|:---|:---|:---|
| 滑块验证码 | YOLO 目标检测 | `best.pt` | 西瓜视频登录 |
| 图形验证码 | OCR 字符识别 | ddddocr | 山西继续教育登录 |
| 邮箱验证码 | POP3 协议 | poplib | 西瓜视频短信验证 |

## 滑块验证码破解流程

```
截取验证码 Canvas 图片
  -> YOLO 模型检测滑块目标位置 (xywh)
  -> 计算拖动距离 = 目标 x 坐标 - 随机偏移(28~35px)
  -> 生成拖动轨迹:
     ├── 前 4/5 距离: 加速度 a=4 (加速阶段)
     └── 后 1/5 距离: 加速度 a=-3 (减速阶段)
  -> 模拟鼠标拖动 (mouse.down -> mouse.move -> mouse.up)
  -> 检测验证结果，失败则重试
```

## 依赖项

| 包 | 用途 |
|:---|:---|
| playwright | 浏览器自动化框架 |
| ultralytics | YOLO 目标检测模型 |
| ddddocr | 图形验证码 OCR |
| opencv-python | 图像处理 |
| numpy | 图像数据处理 |

## 常见问题

### Playwright 浏览器未安装？
运行 `playwright install chromium` 安装 Chromium 浏览器。也可以使用系统已安装的 Edge：`channel="msedge"`。

### YOLO 模型识别不准确？
`best.pt` 是针对特定验证码类型训练的模型。如果目标验证码样式不同，需要重新收集数据集并训练。

### 验证码识别后仍然失败？
滑块验证码可能检测拖动速度和轨迹。可以调整 `get_track()` 函数中的加速度参数和随机偏移量。

## 安全注意事项

- 部分脚本包含硬编码的账号密码和邮箱凭据，仅作为示例，请替换为自己的信息
- 自动化操作可能违反目标网站的服务条款
- YOLO 模型文件 (`best.pt`) 仅用于学习研究目的

## 许可证

[MIT License](LICENSE)

## 免责声明

本工具仅供学习研究使用，请遵守相关网站的使用条款和法律法规。自动化操作可能违反目标网站的服务协议，使用者需自行承担所有法律责任。