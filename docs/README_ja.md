<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · **日本語** · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 概要

ZellijGate はローカルで動く AI エージェントセキュリティの実験環境です。意図分類・インジェクション検出と独立したポリシー判定、人間による承認を分離します。SQLite の監査記録と判定を表示します。既定では模擬ツールを使用し、外部エージェント向けの本番プロキシではありません。

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — プロジェクト概要](../assets/screenshots/dashboard.png)

## 使い方・デモ

- [ブラウザ版デモを開く](https://abdelbarakh.github.io/zellijgate/app/)
- [完全な技術ドキュメント](../README.md)

**Python 3.12 · Windows PowerShell**

リポジトリのルートディレクトリで実行します：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## ライセンス

[MIT](../LICENSE)

---

この日本語版は英語の完全なドキュメントを補足する紹介です。インストール、構成、テスト、セキュリティ上の制約、最新の変更は英語 README を参照してください。

[英語ドキュメント](../README.md)
