# Personal AI Assistant — Shaxsiy AI Yordamchi

Python, Claude AI, LangChain, LangGraph, RAG va PySide6 yordamida yaratilgan shaxsiy sun’iy intellekt yordamchisi.

Loyiha dastlab terminal orqali ishlaydigan AI yordamchi sifatida boshlangan. Keyinchalik unga Windows uchun grafik desktop interfeysi qo‘shilgan.

## Loyiha haqida

Personal AI Assistant — foydalanuvchining kundalik vazifalarini tabiiy til orqali bajarishiga yordam beradigan shaxsiy AI ilovasi.

Loyiha katta til modelini (LLM) amaliy vositalar va lokal bilimlar bazasi bilan birlashtiradi. Foydalanuvchi yordamchi bilan terminal yoki desktop interfeysi orqali suhbatlashishi mumkin.

## Asosiy imkoniyatlar

- **AI Chat:** Claude AI yordamida tabiiy tilda suhbat.
- **LangGraph Agent:** vositalarni tanlash va bajarish uchun agent ish jarayoni.
- **Kalkulyator:** matematik hisob-kitoblarni bajarish.
- **Vaqt vositasi:** Asia/Tashkent vaqt mintaqasi bo‘yicha sana va vaqtni aniqlash.
- **Ob-havo:** Open-Meteo orqali ob-havo ma’lumotlarini olish.
- **RAG bilimlar bazasi:** lokal hujjatlardan kerakli ma’lumotlarni qidirish.
- **Suhbat konteksti:** joriy sessiya davomida suhbat tarixini saqlash.
- **Windows Desktop interfeysi:** PySide6 yordamida grafik chat oynasi.
- **Fon jarayonlari:** QThread orqali AI so‘rovlarini interfeysni bloklamasdan bajarish.

## Texnologiyalar

| Texnologiya | Vazifasi |
|---|---|
| Python | Asosiy dasturlash tili |
| Claude AI | Til modeli |
| Anthropic API | AI modeliga ulanish |
| LangChain | Vositalarni integratsiya qilish |
| LangGraph | AI agent ish jarayonini boshqarish |
| PySide6 | Desktop grafik interfeysi |
| ChromaDB | Vektorlar bazasi |
| Sentence Transformers | Matn embeddinglarini yaratish |
| Open-Meteo | Ob-havo ma’lumotlari |

## Loyiha tuzilmasi

```text
personal-ai-assistant/
│
├── desktop/
│   ├── workers/
│   │   └── agent_worker.py
│   ├── components/
│   ├── styles/
│   │   └── dark_theme.qss
│   ├── __init__.py
│   ├── __main__.py
│   └── main_window.py
│
├── knowledge_base/
│   └── assistant_guide.txt
│
├── rag/
│   ├── ingestion.py
│   └── retriever.py
│
├── tools/
│   ├── calculator.py
│   ├── time_tool.py
│   └── weather.py
│
├── agent.py
├── app.py
├── config.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Tizim arxitekturasi

Loyiha bir nechta asosiy qismlardan tashkil topgan:

1. **Konfiguratsiya (`config.py`)**  
   Muhit o‘zgaruvchilarini yuklaydi va AI modelini sozlaydi.

2. **AI Agent (`agent.py`)**  
   Claude AI modelini LangChain va LangGraph yordamida vositalar bilan bog‘laydi.

3. **Vositalar (`tools/`)**  
   Kalkulyator, vaqt va ob-havo funksiyalarini taqdim etadi.

4. **RAG tizimi (`rag/`)**  
   Lokal hujjatlarni qayta ishlaydi, embeddinglar yaratadi, ChromaDB'da saqlaydi va kerakli ma’lumotlarni qidiradi.

5. **Desktop interfeys (`desktop/`)**  
   PySide6 yordamida grafik suhbat oynasini taqdim etadi.

6. **Fon jarayoni (`desktop/workers/`)**  
   AI so‘rovlarini alohida oqimda bajarib, desktop interfeysining qotib qolishining oldini oladi.

## Tizim qanday ishlaydi?

```text
Foydalanuvchi xabari
        |
        v
