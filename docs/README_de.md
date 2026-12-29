<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · **Deutsch** · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Überblick

ZellijGate ist ein lokales Labor für KI-Agentensicherheit: Klassifikatoren erkennen Absichten und mögliche Prompt-Injections, eine unabhängige Richtlinien-Engine entscheidet, und bestimmte Aktionen benötigen menschliche Freigabe. Die Oberfläche zeigt Entscheidungen und SQLite-Auditdaten. Das Forschungsmodell nutzt simulierte Werkzeuge und ist kein produktiver Proxy für externe Agenten.

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — Projektübersicht](../assets/screenshots/dashboard.png)

## Starten und ausprobieren

- [Browser-Demo öffnen](https://abdelbarakh.github.io/zellijgate/app/)
- [Vollständige technische Dokumentation](../README.md)

**Python 3.12 · Windows PowerShell**

Im Stammverzeichnis des Repositorys:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Lizenz

[MIT](../LICENSE)

---

Diese lokalisierte Einführung ergänzt die vollständige englische Dokumentation. Installationsschritte, Architektur, Tests, Sicherheitsgrenzen und aktuelle Änderungen sind dort maßgeblich.

[Englische Dokumentation](../README.md)
