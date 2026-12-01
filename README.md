<div align="center">

<img src="assets/logo.svg" alt="Browser Auto Captcha Solver" width="680"/>

# Browser Auto Captcha Solver

**基于 Playwright 的浏览器自动化与多类型验证码识别实战工具集**

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python"/></a>
  <a href="https://playwright.dev/"><img src="https://img.shields.io/badge/Playwright-Automation-2ead33?style=flat-square" alt="Playwright"/></a>
  <a href="https://docs.ultralytics.com/"><img src="https://img.shields.io/badge/Ultralytics-YOLO_Slider-ff6f00?style=flat-square" alt="YOLO"/></a>
  <img src="https://img.shields.io/badge/OCR-ddddocr-7c3aed?style=flat-square" alt="ddddocr"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-eab308?style=flat-square" alt="License: MIT"/></a>
</p>

<p>
  <strong>简体中文</strong> | <a href="README_EN.md">English</a>
</p>

<p>
  <a href="#实战场景一览">实战场景</a> ·
  <a href="#滑块验证码识别流程">识别流程</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#项目结构">项目结构</a> ·
  <a href="#常见问题">常见问题</a>
</p>

</div>

---

> [!WARNING]
> 本仓库仅供浏览器自动化、反检测配置与验证码识别技术学习研究。部分脚本包含占位凭据示例，运行前请替换为自己的配置，并严格遵守目标平台服务条款。

## 实战场景一览

涵盖 **YOLO 深度学习滑块检测**、**ddddocr 图形验证码 OCR**、**POP3 邮箱验证码提取** 以及 **Playwright 反检测与持久化上下文** 等多种实战案例：

| 场景 / 平台 | 入口脚本 | 核心技术 / 验证码方案 | 主要能力 |
| :--- | :--- | :--- | :--- |
| **西瓜视频创作者登录** | [`xigua_video_login.py`](xigua_video_login.py) | YOLO 滑块 (`best.pt`) + POP3 邮箱 | 自动登录、滑块拖动轨迹模拟、自动拉取邮箱验证码 |
| **海河教育自动学习** | [`haihe.py`](haihe.py) | Playwright 反检测 | 展开课程、逐个播放、进度监控与人脸弹窗交互 |
| **山西继续教育** | [`shanxi_education/main.py`](shanxi_education/main.py) | `ddddocr` 图形 OCR | 自动登录打码、遍历课程并推进视频播放 |
| **百度 AI Studio 上传** | [`headless_browser/Browser_main.py`](headless_browser/Browser_main.py) | 持久化 Browser Context | 免重复登录自动上传竞赛提交文件并监控进度 |
| **微信内嵌页面模拟** | [`wechat_browser.py`](wechat_browser.py) | 自定义 UA & Cookie | 模拟微信内置浏览器环境访问目标页面 |
| **YOLO 滑块模型测试** | [`yolo_captcha/yolo_predict_test.py`](yolo_captcha/yolo_predict_test.py) | Ultralytics YOLO + OpenCV | 独立测试滑块缺口目标检测坐标输出 |

---

## 滑块验证码识别流程

滑块场景采用「目标检测 + 物理加速度轨迹」组合策略，避免匀速直线拖动触发风控：

```mermaid
flowchart LR
    A[截取验证码 Canvas] --> B["YOLO 检测缺口位置<br/>(best.pt → xywh)"]
    B --> C["计算拖动距离<br/>x - 随机偏移 (28~35px)"]
    C --> D["物理加速度轨迹<br/>前 4/5 加速 (a=4)<br/>后 1/5 减速 (a=-3)"]
    D --> E["Playwright 鼠标模拟<br/>down → move → up"]
    E -->|验证失败| A
    E -->|通过| F[继续业务流程]
```

### 反检测基础配置

- 禁用自动化特征标识：`--disable-blink-features=AutomationControlled`
- 使用持久化浏览器上下文保存登录态，减少高频登录触发验证码
- 支持切换 Edge (`channel="msedge"`) 与自定义微信 / Chrome User-Agent

---

## 快速开始

### 1. 安装依赖与浏览器内核

```bash
git clone https://github.com/Past-Tang/browser-auto-captcha.git
cd browser-auto-captcha
pip install playwright ultralytics ddddocr opencv-python numpy
playwright install chromium
```

### 2. 按场景运行

```bash
# 西瓜视频创作者自动登录（YOLO 滑块 + 邮箱验证码）
python xigua_video_login.py

# 海河教育平台自动学习
python haihe.py

# 山西继续教育（ddddocr 验证码识别）
cd shanxi_education && python main.py

# 百度 AI Studio 竞赛文件自动上传
cd headless_browser && python Browser_main.py

# 独立测试 YOLO 滑块检测
cd yolo_captcha && python yolo_predict_test.py
```

---

## 项目结构

```text
browser-auto-captcha/
├── xigua_video_login.py         # 西瓜视频创作者自动登录
├── haihe.py                     # 海河教育自动学习
├── email_helper.py              # POP3 邮箱验证码提取
├── wechat_browser.py            # 微信内嵌浏览器模拟
├── best.pt                      # 预训练 YOLO 滑块检测模型
├── shanxi_education/            # 山西继续教育（main.py）
├── yolo_captcha/                # YOLO 检测测试脚本与权重
├── headless_browser/            # 百度 AI Studio 持久化上下文脚本
├── assets/logo.svg              # 项目头图
└── LICENSE                      # MIT 许可证
```

---

## 常见问题

<details>
<summary><b>Playwright 提示浏览器未安装怎么办？</b></summary>

运行 `playwright install chromium` 安装 Chromium；也可以直接在脚本启动参数里指定系统已有 Edge：`channel="msedge"`。

</details>

<details>
<summary><b>YOLO 模型在别的网站滑块上识别不准怎么办？</b></summary>

仓库附带的 `best.pt` 是针对特定样式滑块训练的权重。若更换站点且样式差异较大，需重新采集标注少量样本微调 YOLO 模型。

</details>

<details>
<summary><b>定位对了但滑动依然验证失败？</b></summary>

目标站点通常会校验拖动速度曲线与停顿抖动。可微调 `get_track()` 中的加减速参数和像素随机偏移量。

</details>

---

## 许可证与免责声明

本项目基于 [MIT License](LICENSE) 开源，仅供技术学习与研究，请遵守相关网站的使用条款和法律法规。
