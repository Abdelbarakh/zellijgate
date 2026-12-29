<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · **한국어** · [Türkçe](README_tr.md)

## 개요

ZellijGate는 로컬 AI 에이전트 보안 실험실입니다. 의도 분류와 인젝션 탐지를 독립적인 정책 엔진 및 사람의 승인과 분리합니다. 인터페이스에서 결정과 SQLite 감사 기록을 확인합니다. 기본 도구는 시뮬레이션이며 외부 에이전트용 프로덕션 프록시가 아닙니다.

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — 프로젝트 소개](../assets/screenshots/dashboard.png)

## 실행 및 데모

- [브라우저 데모 열기](https://abdelbarakh.github.io/zellijgate/app/)
- [전체 기술 문서](../README.md)

**Python 3.12 · Windows PowerShell**

저장소 루트 디렉터리에서 실행하세요:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## 라이선스

[MIT](../LICENSE)

---

이 현지화 소개는 영문 전체 문서를 보완합니다. 설치, 아키텍처, 테스트, 보안 제한 및 최신 변경 사항은 영문 README를 기준으로 확인하세요.

[영문 문서](../README.md)
