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
    {
        "key": "hayot_20261202_jarima",
        "date": "2026-12-02", "slot": "0800",
        "palette": "sky",
        "hook": "Jarimani yarim\nnarxda to‘lang!",
        "topic": "JARIMA",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 332¹-modda",
        "law_short": "MJtK 332¹-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Sizga jarima yozishdimi? Uni yarim narxda to‘lash mumkinligini bilasizmi?",
             "sub": "Sizga jarima yozishdimi? Uni yarim narxda to‘lash mumkinligini bilasizmi?"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik to‘g‘risidagi kodeksning uch yuz o‘ttiz ikki prim moddasiga ko‘ra, qaror topshirilgan kundan boshlab o‘n besh kun ichida jarimaning ellik foizini to‘lasangiz, qolganidan ozod bo‘lasiz. O‘ttiz kun ichida esa yetmish foizini to‘lash kifoya.",
             "sub": "MJtK 332¹-modda: qaror topshirilgan kundan 15 kun ichida jarimaning 50 foizini to‘lasangiz, qolganidan ozod bo‘lasiz. 30 kun ichida — 70 foizi kifoya.",
             "card": {"pill": "MJtK · 332¹-modda", "rows": [["15 kun ichida", "50%"], ["30 kun ichida", "70%"]], "note": "to‘lasangiz — qolganidan ozodsiz"}},
            {"who": "qiz",
             "tts": "Bu har doim ham amal qiladimi?",
             "sub": "Bu har doim ham amal qiladimi?"},
            {"who": "yigit",
             "tts": "Yo‘q. Qaror ustidan shikoyat qilinsa yoki xuddi shunday qoidabuzarlik bir yil ichida takrorlansa, chegirma qo‘llanilmaydi. Ayrim moddalar ham bundan mustasno. Muddatni o‘tkazib yubormang.",
             "sub": "Yo‘q. Qaror ustidan shikoyat qilinsa yoki xuddi shunday qoidabuzarlik 1 yil ichida takrorlansa — chegirma yo‘q. Ayrim moddalar ham mustasno. Muddatni o‘tkazib yubormang.",
             "card": {"pill": "Chegirma qachon yo‘q?", "steps": ["Qaror ustidan shikoyat qilinsa", "1 yil ichida takrorlansa", "Ayrim moddalar bo‘yicha"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchi tanishlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va haydovchi tanishlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Jarimani yarim narxda to‘lash mumkinligini bilasizmi? 🚗\n\n"
            "Jarima solish to‘g‘risidagi qaror topshirilgan kundan boshlab 15 kun ichida jarimaning 50 foizini yoki 30 kun ichida 70 foizini "
            "ixtiyoriy to‘lasangiz, qolgan qismidan ozod qilinasiz.\n"
            "Chegirma qo‘llanilmaydi: qaror ustidan shikoyat qilinsa, xuddi shunday huquqbuzarlik 1 yil ichida takrorlansa, shuningdek "
            "kodeksning 131, 132, 136, 140-moddalari va 211-moddasi 3-qismi bo‘yicha.\n"
            "✅ Muddatni o‘tkazib yubormang — qaror topshirilgan kundan sanang.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 332¹-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz jarimani chegirma bilan to‘laganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #jarima #haydovchi #chegirma"
        ),
    },
    {
        "key": "hayot_20261202_nosoztovar",
        "date": "2026-12-02", "slot": "1300",
        "palette": "mint",
        "hook": "Tovar buzuq\nchiqdimi?",
        "topic": "NOSOZ TOVAR",
        "law": "“Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risida”gi Qonun, 13-modda",
        "law_short": "Isteʼmolchilar huquqlari qonuni 13-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Yangi olgan telefoningiz buzuq chiqdimi? Sotuvchi esa qaytarib olmayaptimi?",
             "sub": "Yangi olgan telefoningiz buzuq chiqdimi? Sotuvchi esa qaytarib olmayaptimi?"},
            {"who": "yigit",
             "tts": "Iste’molchilarning huquqlarini himoya qilish to‘g‘risidagi qonunning o‘n uchinchi moddasiga ko‘ra, tanlov sizda: tovarni almashtirish, bepul tuzatish, narxini kamaytirish yoki shartnomani bekor qilib, zararni qoplashni talab qilishingiz mumkin.",
             "sub": "Isteʼmolchilar huquqlari qonuni, 13-modda — tanlov sizda: almashtirish, bepul tuzatish, narxini kamaytirish yoki shartnomani bekor qilib, zararni qoplash.",
             "card": {"pill": "Isteʼmolchilar qonuni · 13-modda", "steps": ["Tovarni almashtirish", "Bepul tuzatish", "Narxini kamaytirish", "Shartnomani bekor qilish"]}},
            {"who": "qiz",
             "tts": "Chekni yo‘qotib qo‘ygan bo‘lsam-chi?",
             "sub": "Chekni yo‘qotib qo‘ygan bo‘lsam-chi?"},
            {"who": "yigit",
             "tts": "Talabingiz chek yoki xaridni tasdiqlovchi boshqa hujjat va dalillar asosida ko‘rib chiqiladi. Sotuvchiga yozma talabnoma bering.",
             "sub": "Talabingiz chek yoki xaridni tasdiqlovchi boshqa hujjat va dalillar asosida ko‘rib chiqiladi. Sotuvchiga yozma talabnoma bering.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Chek yoki boshqa dalilni saqlang", "Sotuvchiga yozma talabnoma bering"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Yangi olgan tovaringiz buzuq chiqdimi? 📱\n\n"
            "Nuqsonli tovar sotilgan bo‘lsa (nuqson xarid paytida aytilmagan bo‘lsa), o‘z xohishingizga ko‘ra birini talab qilishga haqlisiz: "
            "tovarni almashtirish, nuqsonni bepul bartaraf etish, narxini kamaytirish yoki shartnomani bekor qilib, zararni qoplash.\n"
            "Talab kassa yoki tovar cheki yoxud xaridni tasdiqlovchi boshqa hujjat (dalil) asosida ko‘rib chiqiladi.\n"
            "✅ Sotuvchiga yozma talabnoma bering.\n\n"
            "📚 Manba: “Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risida”gi Qonun, 13-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizga ham nosoz tovar sotishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #istemolchi #nosoztovar #xaridor"
        ),
    },
    {
        "key": "hayot_20261202_meros",
        "date": "2026-12-02", "slot": "2100",
        "palette": "teal",
        "hook": "Meros qachon\nrasmiylashadi?",
        "topic": "MEROS",
        "law": "Fuqarolik kodeksi, 1146 va 1147-moddalar",
        "law_short": "Fuqarolik kodeksi 1146, 1147-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Yaqiningizdan uy meros qoldimi? Uni qachon o‘z nomingizga rasmiylashtira olasiz?",
             "sub": "Yaqiningizdan uy meros qoldimi? Uni qachon o‘z nomingizga rasmiylashtira olasiz?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining bir ming bir yuz qirq oltinchi moddasiga ko‘ra, merosga bo‘lgan huquq to‘g‘risidagi guvohnoma meros ochilgan kundan olti oy o‘tgach beriladi.",
             "sub": "FK 1146-modda: merosga bo‘lgan huquq to‘g‘risidagi guvohnoma meros ochilgan kundan 6 oy o‘tgach beriladi.",
             "card": {"pill": "Fuqarolik kodeksi · 1146-modda", "big": "6 oy", "note": "meros ochilgan kundan keyin — guvohnoma beriladi"}},
            {"who": "qiz",
             "tts": "Merosni olishni istamasam-chi?",
             "sub": "Merosni olishni istamasam-chi?"},
            {"who": "yigit",
             "tts": "Bir ming bir yuz qirq yettinchi moddaga ko‘ra, istalgan vaqtda voz kechishingiz mumkin. Buning uchun meros ochilgan joydagi notariusga ariza beriladi. Lekin voz kechishni keyin qaytarib bo‘lmaydi, shoshilmang.",
             "sub": "FK 1147-modda: istalgan vaqtda voz kechish mumkin — meros ochilgan joydagi notariusga ariza beriladi. Lekin keyin qaytarib bo‘lmaydi, shoshilmang.",
             "card": {"pill": "Fuqarolik kodeksi · 1147-modda", "steps": ["Istalgan vaqtda voz kechish mumkin", "Notariusga ariza beriladi", "Keyin qaytarib bo‘lmaydi"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Meros qachon rasmiylashadi? 🏠\n\n"
            "Merosga bo‘lgan huquq to‘g‘risidagi guvohnoma meros ochilgan kundan 6 oy o‘tgach beriladi.\n"
            "Merosni olishni istamasangiz — istalgan vaqtda voz kechish mumkin: meros ochilgan joydagi notariusga ariza beriladi. "
            "Lekin voz kechishni keyin bekor qilib yoki qaytarib olib bo‘lmaydi.\n"
            "✅ Hujjatlarni tayyorlab, notariusga murojaat qiling.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 1146 va 1147-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Meros bo‘yicha savolingiz bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #meros #notarius #fuqarolikkodeksi"
        ),
    },
]