Desktop interfeys / Terminal
        |
        v
LangGraph AI Agent
        |
        v
Claude AI
        |
        v
Kerakli vositani tanlash
        |
        +---- Kalkulyator
        |
        +---- Ob-havo
        |
        +---- Vaqt
        |
        +---- RAG bilimlar bazasi
        |
        v
AI javobi
        |
        v
Foydalanuvchi
```

## O‘rnatish

### 1. Repozitoriyani yuklab olish

```bash
git clone https://github.com/MumtozaxonMuxtarova/personal-ai-assistant.git
cd personal-ai-assistant
```

### 2. Virtual muhit yaratish

```bash
python -m venv .venv
```

### 3. Virtual muhitni faollashtirish

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Kerakli kutubxonalarni o‘rnatish

```powershell
python -m pip install -r requirements.txt
```

PySide6 hali o‘rnatilmagan bo‘lsa:

```powershell
python -m pip install PySide6
```

### 5. API kalitini sozlash

`.env.example` faylidan namuna sifatida foydalanib, `.env` faylini yarating.

Unga Anthropic API kalitingizni kiriting:

```env
ANTHROPIC_API_KEY=your_api_key_here
```

**Muhim:** Haqiqiy API kalitini GitHub'ga yuklamang. `.env` fayli maxfiy saqlanishi kerak.

## Dasturni ishga tushirish

### Windows Desktop ilovasi

Loyiha asosiy papkasida virtual muhitni faollashtiring va quyidagi buyruqni bajaring:

```powershell
python -m desktop
```

Bu PySide6 grafik interfeysini ishga tushiradi.

### Terminal versiyasi

```powershell
python app.py
```

## Hozirgi ishlab chiqish holati

Loyihada quyidagi imkoniyatlar amalga oshirilgan:

- Terminal orqali ishlaydigan AI yordamchi.
- Claude AI integratsiyasi.
- LangChain vositalari va LangGraph agent tizimi.
- Kalkulyator, ob-havo va vaqt vositalari.
- Lokal RAG bilimlar bazasi.
- Joriy sessiya davomida suhbat tarixini saqlash.
- PySide6 asosidagi dastlabki desktop interfeysi.
- QThread orqali fon jarayonida AI so‘rovlarini bajarish.
- `python -m desktop` orqali desktop ilovasini ishga tushirish.

Desktop interfeysning dastlabki ishlaydigan versiyasi tayyor. Uning vizual dizayni va qo‘shimcha imkoniyatlari hali takomillashtirilmoqda.

## Hozirgi cheklovlar

- Ilova hozircha lokal Windows muhitida ishlaydi.
- Claude AI bilan ishlash uchun faol Anthropic API kaliti va internet aloqasi kerak.
- Suhbat tarixi hozircha joriy sessiya davomida saqlanadi.
- Desktop interfeys dastlabki versiyada.

## Kelajakdagi rejalar

- Desktop interfeys dizaynini yanada takomillashtirish.
- Chat xabarlarini chiroyli formatda ko‘rsatish.
- Suhbat tarixini doimiy saqlash.
- Qo‘shimcha AI vositalari va integratsiyalar.
- RAG hujjatlarini boshqarish imkoniyatlarini kengaytirish.
- Windows uchun mustaqil o‘rnatiladigan ilova yaratish.

## Muallif

**Imona**

Artificial Intelligence Solutions and Applications yo‘nalishi talabasi.

GitHub: [MumtozaxonMuxtarova](https://github.com/MumtozaxonMuxtarova)

---

*Personal AI Assistant — sun’iy intellekt agentlari, amaliy vositalar va lokal bilimlar bazasini yagona yordamchida birlashtirish loyihasi.*
