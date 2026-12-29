<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · **العربية** · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## نظرة عامة

<p dir="rtl">ZellijGate مختبر محلي لأمان وكلاء الذكاء الاصطناعي؛ يفصل تصنيف النوايا واكتشاف حقن الأوامر عن محرك التفويض المستقل وموافقة الإنسان. تعرض الواجهة القرارات وسجلات SQLite. الأدوات محاكاة افتراضياً، والنموذج ليس وسيطاً إنتاجياً لوكلاء خارجيين.</p>

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — عرض المشروع](../assets/screenshots/dashboard.png)

## التشغيل والتجربة

- [فتح النسخة التفاعلية](https://abdelbarakh.github.io/zellijgate/app/)
- [التوثيق التقني الكامل](../README.md)

**Python 3.12 · Windows PowerShell**

من المجلد الرئيسي للمستودع:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## الترخيص

[MIT](../LICENSE)

---

هذه مقدمة مترجمة تكمل التوثيق الإنجليزي الكامل، وهو المرجع المعتمد للتثبيت والبنية والاختبارات وحدود الأمان والتحديثات.

[التوثيق بالإنجليزية](../README.md)
