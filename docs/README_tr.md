<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · **Türkçe**

## Genel bakış

ZellijGate, yapay zekâ ajanlarının güvenliği için yerel bir araştırma ortamıdır. Sınıflandırıcılar niyeti ve olası istem enjeksiyonlarını belirler; bağımsız ilke motoru kararı verir ve bazı eylemler insan onayı gerektirir. Arayüz kararları ve SQLite denetim kayıtlarını gösterir. Araştırma prototipi simüle edilmiş araçlar kullanır; harici ajanlar için üretim ortamına hazır bir vekil sunucu değildir.

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — Proje görünümü](../assets/screenshots/dashboard.png)

## Başlatma ve deneme

- [Tarayıcı demosunu aç](https://abdelbarakh.github.io/zellijgate/app/)
- [Tam teknik dokümantasyon](../README.md)

**Python 3.12 · Windows PowerShell**

Depo kök dizininde:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Lisans

[MIT](../LICENSE)

---

Bu yerelleştirilmiş giriş, İngilizce teknik dokümantasyonu tamamlar. Kurulum, mimari, testler, güvenlik sınırları ve güncel değişiklikler için İngilizce belge esas alınır.

[İngilizce dokümantasyon](../README.md)
