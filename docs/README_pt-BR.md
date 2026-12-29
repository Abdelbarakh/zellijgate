<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · **Português (Brasil)** · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Visão geral

ZellijGate é um laboratório local de segurança de agentes de IA: classificação de intenção e detecção de injeção são separadas de um motor de políticas independente e da aprovação humana. A interface mostra decisões e auditoria SQLite. Ferramentas simuladas por padrão; não é um proxy de produção para agentes externos.

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — Visão geral do projeto](../assets/screenshots/dashboard.png)

## Introdução e demonstração

- [Abrir demonstração web](https://abdelbarakh.github.io/zellijgate/app/)
- [Documentação técnica completa](../README.md)

**Python 3.12 · Windows PowerShell**

Na raiz do repositório:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Licença

[MIT](../LICENSE)

---

Esta introdução localizada complementa a documentação completa em inglês, que é a referência para instalação, arquitetura, testes, limites de segurança e atualizações.

[Documentação em inglês](../README.md)
