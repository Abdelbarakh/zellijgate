<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · **Español** · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Descripción

ZellijGate es un laboratorio local de seguridad de agentes de IA que separa clasificación de intenciones y detección de inyecciones de un motor de políticas independiente y aprobación humana. La interfaz muestra decisiones y auditoría SQLite. Las herramientas se simulan por defecto; no es un proxy de producción para agentes externos.

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — Descripción del proyecto](../assets/screenshots/dashboard.png)

## Inicio y demostración

- [Abrir demo web](https://abdelbarakh.github.io/zellijgate/app/)
- [Documentación técnica completa](../README.md)

**Python 3.12 · Windows PowerShell**

Desde la raíz del repositorio:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Licencia

[MIT](../LICENSE)

---

Esta introducción localizada complementa la documentación completa en inglés, que es la referencia para instalación, arquitectura, pruebas, límites de seguridad y cambios recientes.

[Documentación en inglés](../README.md)
