# -*- coding: utf-8 -*-
"""Hayotiy qisqa videolar (20–35 s) uchun ssenariy.

Har bir video: ilmoq-savol (0–2 s), qonun javobi, amaliy qadam, yakun.
who: "qiz" (uz-UZ-MadinaNeural) yoki "yigit" (uz-UZ-SardorNeural) — har bir obraz o‘z ovozida.
tts — ovoz matni (raqamlar so‘z bilan), sub — ekrandagi subtitr (raqamlar raqam bilan).
card — shu qismda chiqadigan kartochka: pill + qatorlar (ixtiyoriy).
"""

VOICES = {"qiz": "uz-UZ-MadinaNeural", "yigit": "uz-UZ-SardorNeural"}

SRC = "📚 Manba: {law} (lex.uz). Maʼlumot uchun, huquqiy maslahat emas."
TAGS_BASE = "#qonunsharhi #huquq #xorazm #urganch"

VIDEOS = [
    {
        "key": "hayot_20261201_aliment",
        "date": "2026-12-01", "slot": "0800",
        "palette": "teal",
        "hook": "Bolangizga aliment\nberilmayaptimi?",
        "topic": "ALIMENT",
        "law": "Oila kodeksi, 99-modda",
        "law_short": "Oila kodeksi 99-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Sobiq turmush o‘rtog‘ingiz bolaga aliment bermayaptimi? Qancha undirilishini bilasizmi?",
             "sub": "Sobiq turmush o‘rtog‘ingiz bolaga aliment bermayaptimi? Qancha undirilishini bilasizmi?"},
            {"who": "yigit",
             "tts": "Oila kodeksining to‘qson to‘qqizinchi moddasi aniq: bir bola uchun daromadning to‘rtdan bir qismi, ikki bola uchun uchdan bir qismi, uch va undan ortiq bola uchun yarmi undiriladi.",
             "sub": "Oila kodeksi 99-modda: 1 bola — daromadning 1/4 qismi, 2 bola — 1/3 qismi, 3 va undan ortiq — yarmi.",
             "card": {"pill": "Oila kodeksi · 99-modda", "rows": [["1 bola", "1/4"], ["2 bola", "1/3"], ["3+ bola", "1/2"]], "note": "daromadning ulushi"}},
            {"who": "qiz",
             "tts": "Daromadi juda kam bo‘lsa-chi?",
             "sub": "Daromadi juda kam bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Har bir bola uchun aliment eng kam ish haqining yigirma olti yarim foizidan kam bo‘lmaydi. Kelishuv bo‘lmasa, sudga ariza bering.",
             "sub": "Har bir bola uchun aliment eng kam ish haqining 26,5 foizidan kam bo‘lmaydi. Kelishuv bo‘lmasa — sudga ariza bering.",
             "card": {"pill": "Eng kam miqdor", "big": "26,5%", "note": "eng kam ish haqidan — har bir bola uchun"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va kerakli odamga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va kerakli odamga yuboring!", "end": True},
        ],
        "caption": (
            "Bolangizga aliment berilmayaptimi? 👶\n\n"
            "Kelishuv bo‘lmasa, sud ota-onaning har oylik daromadidan undiradi: 1 bola uchun — 1/4, 2 bola uchun — 1/3, "
            "3 va undan ortiq bola uchun — yarmi.\n"
            "Har bir bola uchun aliment eng kam ish haqining 26,5 foizidan kam bo‘lmasligi kerak.\n"
            "✅ Kelishuv bo‘lmasa — sudga ariza bering.\n\n"
            "📚 Manba: Oila kodeksi, 99-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizda shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #aliment #oilakodeksi #farzand"
        ),
    },
    {
        "key": "hayot_20261201_topilma",
        "date": "2026-12-01", "slot": "1300",
        "palette": "lavender",
        "hook": "Telefon topib\noldingizmi?",
        "topic": "TOPILMA",
        "law": "Fuqarolik kodeksi, 192 va 194-moddalar",
        "law_short": "Fuqarolik kodeksi 192, 194-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ko‘chada telefon topib oldingizmi? O‘zingizga olib qolsangiz bo‘ladimi?",
             "sub": "Ko‘chada telefon topib oldingizmi? O‘zingizga olib qolsangiz bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Yo‘q. Fuqarolik kodeksining bir yuz to‘qson ikkinchi moddasiga ko‘ra, egasini darhol xabardor qilib, qaytarishingiz shart. Egasi noma’lum bo‘lsa, ichki ishlar organiga yoki mahallaga xabar bering.",
             "sub": "Yo‘q. FK 192-modda: egasini darhol xabardor qilib, qaytarish shart. Egasi noma’lum bo‘lsa — IIO yoki mahallaga xabar bering.",
             "card": {"pill": "Fuqarolik kodeksi · 192-modda", "steps": ["Egasiga xabar bering", "Qaytarib bering", "Egasi noma’lum — IIO yoki mahallaga"]}},
            {"who": "qiz",
             "tts": "Qaytarsam, biror narsa olamanmi?",
             "sub": "Qaytarsam, biror narsa olamanmi?"},
            {"who": "yigit",
             "tts": "Bir yuz to‘qson to‘rtinchi moddaga ko‘ra, buyum qiymatining yigirma foizigacha mukofot so‘rashga haqlisiz. Topilmani yashirsangiz, bu huquqni yo‘qotasiz.",
             "sub": "FK 194-modda: buyum qiymatining 20 foizigacha mukofot so‘rashga haqlisiz. Yashirsangiz — bu huquqni yo‘qotasiz.",
             "card": {"pill": "Fuqarolik kodeksi · 194-modda", "big": "20%", "note": "gacha mukofot — topilmani qaytarsangiz"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Telefon topib oldingizmi? 📱 O‘zingizga olib qolsangiz bo‘ladimi?\n\n"
            "Yo‘q. Topilgan buyum egasiga darhol xabar berilib, qaytarilishi shart. Egasi noma’lum bo‘lsa — ichki ishlar organi, "
            "tegishli davlat organi yoki mahallaga xabar beriladi.\n"
            "✅ Qaytarsangiz — buyum qiymatining 20 foizigacha mukofot talab qilishga haqlisiz. Topilmani yashirsangiz, bu huquq yo‘qoladi.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 192 va 194-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz topilmani qaytarganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #topilma #telefon #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261201_ishhaqi",
        "date": "2026-12-01", "slot": "2100",
        "palette": "peach",
        "hook": "Ish haqingiz\nkechikyaptimi?",
        "topic": "ISH HAQI",
        "law": "Mehnat kodeksi, 253 va 333-moddalar",
        "law_short": "Mehnat kodeksi 253, 333-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ish haqingizni oylab kechiktirishyaptimi? Bunga qonun nima deydi?",
             "sub": "Ish haqingizni oylab kechiktirishyaptimi? Bunga qonun nima deydi?"},
            {"who": "yigit",
             "tts": "Mehnat kodeksining ikki yuz ellik uchinchi moddasi bo‘yicha ish haqi har yarim oyda kamida bir marta to‘lanishi shart.",
             "sub": "Mehnat kodeksi 253-modda: ish haqi har yarim oyda kamida bir marta to‘lanishi shart.",
             "card": {"pill": "Mehnat kodeksi · 253-modda", "big": "½ oy", "note": "kamida har yarim oyda bir marta"}},
            {"who": "qiz",
             "tts": "Kechiktirsa-chi?",
             "sub": "Kechiktirsa-chi?"},
            {"who": "yigit",
             "tts": "Uch yuz o‘ttiz uchinchi moddaga ko‘ra, ish beruvchi kechiktirilgan har bir kun uchun pulli kompensatsiya to‘laydi, aybi bor-yo‘qligidan qat’i nazar. Mehnat inspeksiyasiga yoki sudga murojaat qiling.",
             "sub": "MK 333-modda: kechiktirilgan har bir kun uchun pulli kompensatsiya — aybidan qat’i nazar. Mehnat inspeksiyasi yoki sudga murojaat qiling.",
             "card": {"pill": "Mehnat kodeksi · 333-modda", "steps": ["Har bir kechikkan kun uchun kompensatsiya", "Aybidan qat’i nazar", "Mehnat inspeksiyasi yoki sud"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Ish haqingiz kechikyaptimi? 💸\n\n"
            "Ish haqi har yarim oyda kamida bir marta to‘lanishi shart.\n"
            "Kechiktirilsa, ish beruvchi kechiktirilgan har bir kun uchun Markaziy bank stavkasidan kelib chiqib pulli kompensatsiya to‘laydi — aybi bor-yo‘qligidan qat’i nazar.\n"
            "✅ Mehnat inspeksiyasiga yoki sudga murojaat qiling.\n\n"
            "📚 Manba: Mehnat kodeksi, 253 va 333-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizning maoshingiz kechikkanmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #ishhaqi #mehnatkodeksi #maosh"
        ),
    },
]
