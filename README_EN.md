<div align="center">

<img src="assets/logo.svg" alt="Browser Auto Captcha Solver" width="680"/>

# Browser Auto Captcha Solver

**Playwright Browser Automation & Multi-Modal Captcha Solving Toolkit**

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python"/></a>
  <a href="https://playwright.dev/"><img src="https://img.shields.io/badge/Playwright-Automation-2ead33?style=flat-square" alt="Playwright"/></a>
  <a href="https://docs.ultralytics.com/"><img src="https://img.shields.io/badge/Ultralytics-YOLO_Slider-ff6f00?style=flat-square" alt="YOLO"/></a>
  <img src="https://img.shields.io/badge/OCR-ddddocr-7c3aed?style=flat-square" alt="ddddocr"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-eab308?style=flat-square" alt="License: MIT"/></a>
</p>

<p>
  <a href="README.md">简体中文</a> | <strong>English</strong>
</p>

</div>

---

> [!WARNING]
> For educational and research purposes only. Replace placeholder credentials before running and comply with target sites' Terms of Service.

## Scenarios Included

| Scenario | Entry Script | Captcha / Automation Stack |
| :--- | :--- | :--- |
| **Xigua Creator Login** | [`xigua_video_login.py`](xigua_video_login.py) | YOLO slider detection (`best.pt`) + POP3 email OTP (`email_helper.py`) |
| **Haihe Course Player** | [`haihe.py`](haihe.py) | Playwright anti-detection + progress & prompt handling |
| **Shanxi Continuing Education** | [`shanxi_education/main.py`](shanxi_education/main.py) | `ddddocr` image OCR + course automation |
| **Baidu AI Studio Uploader** | [`headless_browser/Browser_main.py`](headless_browser/Browser_main.py) | Persistent browser context + automated competition file upload |
| **WeChat WebView Emulation** | [`wechat_browser.py`](wechat_browser.py) | Custom User-Agent & Cookie injection |
| **YOLO Captcha Test** | [`yolo_captcha/yolo_predict_test.py`](yolo_captcha/yolo_predict_test.py) | Standalone Ultralytics YOLO slider gap detector |

## Slider Captcha Pipeline

```mermaid
flowchart LR
    A[Capture Captcha Canvas] --> B["YOLO Gap Detection<br/>(best.pt → xywh)"]
    B --> C["Distance = x - rand(28..35px)"]
    C --> D["Human-Like Track<br/>Accel 4/5 (a=4) · Decel 1/5 (a=-3)"]
    D --> E["Playwright Mouse Drag<br/>down → move → up"]
    E -->|Retry on failure| A
```

## Quick Start

```bash
git clone https://github.com/Past-Tang/browser-auto-captcha.git
cd browser-auto-captcha
pip install playwright ultralytics ddddocr opencv-python numpy
playwright install chromium

# Run any scenario script, e.g.:
python xigua_video_login.py
```

## License

Released under the [MIT License](LICENSE).
