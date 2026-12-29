<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGate"></p>

# ZellijGate

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · **हिन्दी** · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## परिचय

ZellijGate AI एजेंट सुरक्षा की स्थानीय प्रयोगशाला है। यह इरादे का वर्गीकरण और इंजेक्शन पहचान स्वतंत्र नीति इंजन व मानव स्वीकृति से अलग रखती है। इंटरफ़ेस SQLite ऑडिट और निर्णय दिखाता है। टूल डिफ़ॉल्ट रूप से सिमुलेटेड हैं; यह बाहरी एजेंटों के लिए प्रोडक्शन प्रॉक्सी नहीं है।

**Python 3.12 · scikit-learn · Streamlit · SQLite**

![ZellijGate — परियोजना परिचय](../assets/screenshots/dashboard.png)

## शुरू करें और आज़माएँ

- [वेब डेमो खोलें](https://abdelbarakh.github.io/zellijgate/app/)
- [पूर्ण तकनीकी दस्तावेज़](../README.md)

**Python 3.12 · Windows PowerShell**

रिपॉज़िटरी के मुख्य फ़ोल्डर से:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:EMAIL_MODE = "MOCK"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## लाइसेंस

[MIT](../LICENSE)

---

यह स्थानीयकृत परिचय पूर्ण अंग्रेज़ी दस्तावेज़ का पूरक है। स्थापना, संरचना, परीक्षण, सुरक्षा सीमाओं और नवीनतम बदलावों के लिए अंग्रेज़ी README को आधिकारिक संदर्भ मानें।

[अंग्रेज़ी दस्तावेज़](../README.md)
