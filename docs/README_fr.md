<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · **Français** · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Présentation

ZellijGate est un laboratoire local de sécurité des agents IA : classification d'intention et détection d'injection, moteur de politiques indépendant et approbation humaine des opérations sensibles. L'interface affiche les décisions et l'audit SQLite. Les outils sont simulés par défaut ; ce prototype n'est pas un proxy de production pour agents externes.

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — Présentation du projet](../assets/screenshots/dashboard.png)

## Démarrage et démonstration

- [Ouvrir la démo web](https://abdelbarakh.github.io/zellijgate/app/)
- [Documentation technique complète](../README.md)

**Python 3.12 · Windows PowerShell**

Depuis la racine du dépôt :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Licence

[MIT](../LICENSE)

---

Cette introduction localisée complète la documentation anglaise intégrale, qui reste la référence pour l'installation, l'architecture, les tests, les limites de sécurité et les mises à jour.

[Documentation anglaise](../README.md)
