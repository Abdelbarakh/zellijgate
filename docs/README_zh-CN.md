<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · **简体中文** · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 项目简介

ZellijGate 是本地 AI 智能体安全实验室，将意图分类和注入检测与独立策略引擎、人类批准分离。界面展示决策和 SQLite 审计记录。默认使用模拟工具；不是面向外部智能体的生产级代理。

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — 项目介绍](../assets/screenshots/dashboard.png)

## 快速体验

- [打开网页版演示](https://abdelbarakh.github.io/zellijgate/app/)
- [完整技术文档](../README.md)

**Python 3.12 · Windows PowerShell**

在仓库根目录中：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## 许可证

[MIT](../LICENSE)

---

本地化简介是英文完整文档的补充。安装步骤、架构、测试、安全限制及最新更改以英文 README 为准。

[英文文档](../README.md)
