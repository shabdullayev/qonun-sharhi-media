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
             "tts": "Jarima yozishdimi? Uni yarim narxda to‘lash mumkin!",
             "sub": "Jarima yozishdimi? Uni yarim narxda to‘lash mumkin!"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik kodeksining uch yuz o‘ttiz ikki prim moddasiga ko‘ra, qaror topshirilgan kundan o‘n besh kun ichida jarimaning ellik foizini to‘lasangiz, qolganidan ozod bo‘lasiz. O‘ttiz kun ichida esa yetmish foizi.",
             "sub": "MJtK 332¹-modda: qaror topshirilgan kundan 15 kun ichida jarimaning 50 foizini to‘lasangiz, qolganidan ozod bo‘lasiz. 30 kun ichida — 70 foizi kifoya.",
             "card": {"pill": "MJtK · 332¹-modda", "rows": [["15 kun ichida", "50%"], ["30 kun ichida", "70%"]], "note": "to‘lasangiz — qolganidan ozodsiz"}},
            {"who": "qiz",
             "tts": "Bu har doim ham amal qiladimi?",
             "sub": "Bu har doim ham amal qiladimi?"},
            {"who": "yigit",
             "tts": "Yo‘q. Qaror ustidan shikoyat qilinsa yoki xuddi shunday qoidabuzarlik bir yil ichida takrorlansa, chegirma yo‘q.",
             "sub": "Yo‘q. Qaror ustidan shikoyat qilinsa yoki xuddi shunday qoidabuzarlik 1 yil ichida takrorlansa — chegirma yo‘q.",
             "card": {"pill": "Chegirma qachon yo‘q?", "steps": ["Qaror ustidan shikoyat qilinsa", "1 yil ichida takrorlansa", "Ayrim moddalar bo‘yicha"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchilarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va haydovchilarga yuboring!", "end": True},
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
             "tts": "Yangi telefoningiz buzuq chiqdimi? Sotuvchi qaytarib olmayaptimi?",
             "sub": "Yangi telefoningiz buzuq chiqdimi? Sotuvchi qaytarib olmayaptimi?"},
            {"who": "yigit",
             "tts": "Iste’molchilar huquqlarini himoya qilish qonunining o‘n uchinchi moddasiga ko‘ra, tanlov sizda: tovarni almashtirish, bepul tuzatish, narxini kamaytirish yoki shartnomani bekor qilib, zararni qoplash.",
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
             "tts": "Yaqiningizdan uy meros qoldimi? Uni qachon rasmiylashtira olasiz?",
             "sub": "Yaqiningizdan uy meros qoldimi? Uni qachon rasmiylashtira olasiz?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining bir ming bir yuz qirq oltinchi moddasiga ko‘ra, merosga bo‘lgan huquq to‘g‘risidagi guvohnoma meros ochilgan kundan olti oy o‘tgach beriladi.",
             "sub": "FK 1146-modda: merosga bo‘lgan huquq to‘g‘risidagi guvohnoma meros ochilgan kundan 6 oy o‘tgach beriladi.",
             "card": {"pill": "Fuqarolik kodeksi · 1146-modda", "big": "6 oy", "note": "meros ochilgan kundan keyin — guvohnoma beriladi"}},
            {"who": "qiz",
             "tts": "Merosni olishni istamasam-chi?",
             "sub": "Merosni olishni istamasam-chi?"},
            {"who": "yigit",
             "tts": "Bir ming bir yuz qirq yettinchi moddaga ko‘ra, istalgan vaqtda voz kechish mumkin: meros ochilgan joydagi notariusga ariza beriladi. Lekin keyin qaytarib bo‘lmaydi.",
             "sub": "FK 1147-modda: istalgan vaqtda voz kechish mumkin — meros ochilgan joydagi notariusga ariza beriladi. Lekin keyin qaytarib bo‘lmaydi.",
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
    {
        "key": "hayot_20261203_qarz",
        "date": "2026-12-03", "slot": "0800",
        "palette": "lavender",
        "hook": "Qarzingizni\nqaytarmayaptimi?",
        "topic": "QARZ",
        "law": "Fuqarolik kodeksi, 733 va 735-moddalar",
        "law_short": "Fuqarolik kodeksi 733, 735-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Qarz berdingiz, endi qaytarmayaptimi? Tilxat olganmisiz?",
             "sub": "Qarz berdingiz, endi qaytarmayaptimi? Tilxat olganmisiz?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining yetti yuz o‘ttiz uchinchi moddasiga ko‘ra, qarz bazaviy hisoblash miqdorining o‘n baravaridan oshsa, yozma shartnoma shart. Tilxat ham yozma shartnoma hisoblanadi.",
             "sub": "FK 733-modda: qarz BHMning 10 baravaridan oshsa, yozma shartnoma shart. Tilxat ham yozma shartnoma hisoblanadi.",
             "card": {"pill": "Fuqarolik kodeksi · 733-modda", "steps": ["Qarz 10 BHMdan oshsa — yozma shakl shart", "Tilxat ham yozma shartnoma hisoblanadi"]}},
            {"who": "qiz",
             "tts": "Muddat kelishilmagan bo‘lsa-chi?",
             "sub": "Muddat kelishilmagan bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Yetti yuz o‘ttiz beshinchi moddaga ko‘ra, siz talab qilgan kundan boshlab o‘ttiz kun ichida qaytarishi kerak. Qaytarmasa, tilxat bilan sudga murojaat qiling.",
             "sub": "FK 735-modda: siz talab qilgan kundan boshlab 30 kun ichida qaytarishi kerak. Qaytarmasa — tilxat bilan sudga murojaat qiling.",
             "card": {"pill": "Fuqarolik kodeksi · 735-modda", "big": "30 kun", "note": "talab qilingan kundan boshlab — muddat belgilanmagan bo‘lsa"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Qarz berdingiz, endi qaytarmayaptimi? 💰\n\n"
            "Fuqarolar o‘rtasidagi qarz summasi bazaviy hisoblash miqdorining 10 baravaridan oshsa, shartnoma yozma shaklda tuzilishi shart. "
            "Qarz oluvchining tilxati bo‘lsa, shartnoma yozma shaklda tuzilgan hisoblanadi.\n"
            "Qaytarish muddati belgilanmagan bo‘lsa — qarz siz talab qilgan kundan boshlab 30 kun ichida qaytarilishi kerak.\n"
            "✅ Qarz berganda tilxat oling; qaytarilmasa — tilxat bilan sudga murojaat qiling.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 733 va 735-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz qarz berganda tilxat olasizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #qarz #tilxat #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261203_haqorat",
        "date": "2026-12-03", "slot": "1300",
        "palette": "peach",
        "hook": "Sizni haqorat\nqilishdimi?",
        "topic": "HAQORAT",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 40 va 41-moddalar",
        "law_short": "MJtK 40, 41-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Sizni ko‘pchilik oldida haqorat qilishdimi? Buning uchun jarima bor.",
             "sub": "Sizni ko‘pchilik oldida haqorat qilishdimi? Buning uchun jarima bor."},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik to‘g‘risidagi kodeksning qirq birinchi moddasiga ko‘ra, haqorat uchun bazaviy hisoblash miqdorining yigirma baravaridan qirq baravarigacha jarima solinadi.",
             "sub": "MJtK 41-modda: haqorat uchun — BHMning 20 baravaridan 40 baravarigacha jarima solinadi.",
             "card": {"pill": "MJtK · 41-modda · Haqorat", "big": "20–40", "note": "BHM baravarida jarima"}},
            {"who": "qiz",
             "tts": "Bila turib yolg‘on gap tarqatsa-chi?",
             "sub": "Bila turib yolg‘on gap tarqatsa-chi?"},
            {"who": "yigit",
             "tts": "Bu tuhmat. Qirqinchi moddaga ko‘ra, jarima yigirma baravardan oltmish baravargacha. Dalillarni saqlab, ichki ishlar organiga murojaat qiling.",
             "sub": "Bu — tuhmat. MJtK 40-modda: jarima 20 baravardan 60 baravargacha. Dalillarni saqlab, ichki ishlar organiga murojaat qiling.",
             "card": {"pill": "MJtK · 40 va 41-moddalar", "rows": [["Haqorat", "20–40"], ["Tuhmat", "20–60"]], "note": "BHM baravarida jarima"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Sizni haqorat qilishdimi? 😠 Buning uchun jarima bor!\n\n"
            "Haqorat — shaxsning sha’ni va qadr-qimmatini qasddan kamsitish: bazaviy hisoblash miqdorining 20 baravaridan 40 baravarigacha jarima.\n"
            "Tuhmat — bila turib yolg‘on, sharmanda qiluvchi uydirmalarni tarqatish: 20 baravardan 60 baravargacha jarima.\n"
            "✅ Dalillarni (guvohlar, yozishmalar) saqlang va ichki ishlar organiga murojaat qiling.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 40 va 41-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizningcha, bu jarima yetarlimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #haqorat #tuhmat #jarima"
        ),
    },
    {
        "key": "hayot_20261203_ajrashish",
        "date": "2026-12-03", "slot": "2100",
        "palette": "mint",
        "hook": "Xotin homilador —\ner ajrasha oladimi?",
        "topic": "AJRASHISH",
        "law": "Oila kodeksi, 39 va 40-moddalar",
        "law_short": "Oila kodeksi 39, 40-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Xotini homilador. Er ajrashish uchun sudga ariza bera oladimi?",
             "sub": "Xotini homilador. Er ajrashish uchun sudga ariza bera oladimi?"},
            {"who": "yigit",
             "tts": "Oila kodeksining o‘ttiz to‘qqizinchi moddasiga ko‘ra, xotinining homiladorlik vaqtida va bola tug‘ilganidan keyin bir yil mobaynida er xotinining roziligisiz nikohdan ajratish to‘g‘risida ish qo‘zg‘atishga haqli emas.",
             "sub": "Oila kodeksi 39-modda: xotinining homiladorlik vaqtida va bola tug‘ilganidan keyin 1 yil mobaynida er xotinining roziligisiz ajrashish to‘g‘risida ish qo‘zg‘atishga haqli emas.",
             "card": {"pill": "Oila kodeksi · 39-modda", "steps": ["Homiladorlik vaqtida", "Bola tug‘ilgach — 1 yil mobaynida", "Xotinning roziligisiz — mumkin emas"]}},
            {"who": "qiz",
             "tts": "Xotin o‘zi ariza bersa-chi?",
             "sub": "Xotin o‘zi ariza bersa-chi?"},
            {"who": "yigit",
             "tts": "Bu cheklov faqat erga tegishli. Qirqinchi moddaga ko‘ra, sud yarashish uchun olti oygacha muhlat berishi mumkin. Ariza berishdan oldin shuni hisobga oling.",
             "sub": "Bu cheklov faqat erga tegishli. 40-modda: sud yarashish uchun 6 oygacha muhlat berishi mumkin. Ariza berishdan oldin shuni hisobga oling.",
             "card": {"pill": "Oila kodeksi · 40-modda", "big": "6 oy", "note": "gacha — yarashish uchun muhlat (sud tayinlashi mumkin)"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Xotin homilador — er ajrasha oladimi? 🤰\n\n"
            "Xotinining homiladorlik vaqtida va bola tug‘ilganidan keyin 1 yil mobaynida er xotinining roziligisiz nikohdan ajratish to‘g‘risida ish qo‘zg‘atishga haqli emas.\n"
            "Bu cheklov faqat erga tegishli. Sud er-xotinga yarashish uchun 6 oygacha muhlat tayinlashi mumkin.\n"
            "✅ Ariza berishdan oldin shu muddatlarni hisobga oling.\n\n"
            "📚 Manba: Oila kodeksi, 39 va 40-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Bu qoida haqida bilarmidingiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #ajrashish #oilakodeksi #oila"
        ),
    },
    {
        "key": "hayot_20261204_firibgar",
        "date": "2026-12-04", "slot": "0800",
        "palette": "sky",
        "hook": "Karta kodingizni\nso‘rashyaptimi?",
        "topic": "FIRIBGARLIK",
        "law": "Jinoyat kodeksi, 168-modda",
        "law_short": "Jinoyat kodeksi 168-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Bank xodimiman, deb qo‘ng‘iroq qilib, karta kodingizni so‘rashyaptimi? Bu firibgarlik!",
             "sub": "«Bank xodimiman», deb qo‘ng‘iroq qilib, karta kodingizni so‘rashyaptimi? Bu — firibgarlik!"},
            {"who": "yigit",
             "tts": "Jinoyat kodeksining bir yuz oltmish sakkizinchi moddasiga ko‘ra, firibgarlik axborot texnologiyalaridan foydalanib sodir etilsa, besh yildan sakkiz yilgacha ozodlikdan mahrum qilishgacha jazo bor.",
             "sub": "JK 168-modda: firibgarlik axborot texnologiyalaridan foydalanib sodir etilsa — 5 yildan 8 yilgacha ozodlikdan mahrum qilishgacha jazo bor.",
             "card": {"pill": "Jinoyat kodeksi · 168-modda", "big": "5–8 yil", "note": "ozodlikdan mahrum qilishgacha (3-qism)"}},
            {"who": "qiz",
             "tts": "Kodni aytib qo‘ygan bo‘lsam-chi?",
             "sub": "Kodni aytib qo‘ygan bo‘lsam-chi?"},
            {"who": "yigit",
             "tts": "Darhol bankka qo‘ng‘iroq qilib, kartani bloklang va ichki ishlar organiga ariza bering. Tasdiqlash kodini hech kimga aytmang.",
             "sub": "Darhol bankka qo‘ng‘iroq qilib, kartani bloklang va ichki ishlar organiga ariza bering. Tasdiqlash kodini hech kimga aytmang!",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Bankka qo‘ng‘iroq qilib, kartani bloklang", "Ichki ishlar organiga ariza bering", "Kodni hech kimga aytmang"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ota-onangizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va ota-onangizga yuboring!", "end": True},
        ],
        "caption": (
            "«Bank xodimiman», deb karta kodingizni so‘rashyaptimi? 📞 Bu — firibgarlik!\n\n"
            "Firibgarlik — aldash yoki ishonchni suiisteʼmol qilish yo‘li bilan o‘zganing mulkini qo‘lga kiritish. "
            "U axborot tizimidan, shu jumladan axborot texnologiyalaridan foydalanib sodir etilsa, jazo og‘irroq: "
            "bazaviy hisoblash miqdorining 300 baravaridan 400 baravarigacha jarima yoki 2 yildan 3 yilgacha axloq tuzatish ishlari "
            "yoxud 5 yildan 8 yilgacha ozodlikdan mahrum qilish (3-qism).\n"
            "✅ Kodni aytib qo‘ygan bo‘lsangiz — darhol bankka qo‘ng‘iroq qilib, kartani bloklang va ichki ishlar organiga ariza bering. "
            "Tasdiqlash kodini hech kimga aytmang.\n\n"
            "📚 Manba: Jinoyat kodeksi, 168-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizga ham shunday qo‘ng‘iroq qilishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #firibgarlik #plastikkarta #ehtiyotboling"
        ),
    },
    {
        "key": "hayot_20261204_ishgatiklash",
        "date": "2026-12-04", "slot": "1300",
        "palette": "teal",
        "hook": "Noqonuniy ishdan\nbo‘shatishdimi?",
        "topic": "ISHGA TIKLASH",
        "law": "Mehnat kodeksi, 560, 561 va 562-moddalar",
        "law_short": "Mehnat kodeksi 560, 561, 562-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Sizni noqonuniy ishdan bo‘shatishdimi? Ishga qaytish mumkin!",
             "sub": "Sizni noqonuniy ishdan bo‘shatishdimi? Ishga qaytish mumkin!"},
            {"who": "yigit",
             "tts": "Mehnat kodeksining besh yuz oltmishinchi moddasiga ko‘ra, ishga tiklash to‘g‘risida sudga uch oy ichida murojaat qilinadi. Muddat buyruq nusxasi topshirilgan kundan hisoblanadi.",
             "sub": "Mehnat kodeksi 560-modda: ishga tiklash to‘g‘risida sudga 3 oy ichida murojaat qilinadi. Muddat buyruq nusxasi topshirilgan kundan hisoblanadi.",
             "card": {"pill": "Mehnat kodeksi · 560-modda", "big": "3 oy", "note": "buyruq nusxasi topshirilgan kundan — sudga murojaat"}},
            {"who": "qiz",
             "tts": "Sud nimani hal qiladi?",
             "sub": "Sud nimani hal qiladi?"},
            {"who": "yigit",
             "tts": "Besh yuz oltmish birinchi moddaga ko‘ra, bo‘shatish g‘ayriqonuniy bo‘lsa, avvalgi ishingizga tiklanasiz va majburiy progul vaqti uchun o‘rtacha ish haqi undiriladi. Buyruq nusxasini albatta oling.",
             "sub": "561-modda: bo‘shatish g‘ayriqonuniy bo‘lsa, avvalgi ishingizga tiklanasiz va majburiy progul vaqti uchun o‘rtacha ish haqi undiriladi. Buyruq nusxasini albatta oling.",
             "card": {"pill": "Mehnat kodeksi · 561, 562-moddalar", "steps": ["Avvalgi ishga tiklash", "Majburiy progul uchun o‘rtacha ish haqi", "Xodim sud xarajatlaridan ozod"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Sizni noqonuniy ishdan bo‘shatishdimi? 💼\n\n"
            "Ishga tiklash to‘g‘risidagi nizo bo‘yicha sudga 3 oy ichida murojaat qilish mumkin — muddat ish beruvchi buyrug‘ining nusxasi "
            "sizga topshirilgan kundan hisoblanadi.\n"
            "Mehnat shartnomasi g‘ayriqonuniy bekor qilingan bo‘lsa, xodim avvalgi ishiga tiklanadi va majburiy progulning butun vaqti uchun "
            "o‘rtacha ish haqi undiriladi. Xodimlar bunday daʼvolar bo‘yicha sud xarajatlaridan ozod qilinadi.\n"
            "✅ Buyruq nusxasini oling va muddatni o‘tkazib yubormang.\n\n"
            "📚 Manba: Mehnat kodeksi, 560, 561 va 562-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizni yoki tanishingizni asossiz bo‘shatishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ishdanboshatish #ishgatiklash"
        ),
    },
    {
        "key": "hayot_20261204_rulda",
        "date": "2026-12-04", "slot": "2100",
        "palette": "lavender",
        "hook": "Rulda telefonda\ngaplashasizmi?",
        "topic": "RULDA TELEFON",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 125 va 128¹-moddalar",
        "law_short": "MJtK 125, 128¹-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Rulda telefonda gaplashasizmi? Jarima bor!",
             "sub": "Rulda telefonda gaplashasizmi? Jarima bor!"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik kodeksining bir yuz yigirma sakkiz prim moddasiga ko‘ra, rulda telefondan foydalanganlik uchun ogohlantirish yoki bazaviy hisoblash miqdorining uch baravari miqdorida jarima solinadi.",
             "sub": "MJtK 128¹-modda: haydash vaqtida telefondan foydalanganlik uchun — ogohlantirish yoki BHMning 3 baravari miqdorida jarima.",
             "card": {"pill": "MJtK · 128¹-modda", "big": "3 BHM", "note": "jarima yoki ogohlantirish — rulda telefon uchun"}},
            {"who": "qiz",
             "tts": "Quloqchin bilan gaplashsam-chi?",
             "sub": "Quloqchin bilan gaplashsam-chi?"},
            {"who": "yigit",
             "tts": "Quloqchin orqali gaplashish mustasno, shuning uchun quloqchin ulang. Kamar taqmaslik uchun esa bir yuz yigirma beshinchi moddaga ko‘ra, bazaviy miqdorning yarmi miqdorida jarima solinishi mumkin.",
             "sub": "Quloqchin orqali gaplashish mustasno, shuning uchun quloqchin ulang. Kamar taqmaslik uchun esa 125-modda: BHMning yarmi miqdorida jarima solinishi mumkin.",
             "card": {"pill": "MJtK · 125 va 128¹-moddalar", "rows": [["Telefon", "3 BHM"], ["Kamarsiz", "½ BHM"]], "note": "jarima yoki ogohlantirish"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchilarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va haydovchilarga yuboring!", "end": True},
        ],
        "caption": (
            "Rulda telefonda gaplashasizmi? 📵 Buning uchun jarima bor!\n\n"
            "Transport vositasini boshqarish vaqtida telefondan foydalanganlik uchun — maʼmuriy ogohlantirish yoki bazaviy hisoblash "
            "miqdorining 3 baravari miqdorida jarima. Telefondan quloqchinlar orqali foydalanish bundan mustasno.\n"
            "Xavfsizlik kamaridan foydalanish qoidalariga rioya etmaslik uchun — ogohlantirish yoki bazaviy hisoblash miqdorining yarmi miqdorida jarima.\n"
            "✅ Yo‘lga chiqishdan oldin quloqchinni ulang va kamarni taqing.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 125 va 128¹-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz rulda quloqchindan foydalanasizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #haydovchi #jarima #yolharakati"
        ),
    },
    {
        "key": "hayot_20261206_tahdid",
        "date": "2026-12-06", "slot": "0800",
        "palette": "peach",
        "hook": "Telegramda tahdid\nqilishyaptimi?",
        "topic": "TAHDID",
        "law": "Jinoyat kodeksi, 112-modda",
        "law_short": "Jinoyat kodeksi 112-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Telegramda sizga o‘ldiraman, deb tahdid qilishyaptimi? Bu jinoyat!",
             "sub": "Telegramda sizga «o‘ldiraman», deb tahdid qilishyaptimi? Bu — jinoyat!"},
            {"who": "yigit",
             "tts": "Jinoyat kodeksining bir yuz o‘n ikkinchi moddasiga ko‘ra, o‘ldirish yoki zo‘rlik ishlatish bilan qo‘rqitish uchun, xavfsirashga yetarli asos bo‘lsa, yigirma besh bazaviy miqdorgacha jarima, jamoat ishlari yoki bir yilgacha axloq tuzatish ishlari tayinlanadi.",
             "sub": "JK 112-modda: o‘ldirish yoki zo‘rlik ishlatish bilan qo‘rqitish uchun, agar xavfsirashga yetarli asos bo‘lsa — BHMning 25 baravarigacha jarima, majburiy jamoat ishlari yoki 1 yilgacha axloq tuzatish ishlari.",
             "card": {"pill": "Jinoyat kodeksi · 112-modda", "steps": ["BHMning 25 baravarigacha jarima", "240 soatgacha majburiy jamoat ishlari", "1 yilgacha axloq tuzatish ishlari"]}},
            {"who": "qiz",
             "tts": "Nima qilishim kerak?",
             "sub": "Nima qilishim kerak?"},
            {"who": "yigit",
             "tts": "Xabarlarni o‘chirmang, skrinshot olib qo‘ying va ichki ishlar organiga ariza bering.",
             "sub": "Xabarlarni o‘chirmang, skrinshot olib qo‘ying va ichki ishlar organiga ariza bering.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Xabarlarni o‘chirmang, skrinshot oling", "Ichki ishlar organiga ariza bering", "Javoban tahdid qilmang"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Telegramda sizga «o‘ldiraman», deb tahdid qilishyaptimi? 📱 Bu — jinoyat!\n\n"
            "O‘ldirish yoki zo‘rlik ishlatish bilan qo‘rqitish, agar bu tahdid amalga oshirilishidan xavfsirash uchun yetarli asoslar mavjud bo‘lsa, "
            "jinoyat hisoblanadi: bazaviy hisoblash miqdorining 25 baravarigacha jarima yoki 240 soatgacha majburiy jamoat ishlari "
            "yoxud 1 yilgacha axloq tuzatish ishlari (1-qism).\n"
            "✅ Xabarlarni o‘chirmang, skrinshot olib qo‘ying va ichki ishlar organiga ariza bering. Javoban tahdid qilmang.\n\n"
            "📚 Manba: Jinoyat kodeksi, 112-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizga internetda tahdid qilishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #tahdid #telegram #jinoyatkodeksi"
        ),
    },
    {
        "key": "hayot_20261206_kafil",
        "date": "2026-12-06", "slot": "1300",
        "palette": "mint",
        "hook": "Kreditga kafil\nbo‘ldingizmi?",
        "topic": "KAFILLIK",
        "law": "Fuqarolik kodeksi, 292, 293 va 295-moddalar",
        "law_short": "Fuqarolik kodeksi 292, 293, 295-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Do‘stingizning kreditiga kafil bo‘ldingizmi? Qarzni siz to‘lashingiz mumkin!",
             "sub": "Do‘stingizning kreditiga kafil bo‘ldingizmi? Qarzni siz to‘lashingiz mumkin!"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining ikki yuz to‘qson uchinchi moddasiga ko‘ra, qarzdor to‘lamasa, kafil odatda u bilan birga solidar javob beradi: asosiy qarz va foizlar uchun ham.",
             "sub": "Fuqarolik kodeksi 293-modda: qarzdor to‘lamasa, kafil odatda u bilan birga solidar javob beradi: asosiy qarz va foizlar uchun ham.",
             "card": {"pill": "Fuqarolik kodeksi · 293-modda", "steps": ["Asosiy qarz", "Foizlar", "Undirish xarajatlari va zararlar"]}},
            {"who": "qiz",
             "tts": "To‘lagan pulim qaytadimi?",
             "sub": "To‘lagan pulim qaytadimi?"},
            {"who": "yigit",
             "tts": "Ikki yuz to‘qson beshinchi moddaga ko‘ra, qarzni to‘lagan kafil o‘sha pulni qarzdordan talab qilishga haqli. Imzolashdan oldin shartnomani o‘qing.",
             "sub": "295-modda: qarzni to‘lagan kafil o‘sha pulni qarzdordan talab qilishga haqli. Imzolashdan oldin shartnomani o‘qing.",
             "card": {"pill": "Fuqarolik kodeksi · 295-modda", "steps": ["To‘lagan pulingizni qarzdordan talab qilasiz", "Kreditordan hujjatlarni oling", "Imzolashdan oldin shartnomani o‘qing"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Do‘stingizning kreditiga kafil bo‘ldingizmi? 🤝 Qarzni siz to‘lashingiz mumkin!\n\n"
            "Kafillik shartnomasi yozma shaklda tuziladi. Qarzdor majburiyatini bajarmasa, qonunda yoki shartnomada boshqacha belgilanmagan bo‘lsa, "
            "kafil u bilan birga solidar javob beradi — asosiy qarz, foizlar, undirish xarajatlari va boshqa zararlar uchun ham.\n"
            "Qarzni to‘lagan kafilga kreditorning huquqlari o‘tadi: to‘lagan pulini qarzdordan talab qilishga haqli.\n"
            "✅ Kafil bo‘lishdan oldin shartnomani diqqat bilan o‘qing; to‘lasangiz — kreditordan hujjatlarni oling.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 292, 293 va 295-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz birovga kafil bo‘lganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #kafil #kredit #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261206_boshash",
        "date": "2026-12-06", "slot": "2100",
        "palette": "sky",
        "hook": "Ishdan bo‘shashga\nqo‘yishmayaptimi?",
        "topic": "ISHDAN BO‘SHASH",
        "law": "Mehnat kodeksi, 160-modda",
        "law_short": "Mehnat kodeksi 160-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Ishdan bo‘shamoqchisiz, lekin rahbar qo‘yib yubormayaptimi?",
             "sub": "Ishdan bo‘shamoqchisiz, lekin rahbar qo‘yib yubormayaptimi?"},
            {"who": "yigit",
             "tts": "Mehnat kodeksining bir yuz oltmishinchi moddasiga ko‘ra, xodim ish beruvchini o‘n to‘rt kalendar kun oldin yozma ogohlantirib, mehnat shartnomasini bekor qilishga haqli. Muddat tugagach, ishni tugatishingiz mumkin.",
             "sub": "Mehnat kodeksi 160-modda: xodim ish beruvchini 14 kalendar kun oldin yozma ogohlantirib, mehnat shartnomasini bekor qilishga haqli. Muddat tugagach, ishni tugatishingiz mumkin.",
             "card": {"pill": "Mehnat kodeksi · 160-modda", "big": "14 kun", "note": "kalendar kun oldin — yozma ogohlantirish"}},
            {"who": "qiz",
             "tts": "Fikrimdan qaytsam-chi?",
             "sub": "Fikrimdan qaytsam-chi?"},
            {"who": "yigit",
             "tts": "Ogohlantirish muddati ichida arizani qaytarib olish mumkin. Arizani yozma bering va qabul qilingani haqida belgi qo‘ydirib oling.",
             "sub": "Ogohlantirish muddati ichida arizani qaytarib olish mumkin. Arizani yozma bering va qabul qilingani haqida belgi qo‘ydirib oling.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Arizani yozma bering, belgi qo‘ydiring", "14 kalendar kun — ogohlantirish muddati", "Muddat ichida arizani qaytarib olish mumkin"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Ishdan bo‘shamoqchisiz, lekin rahbar qo‘yib yubormayaptimi? 🚪\n\n"
            "Xodim ish beruvchini 14 kalendar kun oldin yozma ravishda ogohlantirib, mehnat shartnomasini bekor qilishga haqli. "
            "Muddat ariza ish beruvchi tomonidan olingan kundan keyingi kundan boshlanadi; muddat tugagach, xodim ishni tugatishga haqli, "
            "ish beruvchi esa hujjatlarni berishi va hisob-kitob qilishi shart.\n"
            "Ogohlantirish muddati ichida arizani qaytarib olish mumkin. Ayrim toifalar (masalan, tashkilot rahbari) uchun boshqa muddatlar belgilangan.\n"
            "✅ Arizani yozma bering va qabul qilingani haqida belgi qo‘ydirib oling.\n\n"
            "📚 Manba: Mehnat kodeksi, 160-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizni ishdan bo‘shashga qo‘yishmaganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ishdanboshash #xodim"
        ),
    },
    {
        "key": "hayot_20261207_mulk",
        "date": "2026-12-07", "slot": "0800",
        "palette": "lavender",
        "hook": "Ajrashsangiz, uy\nkimga qoladi?",
        "topic": "UMUMIY MULK",
        "law": "Oila kodeksi, 23, 27 va 28-moddalar",
        "law_short": "Oila kodeksi 23, 27, 28-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Uy erning nomida, ajrashsangiz sizga hech narsa tegmaydimi? Bunday emas!",
             "sub": "Uy erning nomida, ajrashsangiz sizga hech narsa tegmaydimi? Bunday emas!"},
            {"who": "yigit",
             "tts": "Oila kodeksining yigirma uchinchi moddasiga ko‘ra, nikoh davomida orttirilgan mol-mulk, kimning nomiga rasmiylashtirilganidan qat’i nazar, er va xotinning umumiy mulki hisoblanadi.",
             "sub": "Oila kodeksi 23-modda: nikoh davomida orttirilgan mol-mulk, kimning nomiga rasmiylashtirilganidan qat’i nazar, er va xotinning umumiy mulki hisoblanadi.",
             "card": {"pill": "Oila kodeksi · 23-modda", "steps": ["Nikoh davomida orttirilgan mol-mulk — umumiy", "Kimning nomida ekani muhim emas", "Uy ishlari bilan band bo‘lgan ham teng huquqli"]}},
            {"who": "qiz",
             "tts": "Ulushlar qanday bo‘linadi?",
             "sub": "Ulushlar qanday bo‘linadi?"},
            {"who": "yigit",
             "tts": "Yigirma sakkizinchi moddaga ko‘ra, nikoh shartnomasida boshqacha belgilanmagan bo‘lsa, ulushlar teng. Ajrashgandan keyin mulkni bo‘lish uchun sudga uch yil ichida murojaat qiling.",
             "sub": "28-modda: nikoh shartnomasida boshqacha belgilanmagan bo‘lsa, ulushlar teng. Ajrashgandan keyin mulkni bo‘lish uchun sudga 3 yil ichida murojaat qiling.",
             "card": {"pill": "Oila kodeksi · 27, 28-moddalar", "rows": [["Er", "1/2"], ["Xotin", "1/2"], ["Da’vo muddati", "3 yil"]], "note": "nikoh shartnomasida boshqacha bo‘lmasa"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Uy erning nomida — ajrashsangiz sizga hech narsa tegmaydimi? 🏠 Bunday emas!\n\n"
            "Nikoh davomida orttirilgan mol-mulk, qonunda yoki nikoh shartnomasida boshqacha belgilanmagan bo‘lsa, kimning nomiga "
            "rasmiylashtirilganidan qatʼi nazar, er va xotinning umumiy mulki hisoblanadi. Uy ishlari yoki bola parvarishi bilan band bo‘lib, "
            "daromadi bo‘lmagan er yoki xotin ham teng huquqqa ega.\n"
            "Bo‘lishda ulushlar teng deb hisoblanadi (nikoh shartnomasida boshqacha bo‘lmasa); sud ayrim hollarda, masalan, bolalar manfaatini "
            "hisobga olib, bundan chekinishi mumkin. Nikohgacha bo‘lgan mulk, hadya va meros umumiy mulkka kirmaydi.\n"
            "✅ Kelisha olmasangiz — sudga murojaat qiling: ajrashgandan keyin bo‘lish talabi uchun da’vo muddati 3 yil.\n\n"
            "📚 Manba: Oila kodeksi, 23, 27 va 28-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizningcha, mulk teng bo‘linishi to‘g‘rimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #umumiymulk #ajrashish"
        ),
    },
    {
        "key": "hayot_20261207_ijara",
        "date": "2026-12-07", "slot": "1300",
        "palette": "teal",
        "hook": "Ijara haqini birdan\noshirishdimi?",
        "topic": "IJARA",
        "law": "Fuqarolik kodeksi, 603 va 611-moddalar",
        "law_short": "Fuqarolik kodeksi 603, 611-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Kvartira egasi ijara haqini birdan oshirib yubordimi? Bunga haqqi bormi?",
             "sub": "Kvartira egasi ijara haqini birdan oshirib yubordimi? Bunga haqqi bormi?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining olti yuz o‘n birinchi moddasiga ko‘ra, uy-joy uchun to‘lanadigan haqni bir tomonlama o‘zgartirishga yo‘l qo‘yilmaydi. Qonun yoki shartnomada nazarda tutilgan hollar bundan mustasno.",
             "sub": "Fuqarolik kodeksi 611-modda: uy-joy uchun to‘lanadigan haqni bir tomonlama o‘zgartirishga yo‘l qo‘yilmaydi. Qonun yoki shartnomada nazarda tutilgan hollar bundan mustasno.",
             "card": {"pill": "Fuqarolik kodeksi · 611-modda", "steps": ["Ijara haqi kelishuv bilan belgilanadi", "Bir tomonlama o‘zgartirish mumkin emas", "Istisno: qonun yoki shartnomada bo‘lsa"]}},
            {"who": "qiz",
             "tts": "Shartnoma og‘zaki bo‘lsa-chi?",
             "sub": "Shartnoma og‘zaki bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Olti yuz uchinchi moddaga ko‘ra, uy-joyni ijaraga berish shartnomasi yozma shaklda tuziladi. Yozma shartnoma tuzing va ijara haqini aniq yozing.",
             "sub": "603-modda: uy-joyni ijaraga berish shartnomasi yozma shaklda tuziladi. Yozma shartnoma tuzing va ijara haqini aniq yozing.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Yozma shartnoma tuzing (603-modda)", "Ijara haqi va muddatni aniq yozing", "Soliq organida hisobga qo‘ydiring"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ijarada turadiganlarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va ijarada turadiganlarga yuboring!", "end": True},
        ],
        "caption": (
            "Kvartira egasi ijara haqini birdan oshirib yubordimi? 🔑 Bunga haqqi bormi?\n\n"
            "Uy-joy uchun to‘lanadigan haq miqdori taraflarning kelishuvi bilan belgilanadi va uni bir tomonlama o‘zgartirishga yo‘l qo‘yilmaydi — "
            "qonun yoki shartnomada nazarda tutilgan hollar bundan mustasno.\n"
            "Uy-joyni ijaraga berish shartnomasi yozma shaklda tuziladi; fuqarolar o‘rtasidagi shartnoma davlat soliq organlarida hisobga qo‘yilishi lozim.\n"
            "✅ Yozma shartnoma tuzing, ijara haqi va muddatni unda aniq yozing.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 603 va 611-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz ijarada shartnoma bilan turasizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #ijara #kvartira #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261207_tatil",
        "date": "2026-12-07", "slot": "2100",
        "palette": "peach",
        "hook": "Ta’tilga\nchiqarishmayaptimi?",
        "topic": "MEHNAT TA’TILI",
        "law": "Mehnat kodeksi, 217, 227 va 233-moddalar",
        "law_short": "Mehnat kodeksi 217, 227, 233-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Bir yildan beri ishlaysiz, lekin ta’tilga chiqarishmayaptimi?",
             "sub": "Bir yildan beri ishlaysiz, lekin ta’tilga chiqarishmayaptimi?"},
            {"who": "yigit",
             "tts": "Mehnat kodeksining ikki yuz o‘n yettinchi moddasiga ko‘ra, har yilgi asosiy ta’til kamida yigirma bir kalendar kun. Birinchi ish yilida ta’til huquqi olti oy uzluksiz ishlagandan keyin yuzaga keladi.",
             "sub": "Mehnat kodeksi 217-modda: har yilgi asosiy ta’til kamida 21 kalendar kun. Birinchi ish yilida ta’til huquqi 6 oy uzluksiz ishlagandan keyin yuzaga keladi.",
             "card": {"pill": "Mehnat kodeksi · 217, 227-moddalar", "rows": [["Eng kam", "21 kun"], ["1-yilda", "6 oy"]], "note": "kalendar kun · 1-yilda 6 oy ishlagach"}},
            {"who": "qiz",
             "tts": "Ta’til puli qachon beriladi?",
             "sub": "Ta’til puli qachon beriladi?"},
            {"who": "yigit",
             "tts": "Ikki yuz o‘ttiz uchinchi moddaga ko‘ra, ta’til puli ta’til boshlanguniga qadar oxirgi ish kunidan kechiktirmay to‘lanadi. Ta’til so‘rab, yozma ariza bering.",
             "sub": "233-modda: ta’til puli ta’til boshlanguniga qadar oxirgi ish kunidan kechiktirmay to‘lanadi. Ta’til so‘rab, yozma ariza bering.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Ta’til so‘rab, yozma ariza bering", "Ta’til puli — ta’tildan oldingi oxirgi ish kunigacha", "Olinmagan ta’til uchun bo‘shashda kompensatsiya"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Bir yildan beri ishlaysiz, lekin taʼtilga chiqarishmayaptimi? 🏖\n\n"
            "Har yilgi asosiy eng kam mehnat taʼtilining davomiyligi — 21 kalendar kun. Birinchi ish yili uchun taʼtildan foydalanish huquqi "
            "shu ish beruvchida 6 oy uzluksiz ishlagandan keyin yuzaga keladi (kelishuv bilan undan oldin ham berilishi mumkin).\n"
            "Taʼtil vaqti uchun haq taʼtil boshlanguniga qadar oxirgi ish kunidan kechiktirmay to‘lanadi. Mehnat shartnomasi bekor qilinganda "
            "foydalanilmagan taʼtillar uchun pulli kompensatsiya to‘lanadi (234-modda).\n"
            "✅ Taʼtil so‘rab, yozma ariza bering.\n\n"
            "📚 Manba: Mehnat kodeksi, 217, 227 va 233-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz bu yil taʼtilga chiqdingizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #tatil #xodim"
        ),
    },
    {
        "key": "hayot_20261208_sinov",
        "date": "2026-12-08", "slot": "0800",
        "palette": "sky",
        "hook": "Sinov muddati\n6 oymi?",
        "topic": "SINOV MUDDATI",
        "law": "Mehnat kodeksi, 129, 130 va 132-moddalar",
        "law_short": "Mehnat kodeksi 129, 130, 132-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishga kirdingiz, sinov muddati olti oy deyishdimi? Bu qonuniymi?",
             "sub": "Ishga kirdingiz, sinov muddati 6 oy deyishdimi? Bu qonuniymi?"},
            {"who": "yigit",
             "tts": "Mehnat kodeksining bir yuz o‘ttizinchi moddasiga ko‘ra, dastlabki sinov muddati uch oydan oshmasligi kerak. Faqat rahbarlar va bosh buxgalter uchun olti oygacha bo‘lishi mumkin.",
             "sub": "Mehnat kodeksi 130-modda: dastlabki sinov muddati 3 oydan oshmasligi kerak. Faqat rahbarlar va bosh buxgalter uchun 6 oygacha bo‘lishi mumkin.",
             "card": {"pill": "Mehnat kodeksi · 130-modda", "rows": [["Xodimlar", "3 oy"], ["Rahbarlar", "6 oy"]], "note": "sinov muddati — ko‘pi bilan"}},
            {"who": "qiz",
             "tts": "Sinov davrida bo‘shatishsa-chi?",
             "sub": "Sinov davrida bo‘shatishsa-chi?"},
            {"who": "yigit",
             "tts": "Bir yuz o‘ttiz ikkinchi moddaga ko‘ra, ish beruvchi kamida uch kun oldin yozma ogohlantirishi va sababini ko‘rsatishi shart. Sinov sharti mehnat shartnomangizda yozilganini tekshiring.",
             "sub": "132-modda: ish beruvchi kamida 3 kun oldin yozma ogohlantirishi va sababini ko‘rsatishi shart. Sinov sharti mehnat shartnomangizda yozilganini tekshiring.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Shartnomada sinov sharti bormi — tekshiring", "Yozilmagan bo‘lsa — sinovsiz qabul qilingansiz", "Bo‘shatishda: 3 kun oldin yozma ogohlantirish"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ish izlayotganlarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va ish izlayotganlarga yuboring!", "end": True},
        ],
        "caption": (
            "Ishga kirdingiz, sinov muddati 6 oy deyishdimi? 🧐 Bu qonuniymi?\n\n"
            "Dastlabki sinov muddati 3 oydan oshmasligi kerak; faqat tashkilot rahbari, uning o‘rinbosarlari, bosh buxgalter va "
            "alohida bo‘linma rahbari uchun — 6 oygacha. Sinov mehnat shartnomasida shartlashilgan bo‘lishi kerak, aks holda xodim sinovsiz qabul qilingan hisoblanadi.\n"
            "Sinov davrida shartnomani bekor qilish uchun ikkinchi taraf kamida 3 kun oldin yozma ogohlantiriladi; ish beruvchi sababini ko‘rsatishi shart.\n"
            "✅ Mehnat shartnomangizda sinov sharti va muddati qanday yozilganini tekshiring.\n\n"
            "📚 Manba: Mehnat kodeksi, 129, 130 va 132-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizga necha oy sinov muddati qo‘yishgan? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #sinovmuddati #ish"
        ),
    },
    {
        "key": "hayot_20261208_zakalat",
        "date": "2026-12-08", "slot": "1300",
        "palette": "lavender",
        "hook": "Zakalat berdingiz,\nsotuvchi aynidimi?",
        "topic": "ZAKALAT",
        "law": "Fuqarolik kodeksi, 311 va 312-moddalar",
        "law_short": "Fuqarolik kodeksi 311, 312-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Uy uchun zakalat berdingiz, sotuvchi esa aynib qoldimi?",
             "sub": "Uy uchun zakalat berdingiz, sotuvchi esa aynib qoldimi?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining uch yuz o‘n ikkinchi moddasiga ko‘ra, shartnoma bajarilmasligi uchun zakalat olgan taraf javobgar bo‘lsa, uni ikki baravar qilib qaytarishi shart. Bergan taraf javobgar bo‘lsa, zakalat qaytmaydi.",
             "sub": "Fuqarolik kodeksi 312-modda: shartnoma bajarilmasligi uchun zakalat olgan taraf javobgar bo‘lsa, uni 2 baravar qilib qaytarishi shart. Bergan taraf javobgar bo‘lsa, zakalat qaytmaydi.",
             "card": {"pill": "Fuqarolik kodeksi · 312-modda", "steps": ["Olgan taraf javobgar — 2 baravar qaytaradi", "Bergan taraf javobgar — zakalat qaytmaydi", "Kelishib bekor qilinsa — zakalat qaytariladi"]}},
            {"who": "qiz",
             "tts": "Og‘zaki kelishgan bo‘lsak-chi?",
             "sub": "Og‘zaki kelishgan bo‘lsak-chi?"},
            {"who": "yigit",
             "tts": "Uch yuz o‘n birinchi moddaga ko‘ra, zakalat kelishuvi summadan qat’i nazar yozma tuziladi. Shubha bo‘lsa, bu pul bo‘nak deb hisoblanadi. Tilxatda zakalat deb aniq yozdiring.",
             "sub": "311-modda: zakalat kelishuvi summadan qat’i nazar yozma tuziladi. Shubha bo‘lsa, bu pul bo‘nak deb hisoblanadi. Tilxatda «zakalat» deb aniq yozdiring.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Kelishuvni yozma tuzing (311-modda)", "Hujjatda «zakalat» deb aniq yozdiring", "Shubha bo‘lsa — bo‘nak deb hisoblanadi"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va uy olayotganlarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va uy olayotganlarga yuboring!", "end": True},
        ],
        "caption": (
            "Uy yoki mashina uchun zakalat berdingiz, sotuvchi esa aynib qoldimi? 🏠\n\n"
            "Shartnomaning bajarilmasligi uchun zakalat olgan taraf javobgar bo‘lsa, u zakalatni ikki baravar qilib qaytarishi shart "
            "(qonunda boshqacha tartib nazarda tutilmagan bo‘lsa). Zakalat bergan taraf javobgar bo‘lsa — zakalat ikkinchi tarafda qoladi.\n"
            "Zakalat to‘g‘risidagi kelishuv summasidan qatʼi nazar yozma tuzilishi kerak; shubha bo‘lsa, to‘langan pul bo‘nak deb hisoblanadi.\n"
            "✅ Pul berayotganda yozma hujjat tuzing va unda «zakalat» deb aniq yozdiring.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 311 va 312-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz zakalatni qog‘oz bilan berasizmi yoki og‘zaki? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #zakalat #uysavdosi #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261208_bezorilik",
        "date": "2026-12-08", "slot": "2100",
        "palette": "mint",
        "hook": "Ko‘chada so‘kinsa,\njazo bormi?",
        "topic": "MAYDA BEZORILIK",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 183-modda",
        "law_short": "MJtK 183-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Ko‘chada baland ovozda so‘kinganlar jazolanadimi? Ha, hatto qamoq ham bor!",
             "sub": "Ko‘chada baland ovozda so‘kinganlar jazolanadimi? Ha, hatto qamoq ham bor!"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik to‘g‘risidagi kodeksning bir yuz sakson uchinchi moddasiga ko‘ra, jamoat joyida uyatli so‘zlar bilan so‘kinish yoki fuqarolarga haqoratomuz shilqimlik qilish mayda bezorilik hisoblanadi.",
             "sub": "MJtK 183-modda: jamoat joyida uyatli so‘zlar bilan so‘kinish yoki fuqarolarga haqoratomuz shilqimlik qilish mayda bezorilik hisoblanadi.",
             "card": {"pill": "MJtK · 183-modda", "steps": ["Jamoat joyida uyatli so‘zlar bilan so‘kinish", "Fuqarolarga haqoratomuz shilqimlik qilish", "Jamoat tartibini buzuvchi shunga o‘xshash harakatlar"]}},
            {"who": "qiz",
             "tts": "Jazosi qanday?",
             "sub": "Jazosi qanday?"},
            {"who": "yigit",
             "tts": "Bazaviy hisoblash miqdorining uch baravaridan besh baravarigacha jarima yoki o‘n besh sutkagacha ma’muriy qamoq. Bunday holatga duch kelsangiz, bir yuz ikki raqamiga qo‘ng‘iroq qiling.",
             "sub": "Bazaviy hisoblash miqdorining 3 baravaridan 5 baravarigacha jarima yoki 15 sutkagacha ma’muriy qamoq. Bunday holatga duch kelsangiz, 102 raqamiga qo‘ng‘iroq qiling.",
             "card": {"pill": "Jazo · 183-modda", "rows": [["Jarima", "3–5 BHM"], ["Qamoq", "15 sutka"]], "note": "jarima yoki 15 sutkagacha qamoq"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Ko‘chada baland ovozda so‘kinganlar jazolanadimi? 🤬 Ha, hatto qamoq ham bor!\n\n"
            "Jamoat joylarida uyatli so‘zlar bilan so‘kinish, fuqarolarga haqoratomuz shilqimlik qilish hamda jamoat tartibini va "
            "fuqarolarning osoyishtaligini buzuvchi shunga o‘xshash harakatlar — mayda bezorilik.\n"
            "Jazosi: bazaviy hisoblash miqdorining 3 baravaridan 5 baravarigacha jarima yoki 15 sutkagacha maʼmuriy qamoq.\n"
            "✅ Bunday holatga duch kelsangiz, janjalga aralashmang — 102 raqamiga qo‘ng‘iroq qiling.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 183-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Ko‘chada shunday holatga guvoh bo‘lganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #maydabezorilik #jamoattartibi #mjtk"
        ),
    },
    {
        "key": "hayot_20261209_qaytarish",
        "date": "2026-12-09", "slot": "0800",
        "palette": "sky",
        "hook": "Olgan kiyimingiz\nyoqmay qoldimi?",
        "topic": "TOVARNI ALMASHTIRISH",
        "law": "“Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risida”gi Qonun, 18-modda",
        "law_short": "Isteʼmolchilar huquqlari qonuni 18-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Kecha olgan kiyimingiz yoqmay qoldimi? Almashtirsa bo‘ladimi?",
             "sub": "Kecha olgan kiyimingiz yoqmay qoldimi? Almashtirsa bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Iste’molchilar huquqlari qonunining o‘n sakkizinchi moddasiga ko‘ra, sifatli nooziq-ovqat tovarini xarid kunidan boshlab o‘n kun ichida almashtirib olishingiz mumkin. Shunday tovar sotuvda bo‘lmasa, pulingiz qaytariladi.",
             "sub": "Isteʼmolchilar huquqlari qonuni, 18-modda: sifatli nooziq-ovqat tovarini xarid kunidan boshlab 10 kun ichida almashtirib olishingiz mumkin. Shunday tovar sotuvda bo‘lmasa, pulingiz qaytariladi.",
             "card": {"pill": "Isteʼmolchilar qonuni · 18-modda", "big": "10 kun", "note": "xarid kunidan — almashtirish yoki pulni qaytarish"}},
            {"who": "qiz",
             "tts": "Buning sharti bormi?",
             "sub": "Buning sharti bormi?"},
            {"who": "yigit",
             "tts": "Ha. Tovardan foydalanilmagan, u shikastlanmagan va qadog‘i bilan bo‘lishi kerak. Chek yoki boshqa dalilni saqlang. Ayrim tovarlar almashtirilmaydi.",
             "sub": "Ha. Tovardan foydalanilmagan, u shikastlanmagan va qadog‘i bilan bo‘lishi kerak. Chek yoki boshqa dalilni saqlang. Ayrim tovarlar almashtirilmaydi.",
             "card": {"pill": "Shartlari", "steps": ["Foydalanilmagan va shikastlanmagan", "Qadog‘i bilan qaytariladi", "Xaridni tasdiqlovchi chek yoki dalil"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Kecha olgan kiyim yoki poyabzal yoqmay qoldimi? 👗 Do‘kon almashtirib berishi shartmi?\n\n"
            "Maqbul sifatli nooziq-ovqat tovarini xarid qilgan kuningizdan eʼtiboran 10 kun ichida o‘sha sotuvchidan ayni shunday tovarga almashtirib olishga, "
            "bunday tovar sotuvda bo‘lmasa — pulini qaytarib olishga haqlisiz.\n"
            "Sharti: tovardan foydalanilmagan, u shikastlanmagan, qadog‘i bilan qaytarilgan, isteʼmol xususiyatlari saqlangan va shu sotuvchidan olinganini tasdiqlovchi asos bo‘lishi kerak.\n"
            "Almashtirib berilmaydigan tovarlar ro‘yxatini Hukumat belgilaydi.\n"
            "✅ Chekni va qadoqni kamida 10 kun saqlang.\n\n"
            "📚 Manba: “Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risida”gi Qonun, 18-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Do‘kon sizga tovarni almashtirib berganmi yoki rad etganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #istemolchi #xaridor #tovarniqaytarish"
        ),
    },
    {
        "key": "hayot_20261209_suvbosdi",
        "date": "2026-12-09", "slot": "1300",
        "palette": "peach",
        "hook": "Qo‘shni uyingizni\nsuv bostirdimi?",
        "topic": "ZARARNI QOPLASH",
        "law": "Fuqarolik kodeksi, 14 va 985-moddalar",
        "law_short": "Fuqarolik kodeksi 14, 985-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Yuqori qavatdagi qo‘shni uyingizni suv bostirdimi? Ta’mirni kim to‘laydi?",
             "sub": "Yuqori qavatdagi qo‘shni uyingizni suv bostirdimi? Ta’mirni kim to‘laydi?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining to‘qqiz yuz sakson beshinchi moddasiga ko‘ra, g‘ayriqonuniy harakat yoki harakatsizlik tufayli mol-mulkka yetkazilgan zarar uni yetkazgan shaxs tomonidan to‘liq hajmda qoplanishi lozim.",
             "sub": "Fuqarolik kodeksi 985-modda: g‘ayriqonuniy harakat yoki harakatsizlik tufayli mol-mulkka yetkazilgan zarar uni yetkazgan shaxs tomonidan to‘liq hajmda qoplanishi lozim.",
             "card": {"pill": "Fuqarolik kodeksi · 985-modda", "big": "100%", "note": "zarar to‘liq hajmda qoplanadi"}},
            {"who": "qiz",
             "tts": "U aybim yo‘q desa-chi?",
             "sub": "U «aybim yo‘q» desa-chi?"},
            {"who": "yigit",
             "tts": "Zarar o‘z aybi bilan yetkazilmaganini uning o‘zi isbotlashi kerak. Siz esa zararni suratga oling, dalolatnoma tuzdiring va xarajatlarni hisoblating. Kelisha olmasangiz, sudga boring.",
             "sub": "Zarar o‘z aybi bilan yetkazilmaganini uning o‘zi isbotlashi kerak. Siz esa zararni suratga oling, dalolatnoma tuzdiring va xarajatlarni hisoblating. Kelisha olmasangiz, sudga boring.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Zararni suratga va videoga oling", "Dalolatnoma tuzdiring, xarajatni hisoblating", "Kelisha olmasangiz — sudga murojaat"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va qo‘shnilaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Yuqori qavatdagi qo‘shni uyingizni suv bostirdimi? 💧 Taʼmirni kim to‘laydi?\n\n"
            "G‘ayriqonuniy harakat (harakatsizlik) tufayli fuqaroning mol-mulkiga yetkazilgan zarar uni yetkazgan shaxs tomonidan to‘liq hajmda qoplanishi lozim. "
            "Zarar yetkazgan shaxs zarar o‘z aybi bilan yetkazilmaganini isbotlasa, javobgarlikdan ozod bo‘ladi.\n"
            "Zarar — buzilgan huquqni tiklash xarajatlari, mol-mulkning yo‘qolishi yoki shikastlanishi (haqiqiy zarar) va boy berilgan foyda.\n"
            "✅ Zararni suratga oling, dalolatnoma tuzdiring, xarajatlarni hisoblating; kelisha olmasangiz — sudga murojaat qiling.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 14 va 985-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizni ham qo‘shni suv bostirganmi? Qanday hal bo‘ldi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #qoshni #zararniqoplash #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261209_otaona",
        "date": "2026-12-09", "slot": "2100",
        "palette": "teal",
        "hook": "Ota-onaga yordam —\nqonuniy burchmi?",
        "topic": "OTA-ONA TA’MINOTI",
        "law": "Oila kodeksi, 109 va 110-moddalar",
        "law_short": "Oila kodeksi 109, 110-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Keksa ota-onasiga yordam bermaydigan farzand javob beradimi?",
             "sub": "Keksa ota-onasiga yordam bermaydigan farzand javob beradimi?"},
            {"who": "yigit",
             "tts": "Oila kodeksining bir yuz to‘qqizinchi moddasiga ko‘ra, voyaga yetgan, mehnatga layoqatli bolalar mehnatga layoqatsiz, yordamga muhtoj ota-onasiga ta’minot berishlari va ularga g‘amxo‘rlik qilishlari shart.",
             "sub": "Oila kodeksi 109-modda: voyaga yetgan, mehnatga layoqatli bolalar mehnatga layoqatsiz, yordamga muhtoj ota-onasiga ta’minot berishlari va ularga g‘amxo‘rlik qilishlari shart.",
             "card": {"pill": "Oila kodeksi · 109-modda", "steps": ["Voyaga yetgan, mehnatga layoqatli bolalar", "Mehnatga layoqatsiz, muhtoj ota-onaga", "Ta’minot berish va g‘amxo‘rlik — shart"]}},
            {"who": "qiz",
             "tts": "Farzand bosh tortsa-chi?",
             "sub": "Farzand bosh tortsa-chi?"},
            {"who": "yigit",
             "tts": "Bir yuz o‘ninchi moddaga ko‘ra, miqdorni sud belgilaydi. U mehnatga haq to‘lash eng kam miqdorining o‘n bir butun yuzdan yetmish besh foizidan kam bo‘lmaydi. Ota-ona sudga murojaat qilishi mumkin.",
             "sub": "110-modda: miqdorni sud belgilaydi. U mehnatga haq to‘lash eng kam miqdorining 11,75 foizidan kam bo‘lmaydi. Ota-ona sudga murojaat qilishi mumkin.",
             "card": {"pill": "Oila kodeksi · 110-modda", "big": "11,75%", "note": "mehnatga haq to‘lash eng kam miqdoridan — kam bo‘lmaydi"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Keksa ota-onasiga yordam bermaydigan farzand qonun oldida javob beradimi? 👵\n\n"
            "Voyaga yetgan, mehnatga layoqatli bolalar mehnatga layoqatsiz, yordamga muhtoj ota-onasiga taʼminot berishlari va ular to‘g‘risida g‘amxo‘rlik qilishlari shart.\n"
            "Farzandlar ixtiyoriy yordam berishdan bo‘yin tovlasa, taʼminot miqdorini sud bolalarning oilaviy va moddiy ahvolini hisobga olib belgilaydi; "
            "u mehnatga haq to‘lash eng kam miqdorining 11,75 foizidan kam bo‘lmasligi kerak. Sud barcha voyaga yetgan, mehnatga layoqatli farzandlarni hisobga oladi.\n"
            "✅ Kelishib bo‘lmasa, ota-ona sudga murojaat qilishi mumkin.\n\n"
            "📚 Manba: Oila kodeksi, 109 va 110-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Ota-onaga g‘amxo‘rlik haqida siz nima deysiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #otaona #farzandburchi"
        ),
    },
    {
        "key": "hayot_20261210_otaona",
        "date": "2026-12-10", "slot": "0800",
        "palette": "peach",
        "hook": "Ota-onaga ham\naliment bormi?",
        "topic": "OTA-ONA TA’MINOTI",
        "law": "Oila kodeksi, 109 va 110-moddalar",
        "law_short": "Oila kodeksi 109, 110-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Keksa ota-onaga yordam bermagan farzanddan aliment undirilishini bilasizmi?",
             "sub": "Keksa ota-onaga yordam bermagan farzanddan aliment undirilishini bilasizmi?"},
            {"who": "yigit",
             "tts": "Oila kodeksining bir yuz to‘qqizinchi moddasiga ko‘ra, voyaga yetgan, mehnatga layoqatli farzand mehnatga layoqatsiz, yordamga muhtoj ota-onasiga ta’minot berishi shart.",
             "sub": "Oila kodeksi 109-modda: voyaga yetgan, mehnatga layoqatli farzand mehnatga layoqatsiz, yordamga muhtoj ota-onasiga ta’minot berishi shart.",
             "card": {"pill": "Oila kodeksi · 109-modda", "steps": ["Farzand: voyaga yetgan, mehnatga layoqatli", "Ota-ona: mehnatga layoqatsiz, yordamga muhtoj", "Ta’minot berish va g‘amxo‘rlik qilish — shart"]}},
            {"who": "qiz",
             "tts": "Miqdori qancha bo‘ladi?",
             "sub": "Miqdori qancha bo‘ladi?"},
            {"who": "yigit",
             "tts": "Miqdorni sud farzandlarning oilaviy va moddiy ahvoliga qarab belgilaydi. Bir yuz o‘ninchi moddaga ko‘ra, u eng kam ish haqining o‘n bir butun yuzdan yetmish besh foizidan kam bo‘lmasligi kerak. Kelishilmasa, sudga murojaat qiling.",
             "sub": "Miqdorni sud farzandlarning oilaviy va moddiy ahvoliga qarab belgilaydi. 110-modda: u eng kam ish haqining 11,75 foizidan kam bo‘lmasligi kerak. Kelishilmasa, sudga murojaat qiling.",
             "card": {"pill": "Eng kam miqdor · 110-modda", "big": "11,75%", "note": "eng kam ish haqidan kam bo‘lmasligi kerak"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va aka-ukalaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va aka-ukalaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Keksa ota-onaga yordam bermagan farzanddan aliment undiriladimi? 👵 Ha!\n\n"
            "Voyaga yetgan, mehnatga layoqatli farzandlar mehnatga layoqatsiz, yordamga muhtoj ota-onasiga taʼminot berishi va ular to‘g‘risida g‘amxo‘rlik qilishi shart.\n"
            "Ixtiyoriy yordam berilmasa, miqdorni sud farzandlarning oilaviy va moddiy ahvolini hisobga olib belgilaydi; u mehnatga haq to‘lash eng kam miqdorining 11,75 foizidan kam bo‘lmasligi kerak. Sud barcha voyaga yetgan, mehnatga layoqatli farzandlarni hisobga oladi.\n"
            "✅ Avval o‘zaro kelishing; kelisha olmasangiz — sudga murojaat qilinadi.\n\n"
            "📚 Manba: Oila kodeksi, 109 va 110-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Ota-onaga g‘amxo‘rlik — qarzmi yoki burchmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #otaona #aliment #oilakodeksi"
        ),
    },
    {
        "key": "hayot_20261210_almashtirish",
        "date": "2026-12-10", "slot": "1300",
        "palette": "teal",
        "hook": "Xarid yoqmadimi?\n10 kun bor!",
        "topic": "TOVARNI ALMASHTIRISH",
        "law": "Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risidagi qonun, 18-modda",
        "law_short": "Isteʼmolchilar huquqlari qonuni 18-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Kecha olgan kiyimingiz yoqmay qoldimi? Qaytarish mumkinmi?",
             "sub": "Kecha olgan kiyimingiz yoqmay qoldimi? Qaytarish mumkinmi?"},
            {"who": "yigit",
             "tts": "Iste’molchilar huquqlari to‘g‘risidagi qonunning o‘n sakkizinchi moddasiga ko‘ra, sifatli nooziq-ovqat tovarini o‘n kun ichida sotuvchidan almashtirib olish mumkin. Bunday tovar bo‘lmasa, pulingiz qaytariladi.",
             "sub": "Isteʼmolchilar huquqlari qonuni 18-modda: sifatli nooziq-ovqat tovarini xarid kunidan 10 kun ichida sotuvchidan almashtirib olish mumkin. Bunday tovar bo‘lmasa, pulingiz qaytariladi.",
             "card": {"pill": "Isteʼmolchilar qonuni · 18-modda", "big": "10 kun", "note": "xarid kunidan — nooziq-ovqat tovari uchun"}},
            {"who": "qiz",
             "tts": "Har qanday holatdami?",
             "sub": "Har qanday holatdami?"},
            {"who": "yigit",
             "tts": "Yo‘q. Tovar ishlatilmagan, shikastlanmagan, qadog‘i bilan bo‘lishi va xaridingizni isbotlashingiz kerak. Ayrim tovarlar almashtirilmaydi. Shuning uchun chekni saqlang.",
             "sub": "Yo‘q. Tovar ishlatilmagan, shikastlanmagan, qadog‘i bilan bo‘lishi va xaridingizni isbotlashingiz kerak. Ayrim tovarlar almashtirilmaydi. Shuning uchun chekni saqlang.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Tovarni ishlatmang, qadog‘ini saqlang", "Chekni saqlang — xaridni isbotlaydi", "10 kun ichida sotuvchiga murojaat qiling"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Olgan kiyimingiz yoqmay qoldimi? 🛍 Uni almashtirishga 10 kuningiz bor!\n\n"
            "Maqbul sifatli nooziq-ovqat tovarini xarid qilingan kundan boshlab 10 kun ichida o‘sha sotuvchidan almashtirib olish mumkin; almashtirish uchun kerakli tovar sotuvda bo‘lmasa — pul qaytariladi.\n"
            "Shartlari: tovar foydalanilmagan, shikastlanmagan, qadog‘i bilan, isteʼmol xususiyatlari saqlangan bo‘lishi va shu sotuvchidan olingani isbotlanishi kerak. Almashtirilmaydigan tovarlar ro‘yxatini hukumat belgilaydi.\n"
            "✅ Chekni va qadoqni saqlang, 10 kun ichida sotuvchiga murojaat qiling.\n\n"
            "📚 Manba: Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risidagi qonun, 18-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Do‘kon tovarni qaytarib olishdan bosh tortganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #istemolchi #xarid #tovarqaytarish"
        ),
    },
    {
        "key": "hayot_20261210_suvbosdi",
        "date": "2026-12-10", "slot": "2100",
        "palette": "lavender",
        "hook": "Qo‘shni uyingizni\nsuv bostirdimi?",
        "topic": "ZARARNI QOPLASH",
        "law": "Fuqarolik kodeksi, 985-modda",
        "law_short": "Fuqarolik kodeksi 985-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Yuqoridagi qo‘shni uyingizni suv bostirdimi? Ta’mir pulini kim to‘laydi?",
             "sub": "Yuqoridagi qo‘shni uyingizni suv bostirdimi? Ta’mir pulini kim to‘laydi?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining to‘qqiz yuz sakson beshinchi moddasiga ko‘ra, g‘ayriqonuniy harakat yoki harakatsizlik tufayli mol-mulkingizga yetkazilgan zarar uni yetkazgan shaxs tomonidan to‘liq hajmda qoplanishi lozim.",
             "sub": "Fuqarolik kodeksi 985-modda: g‘ayriqonuniy harakat yoki harakatsizlik tufayli mol-mulkingizga yetkazilgan zarar uni yetkazgan shaxs tomonidan to‘liq hajmda qoplanishi lozim.",
             "card": {"pill": "Fuqarolik kodeksi · 985-modda", "big": "100%", "note": "zarar to‘liq hajmda qoplanadi"}},
            {"who": "qiz",
             "tts": "Qo‘shni aybim yo‘q desa-chi?",
             "sub": "Qo‘shni «aybim yo‘q» desa-chi?"},
            {"who": "yigit",
             "tts": "Aybi yo‘qligini uning o‘zi isbotlashi kerak. Siz zararni suratga oling, dalolatnoma tuzdiring va xarajatni hisoblating. Kelishilmasa, sudga murojaat qiling.",
             "sub": "Aybi yo‘qligini uning o‘zi isbotlashi kerak. Siz zararni suratga oling, dalolatnoma tuzdiring va xarajatni hisoblating. Kelishilmasa, sudga murojaat qiling.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Zararni suratga va videoga oling", "Dalolatnoma tuzdiring, xarajatni hisoblating", "Kelisha olmasangiz — sudga murojaat qiling"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va qo‘shnilaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Yuqori qavatdagi qo‘shni uyingizni suv bostirdimi? 💧 Taʼmir pulini kim to‘laydi?\n\n"
            "G‘ayriqonuniy harakat (harakatsizlik) tufayli fuqaroning shaxsiga yoki mol-mulkiga yetkazilgan zarar uni yetkazgan shaxs tomonidan to‘liq hajmda qoplanishi lozim.\n"
            "Zarar yetkazgan shaxs zarar o‘z aybi bilan yetkazilmaganini isbotlasagina to‘lashdan ozod qilinadi.\n"
            "✅ Zararni suratga oling, dalolatnoma tuzdiring, xarajatni hisoblating; kelisha olmasangiz — sudga murojaat qiling.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 985-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Qo‘shningiz bilan shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #qoshni #zarar #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261212_ortiqcha",
        "date": "2026-12-12", "slot": "0800",
        "palette": "sky",
        "hook": "Ish vaqtidan keyin ham\nishlatishyaptimi?",
        "topic": "ORTIQCHA ISH",
        "law": "Mehnat kodeksi, 189, 190 va 262-moddalar",
        "law_short": "Mehnat kodeksi 189, 190, 262-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ish vaqti tugagach ham ishlashga majburlashyaptimi? Buning qonuniy chegarasi bormi?",
             "sub": "Ish vaqti tugagach ham ishlashga majburlashyaptimi? Buning qonuniy chegarasi bormi?"},
            {"who": "yigit",
             "tts": "Mehnat kodeksining bir yuz sakson to‘qqizinchi moddasiga ko‘ra, ortiqcha ishga yozma roziligingiz kerak. Favqulodda holat bundan mustasno.",
             "sub": "Mehnat kodeksi 189-modda: ish vaqtidan tashqari ishga jalb qilish odatda xodimning yozma roziligi bilan amalga oshiriladi.",
             "card": {"pill": "Mehnat kodeksi · 189-modda", "steps": ["Yozma rozilik kerak", "Favqulodda holatdan tashqari", "Rozi bo‘lmasangiz — rad eting"]}},
            {"who": "qiz",
             "tts": "Necha soatgacha ishlash mumkin?",
             "sub": "Necha soatgacha ishlash mumkin?"},
            {"who": "yigit",
             "tts": "Ikki kun ichida to‘rt soatdan oshmasin. Birinchi ikki soat uchun kamida bir yarim baravar haq to‘lanadi.",
             "sub": "Ikki kun ichida to‘rt soatdan oshmasligi kerak. Birinchi ikki soat — kamida 1,5 baravar, keyingisi — kamida 2 baravar haq.",
             "card": {"pill": "Mehnat kodeksi · 190-modda", "big": "4 soat", "note": "ikki kun ichida ko‘pi bilan"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ishdagi do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va ishdagi do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Ish vaqti tugagach ham ishlatishyaptimi? ⏰\n\n"
            "Yozma roziliksiz ortiqcha ish odatda ruxsat etilmaydi (favqulodda holatlar bundan mustasno).\n"
            "✅ Ikki kun ichida ko‘pi bilan 4 soat ortiqcha ish.\n"
            "✅ Birinchi ikki soat uchun kamida 1,5 baravar, undan keyin kamida 2 baravar haq.\n\n"
            "📚 Manba: Mehnat kodeksi, 189, 190, 262-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizning ishingizda ham shunday bo‘ladimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ortiqchaish #ishhaqi"
        ),
    },
    {
        "key": "hayot_20261212_nikoh",
        "date": "2026-12-12", "slot": "1300",
        "palette": "peach",
        "hook": "Faqat imom nikohi\nbilan yashaysizmi?",
        "topic": "NIKOH",
        "law": "Oila kodeksi, 13 va 18-moddalar",
        "law_short": "Oila kodeksi 13, 18-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Nikohni faqat imom o‘qitib qo‘ysa-yu, fuqarolik holati organiga bormasa, bu nikohmi?",
             "sub": "Nikohni faqat imom o‘qitib qo‘ysa-yu, fuqarolik holati organiga bormasa, bu nikohmi?"},
            {"who": "yigit",
             "tts": "Yo‘q. Oila kodeksining o‘n uchinchi moddasiga ko‘ra, diniy marosim bilan tuzilgan nikohning huquqiy kuchi yo‘q.",
             "sub": "Oila kodeksi 13-modda: diniy rasm-rusum bilan tuzilgan nikoh huquqiy ahamiyatga ega emas. Nikoh fuqarolik holati organida tuziladi.",
             "card": {"pill": "Oila kodeksi · 13-modda", "steps": ["Diniy marosim — yetarli emas", "Nikoh — fuqarolik holati organida", "Huquq — ro‘yxatdan o‘tgach"]}},
            {"who": "qiz",
             "tts": "Demak, er-xotinlik huquqi qachondan boshlanadi?",
             "sub": "Demak, er-xotinlik huquqi qachondan boshlanadi?"},
            {"who": "yigit",
             "tts": "O‘n sakkizinchi moddaga ko‘ra, er-xotinlik ro‘yxatga olingan paytdan boshlanadi. Nikohni davlat ro‘yxatidan o‘tkazing.",
             "sub": "Oila kodeksi 18-modda: nikohni tuzganlar ro‘yxatga olingan paytdan boshlab er-xotin hisoblanadi. Nikohni davlat ro‘yxatidan o‘tkazing.",
             "card": {"pill": "Oila kodeksi · 18-modda", "big": "Ro‘yxatdan keyin", "note": "er-xotinlik huquqi shu paytdan boshlanadi"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yoshlarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yoshlarga yuboring!", "end": True},
        ],
        "caption": (
            "Faqat imom nikohi bilan yashaysizmi? 💍\n\n"
            "Diniy rasm-rusum bilan tuzilgan nikohning huquqiy ahamiyati yo‘q.\n"
            "✅ Nikoh fuqarolik holati dalolatnomalarini qayd etish organida tuziladi.\n"
            "✅ Er-xotinlik huquq va majburiyatlari ro‘yxatga olingan paytdan boshlanadi.\n\n"
            "📚 Manba: Oila kodeksi, 13 va 18-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Do‘stlaringizda shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #nikoh #farzand"
        ),
    },
    {
        "key": "hayot_20261212_akkaunt",
        "date": "2026-12-12", "slot": "2100",
        "palette": "mint",
        "hook": "Birovning akkauntiga\nruxsatsiz kirdingizmi?",
        "topic": "AKKAUNT",
        "law": "Jinoyat kodeksi, 278² -modda",
        "law_short": "Jinoyat kodeksi 278²-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Do‘stingizning pochtasi yoki telegram akkauntiga parolini bilib kirsangiz, bu jinoyatmi?",
             "sub": "Do‘stingizning pochtasi yoki telegram akkauntiga parolini bilib kirsangiz, bu jinoyatmi?"},
            {"who": "yigit",
             "tts": "Ha. Kompyuter axborotidan ruxsatsiz foydalanish, agar ma’lumot nusxalansa yoki yo‘q qilinsa, jinoyat hisoblanadi.",
             "sub": "Jinoyat kodeksi 278²-modda: ruxsatsiz foydalanish, agar ma’lumot nusxalansa, o‘zgartirilsa yoki yo‘q qilinsa — jinoyat.",
             "card": {"pill": "Jinoyat kodeksi · 278²-modda", "steps": ["Ruxsatsiz foydalanish — jinoyat", "Nusxalash, o‘zgartirish, yo‘q qilish", "Guruh yoki takror — jazo og‘irlashadi"]}},
            {"who": "qiz",
             "tts": "Jazo qanday bo‘ladi?",
             "sub": "Jazo qanday bo‘ladi?"},
            {"who": "yigit",
             "tts": "Jazo bazaviy hisoblash miqdorining yuz baravarigacha jarima, yoki bir yilgacha axloq tuzatish ishlari.",
             "sub": "Asosiy jazo: BHM ning 100 baravarigacha jarima, 3 yilgacha huquqdan mahrum qilish yoki 1 yilgacha axloq tuzatish ishlari. Parolni almashtiring.",
             "card": {"pill": "Asosiy jazo", "big": "100 BHM", "note": "gacha jarima — yoki boshqa jazo turlari"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!", "end": True},
        ],
        "caption": (
            "Do‘stingizning akkauntiga parolini bilib kirsangiz-chi? 🔐\n\n"
            "Kompyuter axborotidan qonunga xilof ravishda, ruxsatsiz foydalanish jinoyat hisoblanadi.\n"
            "✅ Ma’lumot nusxalansa, o‘zgartirilsa yoki yo‘q qilinsa — jinoyat.\n"
            "✅ Guruh bo‘lib yoki takror sodir etilsa, jazo og‘irlashadi. Parolingizni almashtiring.\n\n"
            "📚 Manba: Jinoyat kodeksi, 278²-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Shunday holat yuz bergan bo‘lsa, izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #jinoyatkodeksi #kiberxavfsizlik"
        ),
    },
    {
        "key": "hayot_20261214_shovqin",
        "date": "2026-12-14", "slot": "0800",
        "palette": "teal",
        "hook": "Qo‘shningiz tunda\nshovqin qilyaptimi?",
        "topic": "TUNGI SHOVQIN",
        "law": "Ma’muriy javobgarlik to‘g‘risidagi kodeks, 192-modda",
        "law_short": "MJtK 192-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Qo‘shningiz yarim tunda baland musiqa qo‘yib, uxlatmayaptimi?",
             "sub": "Qo‘shningiz yarim tunda baland musiqa qo‘yib, uxlatmayaptimi?"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik to‘g‘risidagi kodeksning bir yuz to‘qson ikkinchi moddasiga ko‘ra, tungi soat yigirma uchdan ertalabki yettigacha shovqin qilish taqiqlanadi.",
             "sub": "MJtK 192-modda: tungi soat 23:00 dan 07:00 gacha shovqin qilish taqiqlanadi. Dam olish va bayram kunlari — 22:00 dan 09:00 gacha.",
             "card": {"pill": "MJtK · 192-modda", "steps": ["Tunda: 23:00 dan 07:00 gacha", "Dam olish, bayram: 22:00–09:00", "Baland musiqa, shovqinli ishlar"]}},
            {"who": "qiz",
             "tts": "Jarimasi qancha?",
             "sub": "Jarimasi qancha?"},
            {"who": "yigit",
             "tts": "Fuqarolarga bazaviy hisoblash miqdorining uch baravaridan besh baravarigacha jarima, takrorlansa, yetti baravarigacha. Ichki ishlar organiga murojaat qiling.",
             "sub": "Fuqarolarga BHM ning 3 baravaridan 5 baravarigacha jarima. Bir yil ichida takrorlansa — 5 baravaridan 7 baravarigacha. Ichki ishlar organiga murojaat qiling.",
             "card": {"pill": "Fuqarolarga jarima", "big": "3–5 BHM", "note": "bir yil ichida takrorlansa — 5–7 BHM"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va qo‘shnilaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Qo‘shningiz tunda shovqin qilib, uxlatmayaptimi? 🔊\n\n"
            "Tungi soat 23:00 dan 07:00 gacha, dam olish va bayram kunlari esa 22:00 dan 09:00 gacha shovqin qilish taqiqlanadi.\n"
            "✅ Fuqarolarga BHM ning 3 baravaridan 5 baravarigacha jarima.\n"
            "✅ Bir yil ichida takrorlansa — 5 baravaridan 7 baravarigacha. Ichki ishlar organiga murojaat qiling.\n\n"
            "📚 Manba: Ma’muriy javobgarlik to‘g‘risidagi kodeks, 192-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizda ham shovqinli qo‘shni bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #shovqin #qoshni #jarima"
        ),
    },
    {
        "key": "hayot_20261214_homilador",
        "date": "2026-12-14", "slot": "1300",
        "palette": "lavender",
        "hook": "Homilador ayolni\nishdan bo‘shatishadimi?",
        "topic": "HOMILADORLIK",
        "law": "Mehnat kodeksi, 408-modda",
        "law_short": "Mehnat kodeksi 408-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Homilador ayolni ish beruvchi ishdan bo‘shata oladimi?",
             "sub": "Homilador ayolni ish beruvchi ishdan bo‘shata oladimi?"},
            {"who": "yigit",
             "tts": "Yo‘q. Mehnat kodeksining to‘rt yuz sakkizinchi moddasiga ko‘ra, homilador ayol bilan shartnomani ish beruvchining tashabbusiga ko‘ra bekor qilishga yo‘l qo‘yilmaydi. Tashkilot tugatilishi bundan mustasno.",
             "sub": "Mehnat kodeksi 408-modda: homilador ayol bilan shartnomani ish beruvchining tashabbusiga ko‘ra bekor qilishga yo‘l qo‘yilmaydi. Tashkilot tugatilishi bundan mustasno.",
             "card": {"pill": "Mehnat kodeksi · 408-modda", "steps": ["Ish beruvchi tashabbusi bilan — mumkin emas", "Istisno: tashkilot tugatilsa", "Nafaqa huquqi saqlanadi"]}},
            {"who": "qiz",
             "tts": "Shartnoma muddati tugab qolsa-chi?",
             "sub": "Shartnoma muddati tugab qolsa-chi?"},
            {"who": "yigit",
             "tts": "Muddatli shartnoma, qoida tariqasida, homiladorlik oxirigacha uzaytiriladi. Yozma ariza va tibbiy ma’lumotnoma bering.",
             "sub": "Muddatli shartnoma, qoida tariqasida, homiladorlik oxirigacha uzaytiriladi. Yozma ariza va tibbiy ma’lumotnoma bering.",
             "card": {"pill": "Muddatli shartnoma", "steps": ["Homiladorlik oxirigacha uzaytiriladi", "Yozma ariza bering", "Tibbiy ma’lumotnoma ilova qiling"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va bo‘lajak onalarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va bo‘lajak onalarga yuboring!",
             "end": True},
        ],
        "caption": (
            "Homilador ayolni ishdan bo‘shatish mumkinmi? 🤰\n\n"
            "Homilador ayol bilan mehnat shartnomasini ish beruvchining tashabbusiga ko‘ra bekor qilishga yo‘l qo‘yilmaydi (tashkilot tugatilishi bundan mustasno).\n"
            "✅ Muddatli shartnoma, qoida tariqasida, homiladorlik oxirigacha uzaytiriladi (ayrim istisnolar bor).\n"
            "✅ Buning uchun yozma ariza va tibbiy ma’lumotnoma bering.\n\n"
            "📚 Manba: Mehnat kodeksi, 408-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Shunday holatga duch kelganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #homiladorlik #ayollarhuquqi"
        ),
    },
    {
        "key": "hayot_20261214_guvoh",
        "date": "2026-12-14", "slot": "2100",
        "palette": "peach",
        "hook": "Guvoh sifatida\nchaqirishdimi?",
        "topic": "CHAQIRUV",
        "law": "Jinoyat-protsessual kodeksi, 66 va 261-moddalar",
        "law_short": "JPK 66, 261-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Tergovchi sizni guvoh sifatida chaqirdimi? Bormasangiz nima bo‘ladi?",
             "sub": "Tergovchi sizni guvoh sifatida chaqirdimi? Bormasangiz nima bo‘ladi?"},
            {"who": "yigit",
             "tts": "Jinoyat-protsessual kodeksining oltmish oltinchi moddasiga ko‘ra, guvoh chaqiruvga binoan kelishi shart. Uzrsiz kelmasa, ikki yuz oltmish birinchi modda bo‘yicha majburiy keltiriladi.",
             "sub": "JPK 66-modda: guvoh chaqiruvga binoan kelishi shart. Uzrsiz kelmasa, 261-modda bo‘yicha majburiy keltiriladi.",
             "card": {"pill": "JPK · 66, 261-moddalar", "steps": ["Chaqiruvga binoan kelish shart", "Uzrsiz kelmasa — majburiy keltirish", "Bilganini to‘g‘ri aytish shart"]}},
            {"who": "qiz",
             "tts": "Guvohning huquqlari-chi?",
             "sub": "Guvohning huquqlari-chi?"},
            {"who": "yigit",
             "tts": "Advokat yordamidan foydalanishingiz, o‘zingizga va yaqin qarindoshlaringizga qarshi ko‘rsatuv bermasligingiz mumkin. Bayonnoma bilan tanishib, keyin imzolang.",
             "sub": "Advokat yordamidan foydalanishingiz, o‘zingizga va yaqin qarindoshlaringizga qarshi ko‘rsatuv bermasligingiz mumkin. Bayonnoma bilan tanishib, keyin imzolang.",
             "card": {"pill": "Guvohning huquqlari", "steps": ["Advokat yordami", "O‘ziga va yaqinlariga qarshi ko‘rsatuv bermaslik", "Bayonnoma bilan tanishish"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Guvoh sifatida chaqirishsa, bormaslik mumkinmi? 📄\n\n"
            "Guvoh chaqiruvga binoan kelishi shart. Uzrsiz sabab bilan kelmasa, majburiy keltirilishi mumkin.\n"
            "✅ Advokat yordamidan foydalanish huquqingiz bor.\n"
            "✅ O‘zingizga va yaqin qarindoshlaringizga qarshi ko‘rsatuv bermasligingiz mumkin. Bayonnoma bilan tanishib, keyin imzolang.\n\n"
            "📚 Manba: Jinoyat-protsessual kodeksi, 66 va 261-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Bu haqda savolingiz bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #guvoh #chaqiruv #advokat"
        ),
    },
    {
        "key": "hayot_20261215_bola",
        "date": "2026-12-15", "slot": "0800",
        "palette": "mint",
        "hook": "Ajrashsangiz, bola\nkim bilan qoladi?",
        "topic": "BOLA TARBIYASI",
        "law": "Oila kodeksi, 75-modda",
        "law_short": "Oila kodeksi 75-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Ota-ona ajrashsa, bola kim bilan qoladi: ota bilanmi yoki ona bilanmi?",
             "sub": "Ota-ona ajrashsa, bola kim bilan qoladi: ota bilanmi yoki ona bilanmi?"},
            {"who": "yigit",
             "tts": "Oila kodeksining yetmish beshinchi moddasiga ko‘ra, ota-ona alohida yashaganda bolaning qayerda yashashi ularning kelishuviga binoan belgilanadi. Kelishuv bo‘lmasa, nizoni sud hal etadi.",
             "sub": "Oila kodeksi 75-modda: ota-ona alohida yashaganda bolaning qayerda yashashi ularning kelishuviga binoan belgilanadi. Kelishuv bo‘lmasa, nizoni sud hal etadi.",
             "card": {"pill": "Oila kodeksi · 75-modda", "steps": ["Avvalo — ota-onaning kelishuvi", "Kelishuv bo‘lmasa — sud hal etadi", "Bolaning manfaati eng ustun"]}},
            {"who": "qiz",
             "tts": "Sud nimalarga qaraydi?",
             "sub": "Sud nimalarga qaraydi?"},
            {"who": "yigit",
             "tts": "Bolaning manfaati va fikriga, kimga bog‘lanib qolganiga, yoshiga hamda tarbiya sharoitlariga. Kelisha olmasangiz, sudga da’vo arizasi bering.",
             "sub": "Bolaning manfaati va fikriga, kimga bog‘lanib qolganiga, yoshiga hamda tarbiya sharoitlariga. Kelisha olmasangiz, sudga da’vo arizasi bering.",
             "card": {"pill": "Sud hisobga oladi", "steps": ["Bolaning manfaati va fikri", "Kimga bog‘langani, yoshi", "Tarbiya uchun sharoitlar"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va tanishlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va tanishlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ota-ona ajrashsa, bola kim bilan qoladi? 👨‍👩‍👧\n\n"
            "Ota-ona alohida yashaganda bolaning qayerda yashashi ularning kelishuviga binoan belgilanadi.\n"
            "✅ Kelishuv bo‘lmasa, nizoni sud bolaning eng ustun manfaatlaridan kelib chiqib, uning fikrini hisobga olgan holda hal etadi.\n"
            "✅ Sud bolaning kimga bog‘lanib qolganini, yoshini, ota-onaning shaxsiy fazilatlarini va tarbiya sharoitlarini hisobga oladi.\n\n"
            "📚 Manba: Oila kodeksi, 75-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizningcha, sud eng avvalo nimaga qarashi kerak? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #bola #ajrashish"
        ),
    },
    {
        "key": "hayot_20261215_mastrul",
        "date": "2026-12-15", "slot": "1300",
        "palette": "sky",
        "hook": "Mast holda rulga\no‘tirsangiz-chi?",
        "topic": "MAST HAYDOVCHI",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 131 va 136-moddalar",
        "law_short": "MJtK 131, 136-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Mast holda rulga o‘tirgan haydovchini qanday jazo kutadi?",
             "sub": "Mast holda rulga o‘tirgan haydovchini qanday jazo kutadi?"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik kodeksining bir yuz o‘ttiz birinchi moddasiga ko‘ra, haydovchilik huquqidan uch yilga mahrum qilinadi va bazaviy hisoblash miqdorining qirq baravari miqdorida jarima solinadi.",
             "sub": "MJtK 131-modda: haydovchilik huquqidan 3 yilga mahrum qilinadi va BHM ning 40 baravari miqdorida jarima solinadi.",
             "card": {"pill": "MJtK · 131-modda", "rows": [["Mahrum qilish", "3 yil"], ["Jarima", "40 BHM"]], "note": "mast holda haydaganlik uchun"}},
            {"who": "qiz",
             "tts": "Tekshiruvdan bosh tortsa-chi?",
             "sub": "Tekshiruvdan bosh tortsa-chi?"},
            {"who": "yigit",
             "tts": "Bir yuz o‘ttiz oltinchi moddaga ko‘ra, bu ham jazolanadi: huquqdan uch yilga mahrum qilish va o‘ttiz baravar jarima. Ichgan bo‘lsangiz, taksi chaqiring.",
             "sub": "MJtK 136-modda: bu ham jazolanadi — huquqdan 3 yilga mahrum qilish va BHM ning 30 baravari miqdorida jarima. Ichgan bo‘lsangiz, taksi chaqiring.",
             "card": {"pill": "MJtK · 136-modda", "rows": [["Mahrum qilish", "3 yil"], ["Jarima", "30 BHM"]], "note": "tekshiruvdan bo‘yin tovlaganlik uchun"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Mast holda rulga o‘tirgan haydovchini qanday jazo kutadi? 🚗\n\n"
            "Transport vositasini mast holda boshqargan haydovchi boshqarish huquqidan 3 yilga mahrum qilinadi va BHM ning 40 baravari miqdorida jarima to‘laydi.\n"
            "✅ Mastlikni aniqlash tekshiruvidan bo‘yin tovlash ham jazolanadi: huquqdan 3 yilga mahrum qilish va BHM ning 30 baravari miqdorida jarima.\n"
            "✅ Ichgan bo‘lsangiz, rulga o‘tirmang — taksi chaqiring.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 131 va 136-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizningcha, bu jazo yetarlimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #haydovchi #jarima #yhq"
        ),
    },
    {
        "key": "hayot_20261215_shaxsiysir",
        "date": "2026-12-15", "slot": "2100",
        "palette": "lavender",
        "hook": "Shaxsiy siringizni\ntarqatishdimi?",
        "topic": "SHAXSIY HAYOT",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 46¹-modda; Jinoyat kodeksi, 141¹-modda",
        "law_short": "MJtK 46¹-modda, Jinoyat kodeksi 141¹-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Kimdir shaxsiy yoki oilaviy siringizni roziligingizsiz internetga tarqatdimi?",
             "sub": "Kimdir shaxsiy yoki oilaviy siringizni roziligingizsiz internetga tarqatdimi?"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik kodeksining qirq olti prim moddasiga ko‘ra, bunday ma’lumotni qonunga xilof ravishda tarqatish uchun bazaviy hisoblash miqdorining o‘n baravaridan qirq baravarigacha jarima solinadi.",
             "sub": "MJtK 46¹-modda: bunday ma’lumotni qonunga xilof ravishda tarqatish uchun BHM ning 10 baravaridan 40 baravarigacha jarima solinadi.",
             "card": {"pill": "MJtK · 46¹-modda", "big": "10–40 BHM", "note": "jarima — shaxsiy yoki oilaviy sirni roziliksiz yig‘ish, tarqatish"}},
            {"who": "qiz",
             "tts": "Yana takrorlasa-chi?",
             "sub": "Yana takrorlasa-chi?"},
            {"who": "yigit",
             "tts": "Ma’muriy jazodan keyin takrorlansa, bu jinoyat: ellik baravaridan yuz baravarigacha jarima yoki boshqa jazo. Skrinshot olib, ichki ishlar organiga ariza bering.",
             "sub": "Ma’muriy jazodan keyin takrorlansa — Jinoyat kodeksi 141¹-modda: BHM ning 50 baravaridan 100 baravarigacha jarima yoki boshqa jazo. Skrinshot olib, ichki ishlar organiga ariza bering.",
             "card": {"pill": "Jinoyat kodeksi · 141¹-modda", "steps": ["Ma’muriy jazodan keyin takrorlansa — jinoyat", "50–100 BHM jarima yoki boshqa jazo", "Skrinshot oling, IIO ga ariza bering"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Shaxsiy yoki oilaviy siringizni roziligingizsiz tarqatishsa-chi? 🔒\n\n"
            "Shaxsiy yoki oilaviy sirni tashkil etuvchi maʼlumotlarni shaxsning roziligisiz, qonunga xilof ravishda yig‘ish yoki tarqatish uchun BHM ning 10 baravaridan 40 baravarigacha jarima belgilangan.\n"
            "✅ Maʼmuriy jazo qo‘llanilganidan keyin takrorlansa — jinoiy javobgarlik: BHM ning 50 baravaridan 100 baravarigacha jarima yoki boshqa jazo.\n"
            "✅ Dalil sifatida skrinshot oling va ichki ishlar organiga ariza bering.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 46¹-modda; Jinoyat kodeksi, 141¹-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz bunday holatga duch kelganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #shaxsiyhayot #internet #jinoyatkodeksi"
        ),
    },
    {
        "key": "hayot_20261216_intizom",
        "date": "2026-12-16", "slot": "0800",
        "palette": "peach",
        "hook": "Kechiksangiz jarima\nsolishadimi?",
        "topic": "INTIZOMIY JAZO",
        "law": "Mehnat kodeksi, 312, 313 va 314-moddalar",
        "law_short": "Mehnat kodeksi 312, 313, 314-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishga kechikkaningiz uchun boshliq xohlagancha jarima sola oladimi?",
             "sub": "Ishga kechikkaningiz uchun boshliq xohlagancha jarima sola oladimi?"},
            {"who": "yigit",
             "tts": "Yo‘q. Mehnat kodeksining uch yuz o‘n ikkinchi moddasida intizomiy jazo uch xil: hayfsan, odatda o‘rtacha oylik ish haqining o‘ttiz foizidan oshmaydigan jarima yoki shartnomani bekor qilish.",
             "sub": "Yo‘q. Mehnat kodeksi 312-modda: intizomiy jazo 3 xil — hayfsan, odatda o‘rtacha oylik ish haqining 30 foizidan oshmaydigan jarima (ichki qoidalarda — 50 foizgacha) yoki shartnomani bekor qilish.",
             "card": {"pill": "Mehnat kodeksi · 312-modda", "steps": ["Hayfsan", "Jarima — o‘rtacha oylikning 30% gacha (ichki qoidalarda 50% gacha)", "Mehnat shartnomasini bekor qilish"]}},
            {"who": "qiz",
             "tts": "Jazo qanday tartibda qo‘llanadi?",
             "sub": "Jazo qanday tartibda qo‘llanadi?"},
            {"who": "yigit",
             "tts": "Avval sizdan yozma tushuntirish talab qilinishi shart. Jazo nojo‘ya harakat aniqlanganidan keyin bir oy ichida qo‘llanadi. Tushuntirishda vajlaringizni yozing.",
             "sub": "Avval sizdan yozma tushuntirish talab qilinishi shart. Jazo nojo‘ya harakat aniqlanganidan keyin 1 oy ichida qo‘llanadi. Tushuntirishda vajlaringizni yozing.",
             "card": {"pill": "313, 314-moddalar", "steps": ["Avval yozma tushuntirish talab qilinadi", "Aniqlangan kundan 1 oy ichida qo‘llanadi", "Bitta nojo‘ya harakat uchun — bitta jazo"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ishga kechiksangiz, boshliq xohlagancha jarima sola oladimi? ⏰\n\n"
            "Yo‘q. Intizomiy jazo faqat 3 xil: hayfsan, o‘rtacha oylik ish haqining 30 foizidan (ichki mehnat tartibi qoidalarida nazarda tutilgan hollarda 50 foizidan) oshmaydigan jarima yoki mehnat shartnomasini bekor qilish.\n"
            "✅ Jazodan oldin xodimdan yozma tushuntirish talab qilinishi shart; bitta nojo‘ya harakat uchun faqat bitta jazo qo‘llanadi.\n"
            "✅ Jazo nojo‘ya harakat aniqlangan kundan boshlab 1 oy ichida qo‘llanadi. Tushuntirish xatida o‘z vajlaringizni yozing.\n\n"
            "📚 Manba: Mehnat kodeksi, 312, 313 va 314-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Ishxonangizda kechikkanlik uchun jarima bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ish #jarima"
        ),
    },
    {
        "key": "hayot_20261216_hadya",
        "date": "2026-12-16", "slot": "1300",
        "palette": "mint",
        "hook": "Hadya qilingan uyni\nqaytarib bo‘ladimi?",
        "topic": "HADYA",
        "law": "Fuqarolik kodeksi, 504 va 507-moddalar",
        "law_short": "Fuqarolik kodeksi 504, 507-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Uyingizni hadya qildingiz. Keyin qaytarib olish mumkinmi?",
             "sub": "Uyingizni hadya qildingiz. Keyin qaytarib olish mumkinmi?"},
            {"who": "yigit",
             "tts": "Faqat sud orqali. Fuqarolik kodeksining besh yuz yettinchi moddasiga ko‘ra, hadya oluvchi hadya qiluvchining yoki yaqinlarining hayoti yoki sog‘lig‘iga qarshi qasddan jinoyat qilsa, hadya bekor qilinishi mumkin.",
             "sub": "Faqat sud orqali. Fuqarolik kodeksi 507-modda: hadya oluvchi hadya qiluvchining yoki yaqinlarining hayoti yoki sog‘lig‘iga qarshi qasddan jinoyat qilsa, hadya bekor qilinishi mumkin.",
             "card": {"pill": "Fuqarolik kodeksi · 507-modda", "steps": ["Hadya faqat sud tartibida bekor qilinadi", "Asos: hayot yoki sog‘liqqa qarshi qasddan jinoyat", "Hadya qiluvchi yoki uning yaqinlariga nisbatan"]}},
            {"who": "qiz",
             "tts": "Fikrimdan qaytsam-chi?",
             "sub": "Fikrimdan qaytsam-chi?"},
            {"who": "yigit",
             "tts": "Kodeksda bunday asos yo‘q. Besh yuz to‘rtinchi moddaga ko‘ra, uy hadyasi notarial tasdiqlanadi va davlat ro‘yxatidan o‘tkaziladi. Imzolashdan oldin o‘ylab ko‘ring.",
             "sub": "Kodeksda bunday asos yo‘q. 504-modda: uy hadyasi notarial tasdiqlanadi va davlat ro‘yxatidan o‘tkaziladi. Imzolashdan oldin o‘ylab ko‘ring.",
             "card": {"pill": "Fuqarolik kodeksi · 504-modda", "steps": ["Ko‘chmas mulk hadyasi notarial tasdiqlanadi", "Davlat ro‘yxatidan o‘tkaziladi", "Imzolashdan oldin yaxshilab o‘ylang"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Hadya qilingan uyni qaytarib olish mumkinmi? 🏠\n\n"
            "Hadya faqat sud tartibida va qonunda ko‘rsatilgan asoslar bo‘yicha bekor qilinadi. Masalan, hadya oluvchi hadya qiluvchining, uning oila aʼzolari yoki yaqin qarindoshlarining hayoti yoki sog‘lig‘iga qarshi qasddan jinoyat sodir etsa.\n"
            "✅ «Fikrimdan qaytdim» degan asos kodeksda nazarda tutilmagan.\n"
            "✅ Ko‘chmas mulkni hadya qilish shartnomasi notarial tasdiqlanadi va davlat ro‘yxatidan o‘tkaziladi — imzolashdan oldin yaxshilab o‘ylang.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 504 va 507-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz mulkingizni hadya qilgan bo‘larmidingiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #hadya #uyjoy #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261216_zoravonlik",
        "date": "2026-12-16", "slot": "2100",
        "palette": "teal",
        "hook": "Oilada zo‘ravonlikka\njazo bormi?",
        "topic": "OILAVIY ZO‘RAVONLIK",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 59²-modda",
        "law_short": "MJtK 59²-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Turmush o‘rtog‘i qo‘rqitsa yoki ursa, javobgarlik bormi?",
             "sub": "Turmush o‘rtog‘i qo‘rqitsa yoki ursa, javobgarlik bormi?"},
            {"who": "yigit",
             "tts": "Bor. Ma’muriy javobgarlik kodeksining ellik to‘qqiz ikki prim moddasiga ko‘ra, oilaviy zo‘ravonlik uchun bazaviy hisoblash miqdorining o‘n baravaridan yigirma baravarigacha jarima yoki o‘n sutkagacha qamoq qo‘llanadi.",
             "sub": "Bor. MJtK 59²-modda: oilaviy zo‘ravonlik uchun BHM ning 10 baravaridan 20 baravarigacha jarima yoki 10 sutkagacha ma’muriy qamoq qo‘llanadi.",
             "card": {"pill": "MJtK · 59²-modda", "rows": [["Jarima", "10–20 BHM"], ["Qamoq", "10 sutkagacha"]], "note": "jinoyat alomatlari bo‘lmagan hollarda"}},
            {"who": "qiz",
             "tts": "Ursa-chi?",
             "sub": "Ursa-chi?"},
            {"who": "yigit",
             "tts": "Do‘pposlash yoki sog‘liq yomonlashuviga olib kelmagan yengil tan jarohati uchun shunday jarima yoki o‘n besh sutkagacha qamoq. Jim turmang, ichki ishlar organiga ariza bering.",
             "sub": "Do‘pposlash yoki sog‘liq yomonlashuviga olib kelmagan yengil tan jarohati uchun — shunday jarima yoki 15 sutkagacha qamoq. Jim turmang, ichki ishlar organiga ariza bering.",
             "card": {"pill": "59²-modda · 2-qism", "rows": [["Jarima", "10–20 BHM"], ["Qamoq", "15 sutkagacha"]], "note": "do‘pposlash, yengil tan jarohati uchun"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Oilada zo‘ravonlik uchun javobgarlik bormi? 🛡️\n\n"
            "Bor. Er (xotin), sobiq er (xotin), birga yashayotgan yoki umumiy farzandi bor shaxsga nisbatan qo‘rqitish, shaʼni va qadr-qimmatini kamsitish kabi harakatlar uchun, jinoyat alomatlari bo‘lmasa, BHM ning 10 baravaridan 20 baravarigacha jarima yoki 10 sutkagacha maʼmuriy qamoq belgilangan.\n"
            "✅ Do‘pposlash yoki sog‘liqning qisqa muddatli yomonlashuviga olib kelmagan yengil tan jarohati uchun — shunday jarima yoki 15 sutkagacha maʼmuriy qamoq.\n"
            "✅ Jim turmang — ichki ishlar organiga murojaat qiling.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 59²-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizningcha, bu jazo yetarlimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oila #zoravonlik #ayollarhuquqi"
        ),
    },
    {
        "key": "hayot_20261217_ythketish",
        "date": "2026-12-17", "slot": "0800",
        "palette": "sky",
        "hook": "Avariya joyidan\nketib qolsangiz?",
        "topic": "AVARIYA",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 137-modda",
        "law_short": "MJtK 137-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Avtohalokatdan keyin voqea joyidan ketib qolsangiz, nima bo‘ladi?",
             "sub": "Avtohalokatdan keyin voqea joyidan ketib qolsangiz, nima bo‘ladi?"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik kodeksining bir yuz o‘ttiz yettinchi moddasiga ko‘ra, bazaviy hisoblash miqdorining o‘n besh baravari miqdorida jarima solinadi.",
             "sub": "MJtK 137-modda: qoidalarni buzib hodisa joyidan ketib qolgan qatnashchiga BHM ning 15 baravari miqdorida jarima solinadi.",
             "card": {"pill": "MJtK · 137-modda", "big": "15 BHM", "note": "jarima — hodisa joyidan ketib qolgani uchun"}},
            {"who": "qiz",
             "tts": "Odam shikastlansa-chi?",
             "sub": "Odam shikastlansa-chi?"},
            {"who": "yigit",
             "tts": "Yengil tan jarohati yoki ancha miqdorda zarar yetkazilgan bo‘lsa, o‘ttiz baravar jarima, uch yilga haydovchilik huquqidan mahrum etish yoki o‘n besh sutkagacha qamoq. Joyingizda qoling, yo‘l-patrul xizmatini chaqiring.",
             "sub": "Yengil tan jarohati yoki ancha miqdorda zarar yetkazilgan bo‘lsa — 30 BHM jarima, 3 yilga haydovchilik huquqidan mahrum etish yoki 15 sutkagacha qamoq. Joyingizda qoling, YPX ni chaqiring.",
             "card": {"pill": "137-modda · 2-qism", "rows": [["Jarima", "30 BHM"], ["Mahrum etish", "3 yil"], ["Qamoq", "15 sutkagacha"]], "note": "yengil jarohat yoki ancha zarar bo‘lsa"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchi tanishlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va haydovchi tanishlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Avariyadan keyin voqea joyidan ketib qolsangiz, nima bo‘ladi? 🚗\n\n"
            "Yo‘l-transport hodisasi qatnashchisi belgilangan qoidalarni buzib hodisa joyidan ketib qolsa — BHM ning 15 baravari miqdorida jarima.\n"
            "✅ Hodisa jabrlanuvchiga yengil tan jarohati yoki ancha miqdorda moddiy zarar yetkazgan bo‘lsa — BHM ning 30 baravari miqdorida jarima yoki 3 yilga transport vositasini boshqarish huquqidan mahrum etish yoki 15 sutkagacha maʼmuriy qamoq.\n"
            "✅ Joyingizda qoling va yo‘l-patrul xizmatini chaqiring.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 137-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizningcha, bu jazo yetarlimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #avariya #haydovchi #jarima"
        ),
    },
    {
        "key": "hayot_20261217_nikohshartnoma",
        "date": "2026-12-17", "slot": "1300",
        "palette": "lavender",
        "hook": "Nikoh shartnomasi\nnima beradi?",
        "topic": "NIKOH SHARTNOMASI",
        "law": "Oila kodeksi, 29, 30 va 31-moddalar",
        "law_short": "Oila kodeksi 29, 30, 31-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Nikohdan oldin mol-mulkni kelishib olish mumkinmi?",
             "sub": "Nikohdan oldin mol-mulkni kelishib olish mumkinmi?"},
            {"who": "yigit",
             "tts": "Ha. Oila kodeksining yigirma to‘qqizinchi moddasiga ko‘ra, nikoh shartnomasi er-xotinning nikoh davridagi va ajrashgandagi mulkiy huquq va majburiyatlarini belgilaydi.",
             "sub": "Ha. Oila kodeksi 29-modda: nikoh shartnomasi er-xotinning nikoh davridagi va ajrashgandagi mulkiy huquq va majburiyatlarini belgilaydi.",
             "card": {"pill": "Oila kodeksi · 29-modda", "steps": ["Er-xotin o‘rtasidagi kelishuv", "Mulkiy huquq va majburiyatlar", "Nikoh davrida va ajrashganda"]}},
            {"who": "qiz",
             "tts": "Qanday tuziladi?",
             "sub": "Qanday tuziladi?"},
            {"who": "yigit",
             "tts": "O‘ttizinchi moddaga ko‘ra, yozma tuziladi va notarial tasdiqlanadi. Nikohdan oldin ham, keyin ham tuzish mumkin. Bolalarga oid huquqlarni esa unda belgilab bo‘lmaydi. Notariusga murojaat qiling.",
             "sub": "30-modda: yozma tuziladi va notarial tasdiqlanadi. Nikohdan oldin ham, keyin ham tuzish mumkin. Bolalarga oid huquqlarni esa unda belgilab bo‘lmaydi (31-modda). Notariusga murojaat qiling.",
             "card": {"pill": "30, 31-moddalar", "steps": ["Yozma shakl + notarial tasdiq", "Nikohdan oldin yoki nikoh davrida", "Bolalarga oid huquqlar belgilanmaydi"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va turmush qurayotganlarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va turmush qurayotganlarga yuboring!",
             "end": True},
        ],
        "caption": (
            "Nikohdan oldin mol-mulkni kelishib olish mumkinmi? 💍\n\n"
            "Ha. Nikoh shartnomasi — er-xotinning nikoh davridagi va (yoki) nikohdan ajratilgan taqdirdagi mulkiy huquq va majburiyatlarini belgilovchi kelishuv.\n"
            "✅ U nikoh qayd etilgunga qadar ham, nikoh davrida ham tuzilishi mumkin; yozma shaklda tuziladi va notarial tartibda tasdiqlanadi.\n"
            "✅ Unda bolalarga nisbatan huquq va majburiyatlarni yoki shaxsiy nomulkiy munosabatlarni belgilab bo‘lmaydi. Tuzish uchun notariusga murojaat qiling.\n\n"
            "📚 Manba: Oila kodeksi, 29, 30 va 31-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz nikoh shartnomasi tuzgan bo‘larmidingiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #nikoh #oilakodeksi #nikohshartnomasi"
        ),
    },
    {
        "key": "hayot_20261217_mudofaa",
        "date": "2026-12-17", "slot": "2100",
        "palette": "mint",
        "hook": "O‘zini himoya qilish\njinoyatmi?",
        "topic": "ZARURIY MUDOFAA",
        "law": "Jinoyat kodeksi, 37-modda",
        "law_short": "Jinoyat kodeksi 37-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Sizga hujum qilishdi, o‘zingizni himoya qildingiz. Javobgarlik bormi?",
             "sub": "Sizga hujum qilishdi, o‘zingizni himoya qildingiz. Javobgarlik bormi?"},
            {"who": "yigit",
             "tts": "Jinoyat kodeksining o‘ttiz yettinchi moddasiga ko‘ra, qonunga xilof tajovuzdan himoyalanib tajovuzchiga zarar yetkazish, mudofaa chegarasidan chiqilmasa, jinoyat emas.",
             "sub": "Jinoyat kodeksi 37-modda: qonunga xilof tajovuzdan himoyalanib tajovuzchiga zarar yetkazish, zaruriy mudofaa chegarasidan chiqilmasa, jinoyat emas.",
             "card": {"pill": "Jinoyat kodeksi · 37-modda", "steps": ["Qonunga xilof tajovuzdan himoya", "Zarar tajovuzchiga yetkaziladi", "Chegaradan chiqilmasa — jinoyat emas"]}},
            {"who": "qiz",
             "tts": "Chegara qayerda?",
             "sub": "Chegara qayerda?"},
            {"who": "yigit",
             "tts": "Himoya tajovuzning xususiyati va xavflilik darajasiga butunlay mos kelmasa, chegaradan chiqilgan bo‘ladi. Qochish imkoni bo‘lsa ham, himoyalanish huquqingiz bor. Keyin darhol ichki ishlar organiga xabar bering.",
             "sub": "Himoya tajovuzning xususiyati va xavflilik darajasiga butunlay mos kelmasa, chegaradan chiqilgan bo‘ladi. Qochish imkoni bo‘lsa ham, himoyalanish huquqingiz bor. Keyin darhol ichki ishlar organiga xabar bering.",
             "card": {"pill": "37-modda", "steps": ["Himoya tajovuz xavfiga mos bo‘lsin", "Qochish imkoni bo‘lsa ham huquq saqlanadi", "Darhol ichki ishlar organiga xabar bering"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "O‘zingizni himoya qilib, hujum qilgan odamga zarar yetkazsangiz, javobgarlik bormi? 🛡️\n\n"
            "Qonunga xilof tajovuzdan himoyalanish chog‘ida tajovuzchiga zarar yetkazish, zaruriy mudofaa chegarasidan chetga chiqilmagan bo‘lsa, jinoyat deb topilmaydi.\n"
            "✅ Tajovuzning xususiyati va xavflilik darajasiga butunlay muvofiq kelmaydigan mudofaa — chegaradan chetga chiqish.\n"
            "✅ Boshqalardan yordam so‘rash yoki tajovuzdan boshqa yo‘l bilan qutulish imkoni bo‘lsa ham, mudofaa huquqi saqlanadi. Zarar yetkazish maqsadida hujumni qasddan qo‘zg‘atish esa mudofaa emas.\n"
            "✅ Xavf o‘tgach, darhol ichki ishlar organiga xabar bering.\n\n"
            "📚 Manba: Jinoyat kodeksi, 37-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Mudofaa chegarasi qayerda deb o‘ylaysiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #zaruriymudofaa #jinoyatkodeksi #xavfsizlik"
        ),
    },
    {
        "key": "hayot_20261218_piyoda",
        "date": "2026-12-18", "slot": "0800",
        "palette": "peach",
        "hook": "Piyodaga ham\njarima bormi?",
        "topic": "PIYODA",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 138-modda",
        "law_short": "MJtK 138-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Yo‘lni telefonga qarab kesib o‘tasizmi? Piyodaga ham jarima bor!",
             "sub": "Yo‘lni telefonga qarab kesib o‘tasizmi? Piyodaga ham jarima bor!"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik kodeksining bir yuz o‘ttiz sakkizinchi moddasiga ko‘ra, piyoda svetoforga bo‘ysunmasa, yo‘lni belgilanmagan joydan kesib o‘tsa yoki qatnov qismida telefondan foydalansa, ogohlantiriladi yoki bazaviy hisoblash miqdorining uchdan bir qismicha jarima solinadi.",
             "sub": "MJtK 138-modda: piyoda svetofor ishorasiga bo‘ysunmasa, yo‘lni belgilanmagan joydan kesib o‘tsa yoki qatnov qismida telefondan foydalansa — ogohlantirish yoki BHM ning 1/3 qismi miqdorida jarima.",
             "card": {"pill": "MJtK · 138-modda", "big": "1/3 BHM", "note": "ogohlantirish yoki jarima"}},
            {"who": "qiz",
             "tts": "Avariya holati yuzaga kelsa-chi?",
             "sub": "Avariya holati yuzaga kelsa-chi?"},
            {"who": "yigit",
             "tts": "Unda jarima bir baravar bo‘ladi. Yo‘lni faqat o‘tish joyidan, yashil chiroqda kesib o‘ting.",
             "sub": "Unda jarima — BHM ning 1 baravari. Yo‘lni faqat o‘tish joyidan, yashil chiroqda kesib o‘ting.",
             "card": {"pill": "138-modda · 3-qism", "rows": [["Oddiy holat", "1/3 BHM"], ["Avariya holati", "1 BHM"]], "note": "piyoda uchun jarima"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Yo‘lni telefonga qarab kesib o‘tasizmi? Piyodaga ham jarima bor 🚶\n\n"
            "Piyoda svetofor yoki tartibga soluvchi ishorasiga bo‘ysunmasa, yo‘lni belgilanmagan joydan kesib o‘tsa yoki qatnov qismida (piyodalar o‘tish joyida ham) telefondan foydalansa — ogohlantirish yoki BHM ning uchdan bir qismi miqdorida jarima.\n"
            "✅ Shu qoidabuzarlik avariya holatini keltirib chiqarsa — BHM ning 1 baravari miqdorida jarima.\n"
            "✅ Yo‘lni faqat o‘tish joyidan, yashil chiroqda kesib o‘ting, telefonni cho‘ntakka soling.\n\n"
            "📚 Manba: Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 138-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Siz yo‘lda telefonga qaraysizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #piyoda #jarima #yolharakati"
        ),
    },
    {
        "key": "hayot_20261218_nabira",
        "date": "2026-12-18", "slot": "1300",
        "palette": "teal",
        "hook": "Nabirangizni\nko‘rsatishmayaptimi?",
        "topic": "BOBO VA BUVI",
        "law": "Oila kodeksi, 77-modda",
        "law_short": "Oila kodeksi 77-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Nabirangizni sizga ko‘rsatishmayaptimi? Bobo va buvining huquqi bormi?",
             "sub": "Nabirangizni sizga ko‘rsatishmayaptimi? Bobo va buvining huquqi bormi?"},
            {"who": "yigit",
             "tts": "Bor. Oila kodeksining yetmish yettinchi moddasiga ko‘ra, bobo, buvi, aka-uka, opa-singil va boshqa yaqin qarindoshlar bola bilan ko‘rishib turish huquqiga ega.",
             "sub": "Bor. Oila kodeksi 77-modda: bobo, buvi, aka-uka, opa-singil va boshqa yaqin qarindoshlar bola bilan ko‘rishib turish huquqiga ega.",
             "card": {"pill": "Oila kodeksi · 77-modda", "steps": ["Bobo va buvi", "Aka-uka, opa-singil", "Boshqa yaqin qarindoshlar"]}},
            {"who": "qiz",
             "tts": "Ota-ona ruxsat bermasa-chi?",
             "sub": "Ota-ona ruxsat bermasa-chi?"},
            {"who": "yigit",
             "tts": "Avval vasiylik va homiylik organiga murojaat qiling: u ota-onani ko‘rishishga imkon berishga majbur qilishi mumkin. Qaror bajarilmasa, sudga da’vo bering. Sud bolaning manfaatlari va fikrini hisobga oladi.",
             "sub": "Avval vasiylik va homiylik organiga murojaat qiling: u ota-onani ko‘rishishga imkon berishga majbur qilishi mumkin. Qaror bajarilmasa, sudga daʼvo bering. Sud bolaning manfaatlari va fikrini hisobga oladi.",
             "card": {"pill": "Nima qilish kerak?", "steps": ["Vasiylik va homiylik organiga murojaat", "Qaror bajarilmasa — sudga daʼvo", "Sud bola manfaatini hisobga oladi"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va bobo-buvilarga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va bobo-buvilarga yuboring!",
             "end": True},
        ],
        "caption": (
            "Nabirangizni sizga ko‘rsatishmayaptimi? Bobo va buvining huquqi bormi? 👵\n\n"
            "Bor. Bobo, buvi, aka-uka, opa-singil va boshqa yaqin qarindoshlar bola bilan ko‘rishib turish huquqiga ega.\n"
            "✅ Ota-ona (ulardan biri) bunga imkon bermasa, vasiylik va homiylik organi ularni ko‘rishishga imkon berishga majbur qilishi mumkin.\n"
            "✅ Organ qarori bajarilmasa, yaqin qarindoshlar yoki organning o‘zi to‘siqlarni bartaraf etish haqida sudga daʼvo bilan murojaat qilishi mumkin. Sud nizoni bolaning manfaatlaridan kelib chiqib, uning fikrini hisobga olib hal qiladi.\n\n"
            "📚 Manba: Oila kodeksi, 77-modda (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizningcha, bobo-buvi nabirani qanchalik tez-tez ko‘rishi kerak? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oila #nabira #oilakodeksi"
        ),
    },
    {
        "key": "hayot_20261218_davomuddati",
        "date": "2026-12-18", "slot": "2100",
        "palette": "lavender",
        "hook": "3 yil o‘tsa,\nhaqingiz kuyadimi?",
        "topic": "DAʼVO MUDDATI",
        "law": "Fuqarolik kodeksi, 150, 153, 154 va 157-moddalar",
        "law_short": "Fuqarolik kodeksi 150, 153, 154, 157-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Haqingizni sud orqali necha yil ichida talab qilish mumkin?",
             "sub": "Haqingizni sud orqali necha yil ichida talab qilish mumkin?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining bir yuz ellikinchi moddasiga ko‘ra, umumiy da’vo muddati uch yil. U huquqingiz buzilganini bilgan yoki bilishingiz lozim bo‘lgan kundan boshlanadi.",
             "sub": "Fuqarolik kodeksi 150-modda: umumiy daʼvo muddati — 3 yil. U huquqingiz buzilganini bilgan yoki bilishingiz lozim bo‘lgan kundan boshlanadi (154-modda).",
             "card": {"pill": "Fuqarolik kodeksi · 150-modda", "big": "3 yil", "note": "umumiy daʼvo muddati"}},
            {"who": "qiz",
             "tts": "Uch yil o‘tib ketsa-chi?",
             "sub": "3 yil o‘tib ketsa-chi?"},
            {"who": "yigit",
             "tts": "Sud arizani qabul qiladi, lekin nizodagi taraf muddat o‘tganini aytsa, da’vo rad etiladi. Qarzdor qarzini tan olsa, muddat qaytadan boshlanadi. Kechiktirmang, hujjatlarni saqlang.",
             "sub": "Sud arizani qabul qiladi, lekin nizodagi taraf muddat o‘tganini aytsa, daʼvo rad etiladi (153-modda). Qarzdor qarzini tan olsa, muddat qaytadan boshlanadi (157-modda). Kechiktirmang, hujjatlarni saqlang.",
             "card": {"pill": "153, 157-moddalar", "steps": ["Sud arizani qabul qiladi", "Taraf aytsa — daʼvo rad etiladi", "Qarz tan olinsa — muddat qaytadan"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Haqingizni sud orqali necha yil ichida talab qilish mumkin? ⏳\n\n"
            "Umumiy daʼvo muddati — 3 yil. U shaxs o‘z huquqi buzilganini bilgan yoki bilishi lozim bo‘lgan kundan boshlanadi; ijro muddati belgilangan majburiyatlarda — shu muddat tugagach.\n"
            "✅ Muddat o‘tgan bo‘lsa ham sud talabni ko‘rib chiqishga qabul qiladi, lekin nizodagi taraf muddat o‘tganini bildirsa, bu daʼvoni rad etishga asos bo‘ladi.\n"
            "✅ Daʼvo belgilangan tartibda bildirilsa yoki majburiy shaxs qarzini tan olganini ko‘rsatuvchi harakat qilsa, muddat uziladi va qaytadan boshlanadi.\n"
            "✅ Kechiktirmang, tilxat va shartnomalarni saqlang.\n\n"
            "📚 Manba: Fuqarolik kodeksi, 150, 153, 154 va 157-moddalar (lex.uz). Maʼlumot uchun, huquqiy maslahat emas.\n\n"
            "Sizda muddati o‘tib ketgan haq bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #davomuddati #qarz #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261219_qisqartirish",
        "date": "2026-12-19", "slot": "0800",
        "palette": "mint",
        "hook": "Shtat qisqarsa,\nsizga nima tegadi?",
        "topic": "QISQARTIRISH",
        "law": "Mehnat kodeksi, 165 va 173-moddalar",
        "law_short": "Mehnat kodeksi 165, 173-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishxonada shtat qisqaryaptimi? Sizga nima tegishli?",
             "sub": "Ishxonada shtat qisqaryaptimi? Sizga nima tegishli?"},
            {"who": "yigit",
             "tts": "Mehnat kodeksining bir yuz oltmish beshinchi moddasiga ko‘ra, ish beruvchi sizni kamida ikki oy oldin yozma ravishda ogohlantirishi shart. Bu muddatni pulli kompensatsiya bilan almashtirishi mumkin.",
             "sub": "Mehnat kodeksi 165-modda: ish beruvchi sizni kamida 2 oy oldin yozma ravishda, imzo qo‘ydirib ogohlantirishi shart. U bu muddatni pulli kompensatsiya bilan almashtirishi mumkin.",
             "card": {"pill": "Mehnat kodeksi · 165-modda", "big": "2 oy", "note": "oldin yozma ogohlantirish yoki pulli kompensatsiya"}},
            {"who": "qiz",
             "tts": "Ishdan bo‘shatish nafaqasi-chi?",
             "sub": "Ishdan bo‘shatish nafaqasi-chi?"},
            {"who": "yigit",
             "tts": "Bir yuz yetmish uchinchi moddaga ko‘ra, u stajga bog‘liq: uch yilgacha o‘rtacha oylikning kamida ellik foizi, o‘n besh yildan ortiq bo‘lsa, ikki yuz foizi. Ogohlantirish xatini saqlab qo‘ying.",
             "sub": "173-modda: nafaqa stajga bog‘liq — 3 yilgacha o‘rtacha oylik ish haqining kamida 50 foizi, 15 yildan ortiq bo‘lsa — 200 foizi. Ogohlantirish xatini saqlab qo‘ying.",
             "card": {"pill": "173-modda · nafaqa", "rows": [["3 yilgacha", "50%"], ["5–10 yil", "100%"], ["15 yildan ortiq", "200%"]], "note": "o‘rtacha oylik ish haqidan, kamida"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ishxonada shtat qisqaryaptimi? Sizga nima tegishli? 💼\n\n"
            "Xodimlar soni yoki shtati o‘zgargani sababli mehnat shartnomasini bekor qilishdan oldin ish beruvchi xodimni kamida 2 oy oldin yozma ravishda (imzo qo‘ydirib) ogohlantirishi shart. Ish beruvchi bu muddatni unga mutanosib pulli kompensatsiya bilan almashtirishga haqli.\n"
            "✅ Ishdan bo‘shatish nafaqasi shu ish beruvchidagi stajga bog‘liq va o‘rtacha oylik ish haqining quyidagi miqdoridan kam bo‘lmaydi: 3 yilgacha — 50%, 3–5 yil — 75%, 5–10 yil — 100%, 10–15 yil — 150%, 15 yildan ortiq — 200%.\n"
            "✅ Ogohlantirish xatining nusxasini va buyruqni saqlab qo‘ying.\n\n"
            + SRC.format(law="Mehnat kodeksi, 165 va 173-moddalar") + "\n\n"
            "Sizni ishdan bo‘shatishda oldindan ogohlantirishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #qisqartirish #ishchihuquqi"
        ),
    },
    {
        "key": "hayot_20261219_qimor",
        "date": "2026-12-19", "slot": "1300",
        "palette": "sky",
        "hook": "Qimorga jarima\nqancha?",
        "topic": "QIMOR",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 191-modda",
        "law_short": "MJtK 191-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Noqonuniy qimorga pul tikyapsizmi? Jarimasi qancha?",
             "sub": "Noqonuniy qimorga pul tikyapsizmi? Jarimasi qancha?"},
            {"who": "yigit",
             "tts": "Ma’muriy javobgarlik kodeksining bir yuz to‘qson birinchi moddasiga ko‘ra, qimor o‘yinlarida qonunga xilof ravishda ishtirok etganlik uchun bazaviy hisoblash miqdorining uch baravaridan besh baravarigacha jarima solinadi. Tikilgan pul va yutuq musodara qilinadi.",
             "sub": "MJtK 191-modda: qimor o‘yinlarida qonunga xilof ravishda ishtirok etganlik uchun BHM ning 3 baravaridan 5 baravarigacha jarima. Tikilgan pul va yutuq musodara qilinadi.",
             "card": {"pill": "MJtK · 191-modda", "big": "3–5 BHM", "note": "jarima + tikilgan pul va yutuq musodarasi"}},
            {"who": "qiz",
             "tts": "Yana takrorlansa-chi?",
             "sub": "Yana takrorlansa-chi?"},
            {"who": "yigit",
             "tts": "Bir yil ichida takrorlansa yoki voyaga yetmagan shaxs jalb qilinsa, jarima besh baravaridan o‘n baravarigacha. Bunday o‘yinlardan uzoq turing.",
             "sub": "1 yil ichida takrorlansa yoki voyaga yetmagan shaxs jalb qilinsa — jarima BHM ning 5 baravaridan 10 baravarigacha. Bunday o‘yinlardan uzoq turing.",
             "card": {"pill": "191-modda · 2-qism", "rows": [["Ilk marta", "3–5 BHM"], ["Takroran", "5–10 BHM"]], "note": "jarima + musodara · takror — 1 yil ichida"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Noqonuniy qimorga pul tikyapsizmi? Jarimasi qancha? 🎰\n\n"
            "Qimor va tavakkalchilikka asoslangan boshqa o‘yinlarda qonunga xilof ravishda ishtirok etganlik uchun BHM ning 3 baravaridan 5 baravarigacha jarima solinadi, o‘yin ashyolari, tikilgan pul va yutuq musodara qilinadi.\n"
            "✅ Jazo qo‘llanilganidan keyin 1 yil ichida takrorlansa yoki voyaga yetmagan shaxs o‘yinga jalb qilinsa — BHM ning 5 baravaridan 10 baravarigacha jarima.\n"
            "✅ Bunday o‘yinlardan uzoq turing.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 191-modda") + "\n\n"
            "Sizningcha, bu jarima yetarlimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #qimor #jarima #mamuriyjavobgarlik"
        ),
    },
    {
        "key": "hayot_20261219_ishonchnoma",
        "date": "2026-12-19", "slot": "2100",
        "palette": "peach",
        "hook": "Ishonchnoma necha\nyil amal qiladi?",
        "topic": "ISHONCHNOMA",
        "law": "Fuqarolik kodeksi, 139, 141 va 142-moddalar",
        "law_short": "Fuqarolik kodeksi 139, 141, 142-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishonchnoma berdingizmi? U qachongacha amal qiladi?",
             "sub": "Ishonchnoma berdingizmi? U qachongacha amal qiladi?"},
            {"who": "yigit",
             "tts": "Fuqarolik kodeksining bir yuz o‘ttiz to‘qqizinchi moddasiga ko‘ra, ishonchnoma ko‘pi bilan uch yilga beriladi. Muddati ko‘rsatilmasa, berilgan kundan boshlab bir yil amal qiladi. Sanasi yozilmagan ishonchnoma haqiqiy emas.",
             "sub": "Fuqarolik kodeksi 139-modda: ishonchnoma ko‘pi bilan 3 yilga beriladi. Muddati ko‘rsatilmasa, berilgan kundan boshlab 1 yil amal qiladi. Sanasi yozilmagan ishonchnoma haqiqiy emas.",
             "card": {"pill": "Fuqarolik kodeksi · 139-modda", "rows": [["Ko‘pi bilan", "3 yil"], ["Muddatsiz", "1 yil"]], "note": "sanasi yozilmasa — haqiqiy emas"}},
            {"who": "qiz",
             "tts": "Uni bekor qilsa bo‘ladimi?",
             "sub": "Uni bekor qilsa bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Ha. Bir yuz qirq birinchi moddaga ko‘ra, uni istagan vaqtda bekor qilishingiz mumkin. Bu haqda vakilingizga va uchinchi shaxslarga xabar bering.",
             "sub": "Ha. 141-modda: ishonchnomani istagan vaqtda bekor qilishingiz mumkin. Bu haqda vakilingizga va uchinchi shaxslarga xabar bering (142-modda).",
             "card": {"pill": "141, 142-moddalar", "steps": ["Istagan vaqtda bekor qilish mumkin", "Vakilga xabar bering", "Uchinchi shaxslarga xabar bering"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Qonun sharhi.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ishonchnoma berdingizmi? U qachongacha amal qiladi? 📝\n\n"
            "Ishonchnoma ko‘pi bilan 3 yil muddatga berilishi mumkin. Muddati ko‘rsatilmagan bo‘lsa, berilgan kundan boshlab 1 yil o‘z kuchini saqlaydi. Berilgan kuni ko‘rsatilmagan ishonchnoma haqiqiy emas.\n"
            "✅ Ishonchnoma bergan shaxs uni istagan vaqtda bekor qilishi mumkin.\n"
            "✅ Bekor qilganingiz haqida vakilga va ishonchnoma qaratilgan, sizga maʼlum uchinchi shaxslarga xabar bering.\n\n"
            + SRC.format(law="Fuqarolik kodeksi, 139, 141 va 142-moddalar") + "\n\n"
            "Siz kimgadir ishonchnoma berganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #ishonchnoma #notarius #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261220_ishvaqti",
        "date": "2026-12-20", "slot": "0800",
        "palette": "teal",
        "hook": "Kuniga 10 soat\nishlash mumkinmi?",
        "topic": "ISH VAQTI",
        "law": "Mehnat kodeksi, 182 va 415-moddalar",
        "law_short": "Mehnat kodeksi 182, 415-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Kuniga o‘n soatdan ishlayapsizmi? Qonun bo‘yicha qancha bo‘lishi kerak?",
             "sub": "Kuniga 10 soatdan ishlayapsizmi? Qonun bo‘yicha qancha bo‘lishi kerak?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining bir yuz sakson ikkinchi moddasiga ko‘ra, ish vaqti haftasiga qirq soatdan oshmasligi kerak.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksi 182-modda: ish vaqti haftasiga 40 soatdan oshmasligi kerak.",
             "card": {"pill": "Mehnat kodeksi · 182-modda", "big": "40 soat", "note": "haftasiga ko‘pi bilan"}},
            {"who": "qiz",
             "tts": "O‘smirlar uchun-chi?",
             "sub": "O‘smirlar uchun-chi?"},
            {"who": "yigit",
             "tts": "To‘rt yuz o‘n beshinchi moddaga ko‘ra, o‘n olti yoshdan o‘n sakkiz yoshgacha haftasiga o‘ttiz olti soat, o‘n besh yoshdan o‘n olti yoshgacha yigirma to‘rt soat. Ortiqcha ishlatishsa, mehnat inspeksiyasiga murojaat qiling.",
             "sub": "415-modda: 16 yoshdan 18 yoshgacha haftasiga 36 soat, 15 yoshdan 16 yoshgacha 24 soat. Ortiqcha ishlatishsa, mehnat inspeksiyasiga murojaat qiling.",
             "card": {"pill": "415-modda · o‘smirlar", "rows": [["16–18 yosh", "36 soat"], ["15–16 yosh", "24 soat"]], "note": "haftasiga ko‘pi bilan"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Kuniga 10 soatdan ishlayapsizmi? Qonun bo‘yicha qancha bo‘lishi kerak? ⏰\n\n"
            "Ish vaqtining normal davomiyligi besh yoki olti kunlik ish haftasida haftasiga 40 soatdan ortiq bo‘lishi mumkin emas.\n"
            "✅ 16 yoshdan 18 yoshgacha bo‘lgan xodimlar uchun — haftasiga ko‘pi bilan 36 soat, 15 yoshdan 16 yoshgacha — 24 soat.\n"
            "✅ Qonundan ortiq ishlatishsa, mehnat inspeksiyasiga murojaat qiling.\n\n"
            + SRC.format(law="Mehnat kodeksi, 182 va 415-moddalar") + "\n\n"
            "Siz haftasiga necha soat ishlaysiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ishvaqti #ishchihuquqi"
        ),
    },
    {
        "key": "hayot_20261220_homilador",
        "date": "2026-12-20", "slot": "1300",
        "palette": "lavender",
        "hook": "Eringiz ta’minot\nbermayaptimi?",
        "topic": "TAʼMINOT",
        "law": "Oila kodeksi, 117, 118 va 119-moddalar",
        "law_short": "Oila kodeksi 117, 118, 119-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Homiladorsiz, eringiz esa ta’minot bermayaptimi?",
             "sub": "Homiladorsiz, eringiz esa taʼminot bermayaptimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Oila kodeksining bir yuz o‘n yettinchi moddasiga ko‘ra, xotin homiladorlik davrida va bola tug‘ilgandan keyin uch yil davomida imkoniyati bor eridan sud orqali aliment talab qilishi mumkin.",
             "sub": "Men Qonun sharhiman. Oila kodeksi 117-modda: xotin homiladorlik davrida va bola tug‘ilgandan keyin 3 yil davomida imkoniyati bor eridan sud orqali aliment talab qilishi mumkin.",
             "card": {"pill": "Oila kodeksi · 117-modda", "big": "3 yil", "note": "homiladorlik davri va bola tug‘ilgandan keyin"}},
            {"who": "qiz",
             "tts": "Ajrashib ketgan bo‘lsa-chi?",
             "sub": "Ajrashib ketgan bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Bir yuz o‘n sakkizinchi moddaga ko‘ra, sobiq xotin ham shu muddatda aliment olish huquqiga ega. Kelishuv bo‘lmasa, sud har oy to‘lanadigan qat’iy summa belgilaydi.",
             "sub": "118-modda: sobiq xotin ham shu muddatda aliment olish huquqiga ega. Kelishuv bo‘lmasa, sud har oy to‘lanadigan qatʼiy summa belgilaydi (119-modda).",
             "card": {"pill": "118, 119-moddalar", "steps": ["Homiladorlik davrida", "Bola 3 yoshga to‘lguncha", "Kelishuv bo‘lmasa — sud"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va kerakli odamga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va kerakli odamga yuboring!",
             "end": True},
        ],
        "caption": (
            "Homiladorsiz, eringiz esa taʼminot bermayaptimi? 🤰\n\n"
            "Xotin homiladorlik davrida va bola tug‘ilgan kundan boshlab 3 yil davomida yetarli mablag‘i bor eridan sud orqali taʼminot (aliment) talab qilishga haqli.\n"
            "✅ Nikohdan ajralganidan keyin ham sobiq xotin shu muddatda aliment talab qilishi mumkin.\n"
            "✅ Kelishuv bo‘lmasa, sud alimentni har oy pul bilan to‘lanadigan qatʼiy summada belgilaydi.\n\n"
            + SRC.format(law="Oila kodeksi, 117, 118 va 119-moddalar") + "\n\n"
            "Bu huquq haqida bilarmidingiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oila #aliment #oilakodeksi"
        ),
    },
    {
        "key": "hayot_20261220_tovlamachilik",
        "date": "2026-12-20", "slot": "2100",
        "palette": "sky",
        "hook": "Qo‘rqitib pul\nso‘rashyaptimi?",
        "topic": "TOVLAMACHILIK",
        "law": "Jinoyat kodeksi, 165-modda",
        "law_short": "Jinoyat kodeksi 165-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Sirni oshkor qilaman deb sizdan pul talab qilishyaptimi?",
             "sub": "Sirni oshkor qilaman deb sizdan pul talab qilishyaptimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Bu tovlamachilik. Jinoyat kodeksining bir yuz oltmish beshinchi moddasiga ko‘ra, qo‘rqitib pul yoki mol-mulk talab qilish uch yildan besh yilgacha ozodlikni cheklash yoki ozodlikdan mahrum qilish bilan jazolanadi.",
             "sub": "Men Qonun sharhiman. Bu tovlamachilik. Jinoyat kodeksi 165-modda: qo‘rqitib pul yoki mol-mulk talab qilish 3 yildan 5 yilgacha ozodlikni cheklash yoki ozodlikdan mahrum qilish bilan jazolanadi.",
             "card": {"pill": "Jinoyat kodeksi · 165-modda", "big": "3–5 yil", "note": "ozodlikni cheklash yoki ozodlikdan mahrum qilish"}},
            {"who": "qiz",
             "tts": "Guruh bo‘lib qilishsa-chi?",
             "sub": "Guruh bo‘lib qilishsa-chi?"},
            {"who": "yigit",
             "tts": "Til biriktirgan guruh yoki takroran qilinsa, besh yildan o‘n yilgacha ozodlikdan mahrum qilinadi. Pul bermang, yozishmalarni saqlab, ichki ishlar organiga murojaat qiling.",
             "sub": "Til biriktirgan guruh yoki takroran qilinsa, 5 yildan 10 yilgacha ozodlikdan mahrum qilinadi. Pul bermang, yozishmalarni saqlab, ichki ishlar organiga murojaat qiling.",
             "card": {"pill": "165-modda · 2-qism", "rows": [["Oddiy holat", "3–5 yil"], ["Guruh, takror", "5–10 yil"]], "note": "pul bermang — murojaat qiling"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Sirni oshkor qilaman deb sizdan pul talab qilishyaptimi? 🚨\n\n"
            "Bu tovlamachilik: zo‘rlik ishlatish, mulkni yo‘q qilish, maxfiy maʼlumotni oshkor qilish yoki tuhmat tarqatish bilan qo‘rqitib mol-mulk yoki pul talab qilish 3 yildan 5 yilgacha ozodlikni cheklash yoki ozodlikdan mahrum qilish bilan jazolanadi.\n"
            "✅ Takroran, ko‘p miqdorda yoki oldindan til biriktirgan guruh tomonidan sodir etilsa — 5 yildan 10 yilgacha ozodlikdan mahrum qilish.\n"
            "✅ Pul bermang, yozishmalarni saqlang va ichki ishlar organiga murojaat qiling.\n\n"
            + SRC.format(law="Jinoyat kodeksi, 165-modda") + "\n\n"
            "Bunday holatga duch kelganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #tovlamachilik #jinoyatkodeksi #xavfsizlik"
        ),
    },
    {
        "key": "hayot_20261221_pasport",
        "date": "2026-12-21", "slot": "0800",
        "palette": "peach",
        "hook": "Pasport yo‘qolsa\njarima bormi?",
        "topic": "PASPORT",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 223-modda",
        "law_short": "MJtK 223-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Pasportingiz yo‘qolib qoldimi? Buning uchun jarima bormi?",
             "sub": "Pasportingiz yo‘qolib qoldimi? Buning uchun jarima bormi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining ikki yuz yigirma uchinchi moddasiga ko‘ra, pasport yoki ID-kartani yo‘qotish uchun bazaviy hisoblash miqdorining bir baravari miqdorida jarima solinadi.",
             "sub": "Men Qonun sharhiman. MJtK 223-modda: pasport yoki ID-kartani yo‘qotish uchun BHM ning 1 baravari miqdorida jarima solinadi.",
             "card": {"pill": "MJtK · 223-modda", "big": "1 BHM", "note": "pasport yoki ID-kartani yo‘qotish"}},
            {"who": "qiz",
             "tts": "Muddati o‘tgan pasport bilan yursa-chi?",
             "sub": "Muddati o‘tgan pasport bilan yursa-chi?"},
            {"who": "yigit",
             "tts": "Yaroqli pasport yoki ID-kartasiz yashash uchun bazaviy hisoblash miqdorining yarmi miqdorida jarima, bir yil ichida takrorlansa, uch baravar. Muddatini kuzatib, o‘z vaqtida almashtiring.",
             "sub": "Yaroqli pasport yoki ID-kartasiz yashash uchun BHM ning yarmi miqdorida jarima, 1 yil ichida takrorlansa — 3 baravar. Muddatini kuzatib, o‘z vaqtida almashtiring.",
             "card": {"pill": "223-modda · 1, 2-qism", "rows": [["Hujjatsiz", "1/2 BHM"], ["Takroran", "3 BHM"]], "note": "18 gacha va 60 dan katta — javobgar emas"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Pasportingiz yo‘qolib qoldimi? Buning uchun jarima bormi? 🪪\n\n"
            "Pasport yoki ID-kartani yo‘qotish, yaroqsiz holga keltirish yoki yo‘q qilish uchun BHM ning 1 baravari miqdorida jarima solinadi (1 yil ichida takrorlansa — 5 baravar).\n"
            "✅ Yaroqli pasport yoki ID-kartasiz yashash uchun — BHM ning yarmi miqdorida jarima, 1 yil ichida takrorlansa — 3 baravar.\n"
            "✅ 18 yoshgacha va 60 yoshdan oshgan shaxslar bu modda bo‘yicha javobgarlikka tortilmaydi. Hujjat muddatini kuzatib, o‘z vaqtida almashtiring.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 223-modda") + "\n\n"
            "Pasportingiz muddati qachon tugashini bilasizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #pasport #idkarta #jarima"
        ),
    },
    {
        "key": "hayot_20261221_tamir",
        "date": "2026-12-21", "slot": "1300",
        "palette": "mint",
        "hook": "Taʼmir sifatsiz\nchiqdimi?",
        "topic": "XIZMAT SIFATI",
        "law": "Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risidagi qonun, 19-modda",
        "law_short": "Isteʼmolchilar huquqlari qonuni 19-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Telefoningizni ta’mirlashdi, lekin baribir buzuqmi?",
             "sub": "Telefoningizni taʼmirlashdi, lekin baribir buzuqmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Iste’molchilar huquqlarini himoya qilish qonunining o‘n to‘qqizinchi moddasiga ko‘ra, kamchilikni bepul tuzatishni, narxni kamaytirishni yoki ishni qaytadan bajarishni talab qilishingiz mumkin.",
             "sub": "Men Qonun sharhiman. Isteʼmolchilar huquqlari qonuni 19-modda: kamchilikni bepul tuzatishni, narxni kamaytirishni yoki ishni qaytadan bajarishni talab qilishingiz mumkin.",
             "card": {"pill": "Isteʼmolchilar qonuni · 19-modda", "steps": ["Bepul tuzatish", "Narxni kamaytirish", "Qaytadan bajarish"]}},
            {"who": "qiz",
             "tts": "Ular cho‘zib yuborsa-chi?",
             "sub": "Ular cho‘zib yuborsa-chi?"},
            {"who": "yigit",
             "tts": "Kamchilik talab qilingan kundan boshlab yigirma kun ichida tuzatilishi kerak. Kechiksa, har bir kun uchun xizmat narxining bir foizi miqdorida penya to‘lanadi. Talabni yozma bering.",
             "sub": "Kamchilik talab qilingan kundan boshlab 20 kun ichida tuzatilishi kerak. Kechiksa, har bir kun uchun xizmat narxining 1 foizi miqdorida penya to‘lanadi. Talabni yozma bering.",
             "card": {"pill": "19-modda · muddat", "rows": [["Tuzatish", "20 kun"], ["Har kuni kechiksa", "1%"]], "note": "xizmat narxidan penya"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Telefoningizni taʼmirlashdi, lekin baribir buzuqmi? 🔧\n\n"
            "Ish yoki xizmatda jiddiy kamchilik bo‘lsa, isteʼmolchi kamchilikni bepul bartaraf etishni, narxni mutanosib kamaytirishni, ishni takroran bajarishni yoki shartnomani bekor qilib zararni qoplashni talab qilishi mumkin.\n"
            "✅ Kamchilik isteʼmolchi talab qilgan kundan boshlab 20 kun ichida bartaraf etilishi kerak (shartnomada qisqaroq muddat bo‘lishi mumkin).\n"
            "✅ Kechiktirilsa, ijrochi har bir kun uchun xizmat narxining 1 foizi miqdorida penya to‘laydi. Talabni yozma bering, chekni saqlang.\n\n"
            + SRC.format(law="Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risidagi qonun, 19-modda") + "\n\n"
            "Sizda shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #istemolchi #tamir #xizmat"
        ),
    },
    {
        "key": "hayot_20261221_maktab",
        "date": "2026-12-21", "slot": "2100",
        "palette": "teal",
        "hook": "Bola maktabga\nbormayaptimi?",
        "topic": "MAJBURIY TAʼLIM",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 47-modda",
        "law_short": "MJtK 47-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Farzandingizni maktabga yubormayapsizmi? Buning jarimasi bor!",
             "sub": "Farzandingizni maktabga yubormayapsizmi? Buning jarimasi bor!"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining qirq yettinchi moddasiga ko‘ra, bolaning majburiy ta’lim olishiga to‘sqinlik qilgan ota-onaga bazaviy hisoblash miqdorining o‘n besh baravaridan yigirma baravarigacha jarima solinadi.",
             "sub": "Men Qonun sharhiman. MJtK 47-modda: bolaning majburiy taʼlim olishiga to‘sqinlik qilgan ota-onaga BHM ning 15 baravaridan 20 baravarigacha jarima solinadi.",
             "card": {"pill": "MJtK · 47-modda", "big": "15–20 BHM", "note": "majburiy taʼlimga to‘sqinlik uchun"}},
            {"who": "qiz",
             "tts": "Takrorlansa-chi?",
             "sub": "Takrorlansa-chi?"},
            {"who": "yigit",
             "tts": "Bir yil ichida takrorlansa, yigirma baravaridan o‘ttiz baravarigacha jarima yoki o‘n besh sutkagacha ma’muriy qamoq. Farzandingiz ta’lim olishini ta’minlang.",
             "sub": "1 yil ichida takrorlansa — BHM ning 20 baravaridan 30 baravarigacha jarima yoki 15 sutkagacha maʼmuriy qamoq. Farzandingiz taʼlim olishini taʼminlang.",
             "card": {"pill": "47-modda · 7-qism", "rows": [["Ilk marta", "15–20 BHM"], ["Takroran", "20–30 BHM"]], "note": "yoki 15 sutkagacha qamoq (takror)"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ota-onalarga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va ota-onalarga yuboring!",
             "end": True},
        ],
        "caption": (
            "Farzandingizni maktabga yubormayapsizmi? Buning jarimasi bor! 🎒\n\n"
            "Ota-ona yoki ularning o‘rnini bosuvchi shaxslar bolaning majburiy umumiy o‘rta, o‘rta maxsus yoki kasb-hunar taʼlimi olishiga to‘sqinlik qilsa, BHM ning 15 baravaridan 20 baravarigacha jarima solinadi.\n"
            "✅ 1 yil ichida takrorlansa — BHM ning 20 baravaridan 30 baravarigacha jarima yoki 15 sutkagacha maʼmuriy qamoq.\n"
            "✅ Farzandingiz taʼlim olishini taʼminlang, muammo bo‘lsa maktab va mahalla bilan birga hal qiling.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 47-modda") + "\n\n"
            "Sizningcha, bu jazo to‘g‘rimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #talim #maktab #otaona"
        ),
    },
    {
        "key": "hayot_20261222_tungiish",
        "date": "2026-12-22", "slot": "0800",
        "palette": "lavender",
        "hook": "Tungi ish uchun\nko‘proq to‘lanadimi?",
        "topic": "TUNGI ISH",
        "law": "Mehnat kodeksi, 188 va 264-moddalar",
        "law_short": "Mehnat kodeksi 188, 264-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Tunda ishlayapsizmi? Buning uchun ko‘proq maosh berilishi kerakmi?",
             "sub": "Tunda ishlayapsizmi? Buning uchun ko‘proq maosh berilishi kerakmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining ikki yuz oltmish to‘rtinchi moddasiga ko‘ra, tungi vaqtdagi mehnat uchun kamida bir yarim baravar miqdorida haq to‘lanadi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksi 264-modda: tungi vaqtdagi mehnat uchun kamida 1,5 baravar miqdorida haq to‘lanadi.",
             "card": {"pill": "Mehnat kodeksi · 264-modda", "big": "1,5 baravar", "note": "tungi mehnat uchun kamida"}},
            {"who": "qiz",
             "tts": "Tungi vaqt qachondan boshlanadi?",
             "sub": "Tungi vaqt qachondan boshlanadi?"},
            {"who": "yigit",
             "tts": "Bir yuz sakson sakkizinchi moddaga ko‘ra, soat yigirma ikkidan oltigacha tungi vaqt hisoblanadi. Smenaning kamida yarmi tunga to‘g‘ri kelsa, ish odatda bir soatga qisqaradi. Hisob varag‘ingizni tekshiring.",
             "sub": "188-modda: soat 22:00 dan 06:00 gacha tungi vaqt hisoblanadi. Smenaning kamida yarmi tunga to‘g‘ri kelsa, ish odatda 1 soatga qisqaradi. Hisob varag‘ingizni tekshiring.",
             "card": {"pill": "188-modda · tungi vaqt", "rows": [["Tungi vaqt", "22:00–06:00"], ["Qisqarish", "1 soat"]], "note": "smenaning kamida yarmi tunda bo‘lsa"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Tunda ishlayapsizmi? Buning uchun ko‘proq maosh berilishi kerakmi? 🌙\n\n"
            "Tungi vaqtdagi mehnat uchun haq kamida 1,5 baravar miqdorida to‘lanadi. Aniq qo‘shimcha jamoa shartnomasi yoki mehnat shartnomasida belgilanadi.\n"
            "✅ Soat 22:00 dan 06:00 gacha bo‘lgan vaqt tungi vaqt hisoblanadi. Smenaning kamida yarmi tunga to‘g‘ri kelsa, ish odatda 1 soatga qisqartiriladi.\n"
            "✅ Hisob varag‘ingizni tekshiring, savol bo‘lsa ish beruvchidan yozma tushuntirish so‘rang.\n\n"
            + SRC.format(law="Mehnat kodeksi, 188 va 264-moddalar") + "\n\n"
            "Siz tunda ishlaganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #tungiish #ishhaqi"
        ),
    },
    {
        "key": "hayot_20261222_bolazarar",
        "date": "2026-12-22", "slot": "1300",
        "palette": "sky",
        "hook": "Bola sindirsa,\nkim to‘laydi?",
        "topic": "BOLA ZARARI",
        "law": "Fuqarolik kodeksi, 993 va 994-moddalar",
        "law_short": "Fuqarolik kodeksi 993, 994-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Bolangiz qo‘shnining derazasini sindirdimi? Zararni kim to‘laydi?",
             "sub": "Bolangiz qo‘shnining derazasini sindirdimi? Zararni kim to‘laydi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Fuqarolik kodeksining to‘qqiz yuz to‘qson uchinchi moddasiga ko‘ra, o‘n to‘rt yoshgacha bo‘lgan bola yetkazgan zarar uchun ota-onasi javob beradi, agar o‘z aybi yo‘qligini isbotlay olmasa.",
             "sub": "Men Qonun sharhiman. Fuqarolik kodeksi 993-modda: 14 yoshgacha bo‘lgan bola yetkazgan zarar uchun ota-onasi javob beradi, agar o‘z aybi yo‘qligini isbotlay olmasa.",
             "card": {"pill": "Fuqarolik kodeksi · 993-modda", "big": "14 yoshgacha", "note": "zarar uchun ota-ona javob beradi"}},
            {"who": "qiz",
             "tts": "O‘n besh yoshli bo‘lsa-chi?",
             "sub": "15 yoshli bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "To‘qqiz yuz to‘qson to‘rtinchi moddaga ko‘ra, o‘n to‘rt yoshdan o‘n sakkiz yoshgacha bo‘lganlar o‘zi javob beradi. Mol-mulki yetmasa, qolganini ota-ona to‘laydi. Avval qo‘shni bilan kelishing.",
             "sub": "994-modda: 14 yoshdan 18 yoshgacha bo‘lganlar o‘zi javob beradi. Mol-mulki yetmasa, qolganini ota-ona to‘laydi. Avval qo‘shni bilan kelishing.",
             "card": {"pill": "994-modda · 14–18 yosh", "rows": [["14 yoshgacha", "ota-ona"], ["14–18 yosh", "o‘zi"]], "note": "mablag‘i yetmasa — ota-ona"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ota-onalarga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va ota-onalarga yuboring!",
             "end": True},
        ],
        "caption": (
            "Bolangiz qo‘shnining derazasini sindirdimi? Zararni kim to‘laydi? 🪟\n\n"
            "14 yoshgacha bo‘lgan bola yetkazgan zarar uchun ota-onasi (farzandlikka oluvchilar) yoki vasiysi javob beradi, agar zarar ularning aybi bilan yetkazilmaganligini isbotlay olmasalar.\n"
            "✅ 14 yoshdan 18 yoshgacha bo‘lganlar umumiy asoslarda o‘zi javob beradi. Mol-mulki yoki daromadi yetmasa, yetishmagan qismini ota-ona yoki homiy to‘laydi.\n"
            "✅ Avval qo‘shni bilan tinch kelishishga harakat qiling, kelishilmasa masala sudda hal qilinadi.\n\n"
            + SRC.format(law="Fuqarolik kodeksi, 993 va 994-moddalar") + "\n\n"
            "Sizda shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #otaona #fuqarolikkodeksi #farzand"
        ),
    },
    {
        "key": "hayot_20261222_chekish",
        "date": "2026-12-22", "slot": "2100",
        "palette": "peach",
        "hook": "Avtobusda chekish\njarimasi bormi?",
        "topic": "CHEKISH",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 56¹-modda",
        "law_short": "MJtK 56¹-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Avtobusda yoki ish joyida sigaret chekyapsizmi? Buning jarimasi bor!",
             "sub": "Avtobusda yoki ish joyida sigaret chekyapsizmi? Buning jarimasi bor!"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining ellik olti prim moddasiga ko‘ra, jamoat joylarida, jumladan jamoat transportida chekish uchun bazaviy hisoblash miqdorining uchdan bir qismi miqdorida jarima solinadi.",
             "sub": "Men Qonun sharhiman. MJtK 56¹-modda: jamoat joylarida, jumladan jamoat transportida chekish uchun BHM ning 1/3 qismi miqdorida jarima solinadi.",
             "card": {"pill": "MJtK · 56¹-modda", "big": "1/3 BHM", "note": "jamoat joyida chekish uchun"}},
            {"who": "qiz",
             "tts": "Samolyotda chekilsa-chi?",
             "sub": "Samolyotda chekilsa-chi?"},
            {"who": "yigit",
             "tts": "Havo kemasida chekish uchun esa bazaviy hisoblash miqdorining ikki baravari miqdorida jarima. Chekmoqchi bo‘lsangiz, faqat maxsus ajratilgan joydan foydalaning.",
             "sub": "Havo kemasida chekish uchun esa BHM ning 2 baravari miqdorida jarima. Chekmoqchi bo‘lsangiz, faqat maxsus ajratilgan joydan foydalaning.",
             "card": {"pill": "56¹-modda · 1, 2-qism", "rows": [["Jamoat joyi", "1/3 BHM"], ["Samolyot", "2 BHM"]], "note": "maxsus ajratilgan joylar bundan mustasno"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Avtobusda yoki ish joyida sigaret chekyapsizmi? Buning jarimasi bor! 🚭\n\n"
            "Ish joylarida, sog‘liqni saqlash, taʼlim va sport muassasalarida, yoqilg‘i quyish shoxobchalarida va boshqa jamoat joylarida, jumladan jamoat transportida tamaki mahsulotini isteʼmol qilish uchun BHM ning 1/3 qismi miqdorida jarima solinadi.\n"
            "✅ Havo kemalarida chekish uchun — BHM ning 2 baravari miqdorida jarima.\n"
            "✅ Chekish uchun maxsus ajratilgan joylar bundan mustasno — faqat o‘sha joylardan foydalaning.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 56¹-modda") + "\n\n"
            "Sizningcha, bu jarima yetarlimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #chekish #jarima #sogliq"
        ),
    },
    {
        "key": "hayot_20261223_shartnoma",
        "date": "2026-12-23", "slot": "0800",
        "palette": "mint",
        "hook": "Shartnomasiz\nishlayapsizmi?",
        "topic": "SHARTNOMA",
        "law": "Mehnat kodeksi, 106 va 128-moddalar",
        "law_short": "Mehnat kodeksi 106, 128-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishlayapsiz-u, qo‘lingizda mehnat shartnomasi yo‘qmi? Bu qonuniymi?",
             "sub": "Ishlayapsiz-u, qo‘lingizda mehnat shartnomasi yo‘qmi? Bu qonuniymi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining bir yuz oltinchi moddasiga ko‘ra, mehnat shartnomasi yozma shaklda, kamida ikki nusxada tuziladi. Bir nusxasi xodimga beriladi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksi 106-modda: mehnat shartnomasi yozma shaklda, kamida 2 nusxada tuziladi. Bir nusxasi xodimga beriladi.",
             "card": {"pill": "Mehnat kodeksi · 106-modda", "big": "2 nusxa", "note": "yozma shaklda, biri — xodimga"}},
            {"who": "qiz",
             "tts": "Shartnomasiz ishga qo‘yishgan bo‘lsa-chi?",
             "sub": "Shartnomasiz ishga qo‘yishgan bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Bir yuz yigirma sakkizinchi moddaga ko‘ra, shartnoma ish boshlangan kundan tuzilgan hisoblanadi. Ish beruvchi uni uch kun ichida rasmiylashtirishi shart. Nusxangizni talab qiling.",
             "sub": "128-modda: shartnoma ish boshlangan kundan tuzilgan hisoblanadi. Ish beruvchi uni 3 kun ichida rasmiylashtirishi shart. Nusxangizni talab qiling.",
             "card": {"pill": "128-modda · haqiqatda ishga qo‘yish", "rows": [["Tuzilgan", "1-kundan"], ["Muddat", "3 kun"]], "note": "ish boshlangan kundan eʼtiboran"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ishlayotgan do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va ishlayotgan do‘stlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ishlayapsiz-u, qo‘lingizda mehnat shartnomasi yo‘qmi? 📝\n\n"
            "Mehnat shartnomasi yozma shaklda (qog‘ozda yoki elektron), kamida 2 nusxada tuziladi, bir nusxasi xodimga beriladi.\n"
            "✅ Agar sizni shartnomasiz ishga qo‘yishgan bo‘lsa, shartnoma ish boshlangan kundan tuzilgan hisoblanadi.\n"
            "✅ Ish beruvchi mehnat munosabatlarini ish boshlangan kundan 3 kun ichida rasmiylashtirishi shart — shartnoma nusxangizni talab qiling.\n\n"
            + SRC.format(law="Mehnat kodeksi, 106 va 128-moddalar") + "\n\n"
            "Sizda yozma shartnoma bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ish #shartnoma"
        ),
    },
    {
        "key": "hayot_20261223_otalik",
        "date": "2026-12-23", "slot": "1300",
        "palette": "lavender",
        "hook": "Nikohsiz bola\notasiz qoladimi?",
        "topic": "OTALIK",
        "law": "Oila kodeksi, 61, 62 va 64-moddalar",
        "law_short": "Oila kodeksi 61, 62, 64-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ota-ona nikohdan o‘tmagan bo‘lsa, bolaning otasi qanday belgilanadi?",
             "sub": "Ota-ona nikohdan o‘tmagan bo‘lsa, bolaning otasi qanday belgilanadi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Oila kodeksining oltmish birinchi moddasiga ko‘ra, ota va ona fuqarolik holati dalolatnomalarini qayd qilish organiga birgalikda ariza berishadi.",
             "sub": "Men Qonun sharhiman. Oila kodeksi 61-modda: ota va ona FHDYo organiga birgalikda ariza berishadi.",
             "card": {"pill": "Oila kodeksi · 61-modda", "big": "Birgalikda ariza", "note": "ota va ona — FHDYo organiga"}},
            {"who": "qiz",
             "tts": "Ota rozi bo‘lmasa-chi?",
             "sub": "Ota rozi bo‘lmasa-chi?"},
            {"who": "yigit",
             "tts": "Oltmish ikkinchi moddaga ko‘ra, otalik sudda belgilanadi. Arizani ota-onadan biri yoki vasiy beradi. Shunda bola nikohdagi bolalar bilan teng huquqli bo‘ladi. Dalillarni to‘plang.",
             "sub": "62-modda: otalik sudda belgilanadi. Arizani ota-onadan biri yoki vasiy beradi. Shunda bola nikohdagi bolalar bilan teng huquqli bo‘ladi. Dalillarni to‘plang.",
             "card": {"pill": "62 va 64-moddalar", "rows": [["Qayerda", "sudda"], ["Huquqi", "teng"]], "note": "otalik sud tartibida belgilansa"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va kerakli insonga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va kerakli insonga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ota-ona nikohdan o‘tmagan bo‘lsa, bolaning otasi qanday belgilanadi? 👶\n\n"
            "Ota va ona FHDYo organiga birgalikda ariza berishsa, otalik shu ariza asosida belgilanadi.\n"
            "✅ Birgalikda ariza bo‘lmasa, otalik sud tartibida belgilanadi: arizani ota-onadan biri, vasiy (homiy) yoki bola voyaga yetgach o‘zi beradi. Sud birga yashash, umumiy ro‘zg‘or, bolani birga tarbiyalash kabi dalillarni inobatga oladi.\n"
            "✅ Otalik belgilangach, bola nikohdagi bolalar bilan teng huquq va majburiyatlarga ega bo‘ladi.\n\n"
            + SRC.format(law="Oila kodeksi, 61, 62 va 64-moddalar") + "\n\n"
            "Bu haqda savolingiz bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #otalik #farzand"
        ),
    },
    {
        "key": "hayot_20261223_svetofor",
        "date": "2026-12-23", "slot": "2100",
        "palette": "peach",
        "hook": "Qizil chiroqqa\no‘tdingizmi?",
        "topic": "SVETOFOR",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 128⁴-modda",
        "law_short": "MJtK 128⁴-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Svetoforning qizil chirog‘ida o‘tib ketdingizmi? Jarimasi qancha?",
             "sub": "Svetoforning qizil chirog‘ida o‘tib ketdingizmi? Jarimasi qancha?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz yigirma sakkiz to‘rt prim moddasiga ko‘ra, taqiqlovchi signalga bo‘ysunmasdan o‘tish uchun bazaviy hisoblash miqdorining uch baravari miqdorida jarima solinadi.",
             "sub": "Men Qonun sharhiman. MJtK 128⁴-modda: taqiqlovchi signalga bo‘ysunmasdan o‘tish uchun BHM ning 3 baravari miqdorida jarima solinadi.",
             "card": {"pill": "MJtK · 128⁴-modda", "big": "3 BHM", "note": "qizil chiroqqa o‘tish uchun"}},
            {"who": "qiz",
             "tts": "Faqat to‘xtash chizig‘ini bosib o‘tsa-chi?",
             "sub": "Faqat to‘xtash chizig‘ini bosib o‘tsa-chi?"},
            {"who": "yigit",
             "tts": "Moddaning birinchi qismiga ko‘ra, bunga bazaviy hisoblash miqdorining yarmi miqdorida jarima solinadi. Sariq chiroqdayoq sekinlang va to‘xtash chizig‘idan oldin to‘xtang.",
             "sub": "Moddaning 1-qismiga ko‘ra, bunga BHM ning 1/2 qismi miqdorida jarima solinadi. Sariq chiroqdayoq sekinlang va to‘xtash chizig‘idan oldin to‘xtang.",
             "card": {"pill": "128⁴-modda · 1, 2-qism", "rows": [["Stop chiziq", "1/2 BHM"], ["Qizil chiroq", "3 BHM"]], "note": "taqiqlovchi signalda"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Svetoforning qizil chirog‘ida o‘tib ketdingizmi? Jarimasi qancha? 🚦\n\n"
            "Svetoforning taqiqlovchi signaliga yoki tartibga soluvchining taqiqlovchi ishorasiga bo‘ysunmasdan o‘tish uchun BHM ning 3 baravari miqdorida jarima solinadi.\n"
            "✅ Taqiqlovchi signalda to‘xtash chizig‘ini bosib kirish uchun — BHM ning 1/2 qismi miqdorida jarima.\n"
            "✅ Sariq chiroqdayoq sekinlang va to‘xtash chizig‘idan oldin to‘xtang.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 128⁴-modda") + "\n\n"
            "Sizningcha, bu jarima to‘g‘rimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #yhq #svetofor #jarima"
        ),
    },
    {
        "key": "hayot_20261224_ishdazarar",
        "date": "2026-12-24", "slot": "0800",
        "palette": "teal",
        "hook": "Ishda jihozni\nbuzdingizmi?",
        "topic": "ISHDA ZARAR",
        "law": "Mehnat kodeksi, 340, 342 va 344-moddalar",
        "law_short": "Mehnat kodeksi 340, 342, 344-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishda qimmat jihozni buzib qo‘ydingizmi? Hammasini to‘laysizmi?",
             "sub": "Ishda qimmat jihozni buzib qo‘ydingizmi? Hammasini to‘laysizmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining uch yuz qirqinchi moddasiga ko‘ra, xodim zarar uchun odatda o‘zining o‘rtacha oylik ish haqi doirasida javob beradi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksi 340-modda: xodim zarar uchun odatda o‘zining o‘rtacha oylik ish haqi doirasida javob beradi.",
             "card": {"pill": "Mehnat kodeksi · 340-modda", "big": "1 oylik maosh", "note": "odatda javobgarlik chegarasi"}},
            {"who": "qiz",
             "tts": "Qachon to‘liq to‘lanadi?",
             "sub": "Qachon to‘liq to‘lanadi?"},
            {"who": "yigit",
             "tts": "Masalan, zarar qasddan yoki mast holda yetkazilgan bo‘lsa. Undirishdan oldin ish beruvchi tekshiruv o‘tkazib, sizdan yozma tushuntirish so‘rashi shart. Tushuntirishda hammasini aniq yozing.",
             "sub": "Masalan, zarar qasddan yoki mast holda yetkazilgan bo‘lsa. Undirishdan oldin ish beruvchi tekshiruv o‘tkazib, sizdan yozma tushuntirish so‘rashi shart. Tushuntirishda hammasini aniq yozing.",
             "card": {"pill": "342 va 344-moddalar", "rows": [["Qasddan", "to‘liq"], ["Mast holda", "to‘liq"]], "note": "avval tekshiruv va tushuntirish xati"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ishda qimmat jihozni buzib qo‘ydingizmi? Hammasini to‘laysizmi? 🛠️\n\n"
            "Umumiy qoidaga ko‘ra, xodim ish beruvchiga yetkazgan zarar uchun o‘zining o‘rtacha oylik ish haqi doirasida javob beradi.\n"
            "✅ Qonunda belgilangan hollarda zarar to‘liq qoplanadi: masalan, qasddan yoki mast holda yetkazilganda, to‘liq moddiy javobgarlik shartnomasi bo‘yicha kamomad chiqqanda.\n"
            "✅ Ish beruvchi avval xizmat tekshiruvi o‘tkazishi va sizdan yozma tushuntirish so‘rashi shart — unda vaziyatni aniq yozing.\n\n"
            + SRC.format(law="Mehnat kodeksi, 340, 342 va 344-moddalar") + "\n\n"
            "Sizda shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ish #maosh"
        ),
    },
    {
        "key": "hayot_20261224_avariya",
        "date": "2026-12-24", "slot": "1300",
        "palette": "sky",
        "hook": "Mashina urib ketsa,\nkim to‘laydi?",
        "topic": "AVARIYA",
        "law": "Fuqarolik kodeksi, 999 va 1021-moddalar",
        "law_short": "Fuqarolik kodeksi 999, 1021-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Yo‘lda sizni mashina urib ketdimi? Zararni kim to‘laydi?",
             "sub": "Yo‘lda sizni mashina urib ketdimi? Zararni kim to‘laydi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Fuqarolik kodeksining to‘qqiz yuz to‘qson to‘qqizinchi moddasiga ko‘ra, zararni mashina egasi to‘laydi. U faqat yengib bo‘lmas kuch yoki jabrlanuvchining qasdini isbotlasa, ozod bo‘ladi.",
             "sub": "Men Qonun sharhiman. Fuqarolik kodeksi 999-modda: zararni mashina egasi to‘laydi. U faqat yengib bo‘lmas kuch yoki jabrlanuvchining qasdini isbotlasa, ozod bo‘ladi.",
             "card": {"pill": "Fuqarolik kodeksi · 999-modda", "big": "Mashina egasi", "note": "yetkazilgan zararni to‘laydi"}},
            {"who": "qiz",
             "tts": "Ma’naviy zarar-chi?",
             "sub": "Maʼnaviy zarar-chi?"},
            {"who": "yigit",
             "tts": "Bir ming yigirma birinchi moddaga ko‘ra, sog‘liqqa zarar yetsa, ma’naviy zarar ham aybidan qat’i nazar qoplanadi. Miqdorini sud belgilaydi. Shifokor hujjatlari va cheklarni saqlang.",
             "sub": "1021-modda: sog‘liqqa zarar yetsa, maʼnaviy zarar ham aybidan qatʼi nazar qoplanadi. Miqdorini sud belgilaydi. Shifokor hujjatlari va cheklarni saqlang.",
             "card": {"pill": "1021-modda · maʼnaviy zarar", "rows": [["Asos", "sog‘liqqa zarar"], ["Miqdori", "sud belgilaydi"]], "note": "aybidan qatʼi nazar qoplanadi"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Yo‘lda sizni mashina urib ketdimi? Zararni kim to‘laydi? 🚗\n\n"
            "Transport vositasi oshiqcha xavf manbai hisoblanadi: u yetkazgan zararni mashinaning qonuniy egasi to‘laydi. U zarar yengib bo‘lmas kuch yoki jabrlanuvchining qasdi oqibatida yuz berganini isbotlasagina, javobgarlikdan ozod bo‘ladi.\n"
            "✅ Sog‘liqqa zarar yetgan bo‘lsa, maʼnaviy zarar ham aybidan qatʼi nazar pul bilan qoplanadi, miqdorini sud belgilaydi.\n"
            "✅ Hodisani YHXBga rasmiylashtiring, shifokor hujjatlari va xarajat cheklarini saqlang.\n\n"
            + SRC.format(law="Fuqarolik kodeksi, 999 va 1021-moddalar") + "\n\n"
            "Sizda shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #avariya #fuqarolikkodeksi #piyoda"
        ),
    },
    {
        "key": "hayot_20261224_petarda",
        "date": "2026-12-24", "slot": "2100",
        "palette": "lavender",
        "hook": "Petarda otsangiz,\njarima bormi?",
        "topic": "PETARDA",
        "law": "Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 185¹-modda",
        "law_short": "MJtK 185¹-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Yangi yilda petarda otmoqchimisiz? Jarimasini bilasizmi?",
             "sub": "Yangi yilda petarda otmoqchimisiz? Jarimasini bilasizmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz sakson besh prim moddasiga ko‘ra, pirotexnikadan qonunga xilof foydalanganga bazaviy hisoblash miqdorining o‘n besh baravaridan yigirma besh baravarigacha jarima solinadi.",
             "sub": "Men Qonun sharhiman. MJtK 185¹-modda: pirotexnikadan qonunga xilof foydalanganga BHM ning 15 baravaridan 25 baravarigacha jarima solinadi.",
             "card": {"pill": "MJtK · 185¹-modda", "big": "15–25 BHM", "note": "qonunga xilof foydalanish uchun"}},
            {"who": "qiz",
             "tts": "Uyda saqlasa-chi?",
             "sub": "Uyda saqlasa-chi?"},
            {"who": "yigit",
             "tts": "Qonunga xilof saqlash yoki tashish uchun o‘ttiz baravarigacha, chetdan olib kirish uchun ellik baravarigacha jarima. Buyumlar musodara qilinadi. Bolalaringizga ham tushuntiring.",
             "sub": "Qonunga xilof saqlash yoki tashish uchun 30 baravarigacha, chetdan olib kirish uchun 50 baravarigacha jarima. Buyumlar musodara qilinadi. Bolalaringizga ham tushuntiring.",
             "card": {"pill": "185¹-modda · 2, 3-qism", "rows": [["Saqlash", "15–30 BHM"], ["Olib kirish", "25–50 BHM"]], "note": "buyumlar musodara qilinadi"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ota-onalarga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va ota-onalarga yuboring!",
             "end": True},
        ],
        "caption": (
            "Yangi yilda petarda otmoqchimisiz? Jarimasini bilasizmi? 🎆\n\n"
            "Pirotexnika buyumlaridan qonunga xilof foydalanganlik uchun BHM ning 15 baravaridan 25 baravarigacha jarima solinadi va buyumlar musodara qilinadi.\n"
            "✅ Qonunga xilof tayyorlash, saqlash yoki tashish uchun — 15 baravaridan 30 baravarigacha jarima.\n"
            "✅ O‘zbekistonga qonunga xilof olib kirish uchun — 25 baravaridan 50 baravarigacha jarima.\n"
            "✅ Bayram oldidan bolalaringizga ham tushuntiring.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 185¹-modda") + "\n\n"
            "Sizningcha, bu jarima to‘g‘rimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #yangiyil #petarda #jarima"
        ),
    },
    {
        "key": "hayot_20261225_otabola",
        "date": "2026-12-25", "slot": "0800",
        "palette": "mint",
        "hook": "Ajrashgan ota\nbolani ko‘ra oladimi?",
        "topic": "OTA VA BOLA",
        "law": "Oila kodeksi, 76-modda",
        "law_short": "Oila kodeksi 76-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Ajrashgandan keyin bolangizni ko‘rsatishmayaptimi?",
             "sub": "Ajrashgandan keyin bolangizni ko‘rsatishmayaptimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Oila kodeksining yetmish oltinchi moddasiga ko‘ra, alohida yashayotgan ota yoki ona bola bilan ko‘rishish va tarbiyasida qatnashish huquqiga ega. Bu bolaga zarar keltirmasa, ikkinchi tomon to‘sqinlik qilmasligi kerak.",
             "sub": "Men Qonun sharhiman. Oila kodeksi 76-modda: alohida yashayotgan ota yoki ona bola bilan ko‘rishish va tarbiyasida qatnashish huquqiga ega. Bu bolaga zarar keltirmasa, ikkinchi tomon to‘sqinlik qilmasligi kerak.",
             "card": {"pill": "Oila kodeksi · 76-modda", "big": "Ko‘rishish", "note": "alohida yashayotgan ota-onaning huquqi"}},
            {"who": "qiz",
             "tts": "Kelisha olmasak-chi?",
             "sub": "Kelisha olmasak-chi?"},
            {"who": "yigit",
             "tts": "Yozma kelishuv tuzish mumkin. Bo‘lmasa, nizoni sud vasiylik va homiylik organi ishtirokida hal qiladi. Maktab va shifoxonadan bola haqida ma’lumot olishga haqlisiz.",
             "sub": "Yozma kelishuv tuzish mumkin. Bo‘lmasa, nizoni sud vasiylik va homiylik organi ishtirokida hal qiladi. Maktab va shifoxonadan bola haqida maʼlumot olishga haqlisiz.",
             "card": {"pill": "76-modda · 3–5-qismlar", "steps": ["Yozma kelishuv", "Kelishuv bo‘lmasa — sud", "Bola haqida maʼlumot olish"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va kerakli odamga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va kerakli odamga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ajrashgandan keyin bolangizni ko‘rsatishmayaptimi? 👨‍👧\n\n"
            "Boladan alohida yashayotgan ota yoki ona bola bilan ko‘rishish, uning tarbiyasida va taʼlimi masalalarini hal etishda qatnashish huquqiga ega. Ko‘rishish bolaga zarar keltirmasa, bola bilan yashayotgan ota-ona bunga to‘sqinlik qilmasligi kerak.\n"
            "✅ Ota-ona bu masalada yozma kelishuv tuzishi mumkin; kelisha olmasa, nizoni sud vasiylik va homiylik organi ishtirokida hal qiladi.\n"
            "✅ Alohida yashayotgan ota-ona tarbiya, davolash va boshqa muassasalardan bola haqida maʼlumot olishga haqli.\n\n"
            + SRC.format(law="Oila kodeksi, 76-modda") + "\n\n"
            "Bu huquq haqida bilarmidingiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oila #oilakodeksi #ajrashish"
        ),
    },
    {
        "key": "hayot_20261225_qurilish",
        "date": "2026-12-25", "slot": "1300",
        "palette": "peach",
        "hook": "Ruxsatsiz qurilgan uy\nkimniki?",
        "topic": "QURILISH",
        "law": "Fuqarolik kodeksi, 212-modda",
        "law_short": "Fuqarolik kodeksi 212-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Ruxsatnomasiz uy qurdingizmi? Uni sotsa bo‘ladimi?",
             "sub": "Ruxsatnomasiz uy qurdingizmi? Uni sotsa bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Fuqarolik kodeksining ikki yuz o‘n ikkinchi moddasiga ko‘ra, ajratilmagan yerda yoki ruxsatnomasiz qurilgan imoratga quruvchi mulk huquqini ololmaydi. Uni sotish, hadya qilish va ijaraga berish mumkin emas.",
             "sub": "Men Qonun sharhiman. Fuqarolik kodeksi 212-modda: ajratilmagan yerda yoki ruxsatnomasiz qurilgan imoratga quruvchi mulk huquqini ololmaydi. Uni sotish, hadya qilish va ijaraga berish mumkin emas.",
             "card": {"pill": "Fuqarolik kodeksi · 212-modda", "rows": [["Sotish", "mumkin emas"], ["Hadya", "mumkin emas"], ["Ijara", "mumkin emas"]], "note": "mulk huquqi vujudga kelmaydi"}},
            {"who": "qiz",
             "tts": "Buzib tashlashlari mumkinmi?",
             "sub": "Buzib tashlashlari mumkinmi?"},
            {"who": "yigit",
             "tts": "Ha, sud buzishga qaror qilishi mumkin, xarajat quruvchining hisobidan. Yer o‘zingizniki bo‘lsa, sud mulk huquqini tan olishi mumkin. Qurishdan oldin ruxsatnoma oling.",
             "sub": "Ha, sud buzishga qaror qilishi mumkin, xarajat quruvchining hisobidan. Yer o‘zingizniki bo‘lsa, sud mulk huquqini tan olishi mumkin. Qurishdan oldin ruxsatnoma oling.",
             "card": {"pill": "212-modda · 3, 4-qismlar", "steps": ["Buzish — quruvchi hisobidan", "Yer egasi — sud orqali", "Avval ruxsatnoma oling"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va uy quruvchilarga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va uy quruvchilarga yuboring!",
             "end": True},
        ],
        "caption": (
            "Ruxsatnomasiz uy qurdingizmi? Uni sotsa bo‘ladimi? 🏠\n\n"
            "Qurilish uchun ajratilmagan yerda, zarur ruxsatnomasiz yoki qurilish normalarini jiddiy buzib qurilgan imorat o‘zboshimchalik bilan qurilgan hisoblanadi. Quruvchi unga mulk huquqini ololmaydi va uni sotish, hadya qilish, ijaraga berishga haqli emas.\n"
            "✅ Sud bunday imoratni quruvchi tomonidan yoki uning hisobidan buzish haqida qaror chiqarishi mumkin.\n"
            "✅ Yer uchastkasi egasiga sud mulk huquqini tan olishi mumkin, lekin imorat boshqalarning huquqini buzsa yoki hayotga xavf tug‘dirsa — yo‘q. Qurishdan oldin ruxsatnoma oling.\n\n"
            + SRC.format(law="Fuqarolik kodeksi, 212-modda") + "\n\n"
            "Uy qurishda ruxsatnoma olganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #qurilish #uyjoy #fuqarolikkodeksi"
        ),
    },
    {
        "key": "hayot_20261225_hayvon",
        "date": "2026-12-25", "slot": "2100",
        "palette": "lavender",
        "hook": "Qo‘shnining iti\nqopdimi?",
        "topic": "UY HAYVONI",
        "law": "MJtK, 110 va 111-moddalar",
        "law_short": "MJtK 110, 111-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Qo‘shnining iti qopdimi? Egasi javob beradimi?",
             "sub": "Qo‘shnining iti qopdimi? Egasi javob beradimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz o‘ninchi moddasiga ko‘ra, hayvon saqlash qoidalarini buzganga bazaviy hisoblash miqdorining uch baravaridan besh baravarigacha jarima. Zarar yetsa, o‘n besh baravarigacha.",
             "sub": "Men Qonun sharhiman. MJtK 110-modda: hayvon saqlash qoidalarini buzganga BHM ning 3 baravaridan 5 baravarigacha jarima. Zarar yetsa, 15 baravarigacha.",
             "card": {"pill": "MJtK · 110-modda", "rows": [["Qoida buzilsa", "3–5 BHM"], ["Zarar yetsa", "10–15 BHM"]], "note": "fuqarolar uchun jarima"}},
            {"who": "qiz",
             "tts": "Hayvonni qiynasa-chi?",
             "sub": "Hayvonni qiynasa-chi?"},
            {"who": "yigit",
             "tts": "Bir yuz o‘n birinchi moddaga ko‘ra, qiynaganga yetti baravaridan o‘n baravarigacha jarima. Hayvon o‘lsa, o‘n besh sutkagacha qamoq mumkin. Videoga olib, ichki ishlar organiga ariza bering.",
             "sub": "111-modda: qiynaganga 7 baravaridan 10 baravarigacha jarima. Hayvon o‘lsa, 15 sutkagacha qamoq mumkin. Videoga olib, ichki ishlar organiga ariza bering.",
             "card": {"pill": "MJtK · 111-modda", "rows": [["Qiynash", "7–10 BHM"], ["Hayvon o‘lsa", "15–25 BHM"]], "note": "yoki 15 sutkagacha qamoq"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va qo‘shnilaringizga yuboring!",
             "end": True},
        ],
        "caption": (
            "Qo‘shnining iti bolangizni qopib oldimi? Egasi javob beradimi? 🐕\n\n"
            "Shahar va boshqa aholi punktlarida hayvon saqlash qoidalarini buzgan fuqaroga BHM ning 3 baravaridan 5 baravarigacha jarima solinadi. Bu odamlar sog‘lig‘iga yoki mol-mulkiga zarar yetkazsa — 10 baravaridan 15 baravarigacha.\n"
            "✅ Hayvonlarni qiynash — 7–10 BHM jarima; takroran, voyaga yetmagan bola oldida yoki hayvon o‘lsa yoki mayib bo‘lsa — 15–25 BHM yoki 15 sutkagacha maʼmuriy qamoq.\n"
            "✅ It qopsa, darhol shifokorga boring, holatni qayd eting va ichki ishlar organiga ariza bering.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 110 va 111-moddalar") + "\n\n"
            "Mahallangizda daydi itlar muammosi bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #itlar #hayvonlar #jarima"
        ),
    },
    {
        "key": "hayot_20261226_bayramish",
        "date": "2026-12-26", "slot": "0800",
        "palette": "teal",
        "hook": "Bayramda ishlasangiz\nqancha olasiz?",
        "topic": "BAYRAMDA ISH",
        "law": "Mehnat kodeksi, 210 va 263-moddalar",
        "law_short": "Mehnat kodeksi 210, 263-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Yangi yil kuni ishga chaqirishdimi? Qancha haq olishingizni bilasizmi?",
             "sub": "Yangi yil kuni ishga chaqirishdimi? Qancha haq olishingizni bilasizmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining ikki yuz oltmish uchinchi moddasiga ko‘ra, dam olish va ishlanmaydigan bayram kunlaridagi ish uchun kamida ikki hissa haq to‘lanadi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksi 263-modda: dam olish va ishlanmaydigan bayram kunlaridagi ish uchun kamida ikki hissa haq to‘lanadi.",
             "card": {"pill": "Mehnat kodeksi · 263-modda", "big": "×2 haq", "note": "bayram va dam olish kunidagi ish uchun"}},
            {"who": "qiz",
             "tts": "Ishlashga majburmanmi?",
             "sub": "Ishlashga majburmanmi?"},
            {"who": "yigit",
             "tts": "Ikki yuz o‘ninchi moddaga ko‘ra, qonundagi favqulodda holatlardan tashqari, roziligingizsiz jalb etilmaysiz. Xohlasangiz, boshqa dam olish kuni olasiz, unda ish bir hissa to‘lanadi.",
             "sub": "210-modda: qonundagi favqulodda holatlardan tashqari, roziligingizsiz jalb etilmaysiz. Xohlasangiz, boshqa dam olish kuni olasiz, unda ish 1 hissa to‘lanadi.",
             "card": {"pill": "210 va 263-moddalar", "steps": ["Roziligingiz — shart", "Haq — kamida 2 hissa", "Yoki dam kuni + 1 hissa"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Yangi yil kuni ishga chaqirishdimi? Qancha haq olishingiz kerak? 🎄\n\n"
            "Dam olish kunlari va ishlanmaydigan bayram kunlaridagi (masalan, 1-yanvar) ish uchun kamida ikki hissa miqdorida haq to‘lanadi.\n"
            "✅ Qonunda sanab o‘tilgan favqulodda holatlardan tashqari, bu kunlarda xodim roziligisiz ishga jalb etilmaydi.\n"
            "✅ Xodim xohlasa, boshqa dam olish kuni beriladi — bunda ish kamida bir hissa to‘lanadi, dam olish kuni uchun esa haq to‘lanmaydi.\n\n"
            + SRC.format(law="Mehnat kodeksi, 210 va 263-moddalar") + "\n\n"
            "Siz bayramda ishlaysizmi yoki dam olasizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #yangiyil #ishhaqi"
        ),
    },
    {
        "key": "hayot_20261226_tezlik",
        "date": "2026-12-26", "slot": "1300",
        "palette": "peach",
        "hook": "Tezlikni oshirdingizmi?\nJarima qancha?",
        "topic": "TEZLIK",
        "law": "MJtK, 128³-modda",
        "law_short": "MJtK 128³-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Kamera tezlikni oshirganingizni yozib oldimi? Jarimasi qancha bo‘ladi?",
             "sub": "Kamera tezlikni oshirganingizni yozib oldimi? Jarimasi qancha bo‘ladi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz yigirma sakkiz uch prim moddasiga ko‘ra, yigirma kilometrgacha oshirsangiz bir, qirq kilometrgacha besh bazaviy hisoblash miqdori jarima.",
             "sub": "Men Qonun sharhiman. MJtK 128³-modda: 20 km/soatgacha oshirsangiz 1, 40 km/soatgacha 5 BHM jarima.",
             "card": {"pill": "MJtK · 128³-modda", "rows": [["20 gacha", "1 BHM"], ["20–40", "5 BHM"]], "note": "km/soat oshirilsa"}},
            {"who": "qiz",
             "tts": "Undan ham tez haydasa-chi?",
             "sub": "Undan ham tez haydasa-chi?"},
            {"who": "yigit",
             "tts": "Oltmish kilometrgacha to‘qqiz, undan ortiq bo‘lsa o‘n besh baravar jarima. Kamera ko‘rsatgan tezlikdan besh kilometr chegirib hisoblanadi. Belgilarga qarab haydang.",
             "sub": "60 km/soatgacha 9, undan ortiq bo‘lsa 15 baravar jarima. Kamera ko‘rsatgan tezlikdan 5 km/soat chegirib hisoblanadi. Belgilarga qarab haydang.",
             "card": {"pill": "MJtK · 128³-modda", "rows": [["40–60", "9 BHM"], ["60 dan ortiq", "15 BHM"]], "note": "5 km/soat xatolik chegiriladi"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Kamera tezlikni oshirganingizni yozib oldimi? Jarimasi qancha? 🚗\n\n"
            "Belgilangan tezlikni 20 km/soatgacha oshirish — BHM ning 1 baravari, 20 dan 40 km/soatgacha — 5 baravari, 40 dan 60 km/soatgacha — 9 baravari, 60 km/soatdan ortiq — 15 baravari miqdorida jarima.\n"
            "✅ Qayd etilgan tezlikdan 5 km/soat (o‘lchash xatoligi) chegirib hisoblanadi.\n"
            "✅ Yo‘l belgilariga qarang — ayniqsa aholi punktlari va maktablar yonida.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 128³-modda") + "\n\n"
            "Sizning shahringizda tezlik kameralari ko‘pmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #jarima #haydovchi #yhxx"
        ),
    },
    {
        "key": "hayot_20261226_bankilova",
        "date": "2026-12-26", "slot": "2100",
        "palette": "lavender",
        "hook": "Kartangizdan pul\no‘g‘irlandimi?",
        "topic": "O‘G‘RILIK",
        "law": "Jinoyat kodeksi, 169-modda",
        "law_short": "Jinoyat kodeksi 169-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Telefoningizni olib, bank ilovasidan pul o‘tkazib olishdimi? Bu qanday jinoyat?",
             "sub": "Telefoningizni olib, bank ilovasidan pul o‘tkazib olishdimi? Bu qanday jinoyat?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Jinoyat kodeksining bir yuz oltmish to‘qqizinchi moddasiga ko‘ra, bu o‘g‘rilik. Axborot tizimiga ruxsatsiz kirib qilinsa, besh yildan sakkiz yilgacha ozodlikdan mahrum qilinadi.",
             "sub": "Men Qonun sharhiman. Jinoyat kodeksi 169-modda: bu o‘g‘rilik. Axborot tizimiga ruxsatsiz kirib qilinsa, 5 yildan 8 yilgacha ozodlikdan mahrum qilinadi.",
             "card": {"pill": "JK · 169-modda, 3-qism", "big": "5–8 yil", "note": "axborot tizimiga ruxsatsiz kirib o‘g‘irlik"}},
            {"who": "qiz",
             "tts": "Pul yechilsa, nima qilay?",
             "sub": "Pul yechilsa, nima qilay?"},
            {"who": "yigit",
             "tts": "Darhol bankka qo‘ng‘iroq qilib, kartani bloklang. Keyin ichki ishlar organiga ariza bering. Oddiy o‘g‘rilik uchun ham uch yilgacha ozodlikdan mahrum qilish mumkin.",
             "sub": "Darhol bankka qo‘ng‘iroq qilib, kartani bloklang. Keyin ichki ishlar organiga ariza bering. Oddiy o‘g‘rilik uchun ham 3 yilgacha ozodlikdan mahrum qilish mumkin.",
             "card": {"pill": "Amaliy qadamlar", "steps": ["Kartani bloklang", "Bankka xabar bering", "IIOga ariza bering"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ota-onangizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va ota-onangizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Telefoningizni olib, bank ilovasidan pul o‘tkazib olishdimi? Bu — jinoyat! 💳\n\n"
            "O‘zganing mol-mulkini yashirin talon-toroj qilish — o‘g‘rilik. Axborot tizimiga qonunga xilof (ruxsatsiz) kirib yoki undan foydalanib sodir etilsa — 5 yildan 8 yilgacha ozodlikdan mahrum qilish.\n"
            "✅ Oddiy o‘g‘rilik uchun ham BHM ning 50 baravarigacha jarima yoki 3 yilgacha ozodlikdan mahrum qilish nazarda tutilgan.\n"
            "✅ Pul yechilsa — darhol bankka qo‘ng‘iroq qilib kartani bloklang va ichki ishlar organiga ariza bering. Telefoningizga parol qo‘ying.\n\n"
            + SRC.format(law="Jinoyat kodeksi, 169-modda") + "\n\n"
            "Telefoningizda bank ilovasi parol bilan himoyalanganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #ogrilik #bankkarta #xavfsizlik"
        ),
    },
    {
        "key": "hayot_20261227_ushlab",
        "date": "2026-12-27", "slot": "0800",
        "palette": "sky",
        "hook": "Maoshdan pul\nushlab qolishdimi?",
        "topic": "MAOSH",
        "law": "Mehnat kodeksi, 269 va 270-moddalar",
        "law_short": "Mehnat kodeksi 269, 270-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ish haqingizdan rahbar o‘zicha pul ushlab qolyaptimi? Bunga haqqi bormi?",
             "sub": "Ish haqingizdan rahbar o‘zicha pul ushlab qolyaptimi? Bunga haqqi bormi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining ikki yuz oltmish to‘qqizinchi moddasiga ko‘ra, ushlab qolish umumiy qoidaga ko‘ra yozma roziligingiz bilan bo‘ladi. Soliq, sud qarori kabi qonundagi hollar bundan mustasno.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksi 269-modda: ushlab qolish umumiy qoidaga ko‘ra yozma roziligingiz bilan bo‘ladi. Soliq, sud qarori kabi qonundagi hollar bundan mustasno.",
             "card": {"pill": "Mehnat kodeksi · 269-modda", "big": "Yozma rozilik", "note": "roziliksiz — faqat qonunda sanalgan hollarda"}},
            {"who": "qiz",
             "tts": "Qancha ushlab qolishi mumkin?",
             "sub": "Qancha ushlab qolishi mumkin?"},
            {"who": "yigit",
             "tts": "Ikki yuz yetmishinchi moddaga ko‘ra, jami ushlab qolish ish haqining ellik foizidan, aliment bo‘yicha esa yetmish foizidan oshmaydi. Hisob-kitob varaqangizni so‘rab, tekshiring.",
             "sub": "270-modda: jami ushlab qolish ish haqining 50 foizidan, aliment bo‘yicha esa 70 foizidan oshmaydi. Hisob-kitob varaqangizni so‘rab, tekshiring.",
             "card": {"pill": "Mehnat kodeksi · 270-modda", "rows": [["Umumiy", "50%"], ["Aliment", "70%"]], "note": "hisoblangan ish haqidan ko‘pi bilan"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ishlaydigan do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va ishlaydigan do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Ish haqingizdan rahbar o‘zicha pul ushlab qolyaptimi? 💸\n\n"
            "Umumiy qoidaga ko‘ra, ish haqidan ushlab qolish xodimning yozma roziligi bilan amalga oshiriladi. Roziliksiz — faqat qonunda sanalgan hollarda (soliqlar, sud qarorlari va ijro hujjatlari, qaytarilmagan bo‘nak, o‘rtacha oylik ish haqidan oshmaydigan zarar va boshqalar).\n"
            "✅ Har bir to‘lovda jami ushlab qolish hisoblangan ish haqining 50 foizidan, aliment bo‘yicha esa 70 foizidan oshmasligi kerak.\n"
            "✅ Hisob-kitob varaqangizni so‘rang va har bir ushlab qolish asosini tekshiring.\n\n"
            + SRC.format(law="Mehnat kodeksi, 269 va 270-moddalar") + "\n\n"
            "Sizning maoshingizdan ham ushlab qolishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnatkodeksi #ishhaqi #maosh"
        ),
    },
    {
        "key": "hayot_20261227_yetkazish",
        "date": "2026-12-27", "slot": "1300",
        "palette": "peach",
        "hook": "Buyurtma\nkechikdimi?",
        "topic": "KECHIKKAN TOVAR",
        "law": "Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risidagi qonun, 12¹-modda",
        "law_short": "Isteʼmolchilar huquqlari qonuni 12¹-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Onlayn buyurtma qilgan tovaringiz vaqtida kelmadimi? Sotuvchi javob beradimi?",
             "sub": "Onlayn buyurtma qilgan tovaringiz vaqtida kelmadimi? Sotuvchi javob beradimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Iste’molchilar huquqlari qonunining o‘n ikki prim moddasiga ko‘ra, tovarni topshirish muddati buzilsa, sotuvchi kechikkan har bir kun uchun yarim foiz penya to‘laydi.",
             "sub": "Men Qonun sharhiman. Isteʼmolchilar huquqlari qonuni 12¹-modda: tovarni topshirish muddati buzilsa, sotuvchi kechikkan har bir kun uchun 0,5 foiz penya to‘laydi.",
             "card": {"pill": "Qonun · 12¹-modda", "big": "0,5%", "note": "har bir kechikkan kun uchun"}},
            {"who": "qiz",
             "tts": "Penya qanchagacha o‘sadi?",
             "sub": "Penya qanchagacha o‘sadi?"},
            {"who": "yigit",
             "tts": "Penya jami tovar bahosidan oshmaydi va sotuvchini tovarni topshirishdan ozod qilmaydi. Sotuvchiga yozma talab yuboring.",
             "sub": "Penya jami tovar bahosidan oshmaydi va sotuvchini tovarni topshirishdan ozod qilmaydi. Sotuvchiga yozma talab yuboring.",
             "card": {"pill": "12¹-modda", "steps": ["Penya ≤ tovar bahosi", "Tovar baribir topshiriladi", "Yozma talab yuboring"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va onlayn xarid qiladigan do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va onlayn xarid qiladigan do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Onlayn buyurtma qilgan tovaringiz vaqtida kelmadimi? 📦\n\n"
            "Oldi-sotdi shartnomasi bo‘yicha tovarni topshirish muddati buzilsa, sotuvchi har bir kechikkan vaqt birligi (shartnomaga qarab kun yoki soat) uchun majburiyatning bajarilmagan qismining 0,5 foizi miqdorida isteʼmolchiga penya to‘laydi.\n"
            "✅ Penyaning umumiy summasi topshirilmagan tovar bahosidan oshmaydi; shartnomada bu foizni kamaytirib bo‘lmaydi.\n"
            "✅ Penya to‘lash sotuvchini tovarni topshirishdan va zararni qoplashdan ozod qilmaydi. Sotuvchiga yozma talab yuboring, chek va yozishmalarni saqlang.\n\n"
            + SRC.format(law="Isteʼmolchilarning huquqlarini himoya qilish to‘g‘risidagi qonun, 12¹-modda") + "\n\n"
            "Sizning buyurtmangiz ham kechikkanmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #isteʼmolchi #onlaynxarid #penya"
        ),
    },
    {
        "key": "hayot_20261227_yolgonchaqiruv",
        "date": "2026-12-27", "slot": "2100",
        "palette": "mint",
        "hook": "Yolg‘on qo‘ng‘iroq\njarimasi qancha?",
        "topic": "YOLG‘ON CHAQIRUV",
        "law": "MJtK, 199-modda",
        "law_short": "MJtK 199-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Hazil uchun yuz ikkiga yoki yuz birga yolg‘on qo‘ng‘iroq qilsa, nima bo‘ladi?",
             "sub": "Hazil uchun 102 ga yoki 101 ga yolg‘on qo‘ng‘iroq qilsa, nima bo‘ladi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz to‘qson to‘qqizinchi moddasiga ko‘ra, maxsus xizmatlarni qasddan aldab chaqirganlik uchun bir baravardan uch baravargacha bazaviy hisoblash miqdorida jarima solinadi.",
             "sub": "Men Qonun sharhiman. MJtK 199-modda: maxsus xizmatlarni qasddan aldab chaqirganlik uchun 1 baravardan 3 baravargacha BHM miqdorida jarima solinadi.",
             "card": {"pill": "MJtK · 199-modda", "big": "1–3 BHM", "note": "maxsus xizmatlarni qasddan aldab chaqirganlik uchun"}},
            {"who": "qiz",
             "tts": "Qaysi xizmatlar kiradi?",
             "sub": "Qaysi xizmatlar kiradi?"},
            {"who": "yigit",
             "tts": "Ichki ishlar, yong‘in, tez yordam va boshqa maxsus xizmatlar. Soxta chaqiruv yordamni kechiktiradi, bolalarga ham tushuntiring.",
             "sub": "Ichki ishlar, yong‘in, tez yordam va boshqa maxsus xizmatlar. Soxta chaqiruv yordamni kechiktiradi, bolalarga ham tushuntiring.",
             "card": {"pill": "Maxsus xizmatlar", "rows": [["Yong‘in", "101"], ["Ichki ishlar", "102"], ["Tez yordam", "103"]], "note": "faqat zarurat bo‘lsa qo‘ng‘iroq qiling"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va farzandli do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va farzandli do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Hazil uchun 102 ga yoki 101 ga yolg‘on qo‘ng‘iroq qilsa, nima bo‘ladi? 🚨\n\n"
            "Ichki ishlar organi, yong‘inga qarshi xizmat, tez tibbiy yordam va boshqa maxsus xizmatlarni qasddan aldab chaqirganlik uchun BHM ning 1 baravaridan 3 baravarigacha miqdorda jarima solinadi.\n"
            "✅ Soxta chaqiruv tufayli haqiqiy yordamga muhtoj odam kutib qoladi.\n"
            "✅ Bolalarga favqulodda raqamlar o‘yin emasligini tushuntiring.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 199-modda") + "\n\n"
            "Farzandlaringiz favqulodda raqamlarni bilishadimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #yolgonchaqiruv #favqulodda #jarima"
        ),
    },
    {
        "key": "hayot_20261228_nikohyoshi",
        "date": "2026-12-28", "slot": "0800",
        "palette": "teal",
        "hook": "17 yoshda\nnikoh mumkinmi?",
        "topic": "NIKOH YOSHI",
        "law": "Oila kodeksi, 15 va 16-moddalar",
        "law_short": "Oila kodeksi 15, 16-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Qizingizni o‘n yetti yoshda turmushga bermoqchimisiz? Bu mumkinmi?",
             "sub": "Qizingizni 17 yoshda turmushga bermoqchimisiz? Bu mumkinmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Oila kodeksining o‘n beshinchi moddasiga ko‘ra, nikoh yoshi erkak va ayol uchun o‘n sakkiz yosh. Uzrli sabab bo‘lsa, hokim uni ko‘pi bilan bir yilga kamaytirishi mumkin.",
             "sub": "Men Qonun sharhiman. Oila kodeksi 15-modda: nikoh yoshi erkak va ayol uchun 18 yosh. Uzrli sabab bo‘lsa, hokim uni ko‘pi bilan 1 yilga kamaytirishi mumkin.",
             "card": {"pill": "Oila kodeksi · 15-modda", "big": "18 yosh", "note": "uzrli sabab bilan hokim ko‘pi bilan 1 yilga kamaytiradi"}},
            {"who": "qiz",
             "tts": "Yana qanday hollarda nikoh tuzilmaydi?",
             "sub": "Yana qanday hollarda nikoh tuzilmaydi?"},
            {"who": "yigit",
             "tts": "O‘n oltinchi moddaga ko‘ra, boshqa nikohda turgan, yaqin qon qarindoshlar yoki sud layoqatsiz deb topgan shaxslar nikohlana olmaydi. Nikohni davlat ro‘yxatidan o‘tkazing.",
             "sub": "16-modda: boshqa nikohda turgan, yaqin qon qarindoshlar yoki sud layoqatsiz deb topgan shaxslar nikohlana olmaydi. Nikohni davlat ro‘yxatidan o‘tkazing.",
             "card": {"pill": "Oila kodeksi · 16-modda", "steps": ["Boshqa nikohda turgan", "Yaqin qon qarindoshlar", "Sud layoqatsiz deb topgan"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va farzandi bor do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va farzandi bor do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Qizingizni 17 yoshda turmushga bermoqchimisiz? Bu mumkinmi? 💍\n\n"
            "Nikoh yoshi erkaklar va ayollar uchun 18 yosh. Uzrli sabablar va alohida hollarda (homiladorlik, farzand tug‘ilishi, voyaga yetmaganning to‘liq muomalaga layoqatli deb e’lon qilinishi) nikoh ro‘yxatga olinadigan joydagi tuman yoki shahar hokimi bu yoshni ko‘pi bilan 1 yilga kamaytirishi mumkin.\n"
            "✅ Boshqa ro‘yxatdan o‘tgan nikohda turgan shaxslar, to‘g‘ri shajara bo‘yicha qon qarindoshlar, tug‘ishgan va o‘gay aka-uka, opa-singillar, farzandlikka oluvchi va olinganlar hamda sud muomalaga layoqatsiz deb topgan shaxslar o‘rtasida nikoh tuzilmaydi.\n"
            "✅ Nikohni albatta davlat ro‘yxatidan o‘tkazing.\n\n"
            + SRC.format(law="Oila kodeksi, 15 va 16-moddalar") + "\n\n"
            "Sizningcha, 18 yosh nikoh uchun to‘g‘ri yoshmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #nikoh #nikohyoshi"
        ),
    },
    {
        "key": "hayot_20261228_shikast",
        "date": "2026-12-28", "slot": "1300",
        "palette": "lavender",
        "hook": "Urib jarohat\nyetkazsa — jazo?",
        "topic": "YENGIL SHIKAST",
        "law": "Jinoyat kodeksi, 109-modda",
        "law_short": "Jinoyat kodeksi 109-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Janjalda urib jarohat yetkazsa, qanday jazo bor?",
             "sub": "Janjalda urib, jarohat yetkazsa, qanday jazo bor?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Jinoyat kodeksining bir yuz to‘qqizinchi moddasiga ko‘ra, sog‘liq olti kundan ortiq, yigirma bir kungacha buzilsa, bu yengil shikast. Jazo — katta jarimadan bir yilgacha ozodlikdan mahrum qilishgacha.",
             "sub": "Men Qonun sharhiman. Jinoyat kodeksi 109-modda: sog‘liq 6 kundan ortiq, 21 kungacha buzilsa, bu yengil shikast. Jazo — katta jarimadan 1 yilgacha ozodlikdan mahrum qilishgacha.",
             "card": {"pill": "Jinoyat kodeksi · 109-modda", "rows": [["Sog‘liq", "6–21 kun"], ["Jarima", "25–50 BHM"], ["Ozodlik", "1 yilgacha"]], "note": "ozodlikdan mahrum qilish"}},
            {"who": "qiz",
             "tts": "Guruh bo‘lib urishsa-chi?",
             "sub": "Guruh bo‘lib urishsa-chi?"},
            {"who": "yigit",
             "tts": "Guruh bo‘lib yoki qurol bilan bo‘lsa, jazo ikki yilgacha ozodlikni cheklash yoki ozodlikdan mahrum qilish. Jabrlansangiz, tibbiy ko‘rikdan o‘tib, ichki ishlar organiga ariza bering.",
             "sub": "Guruh bo‘lib yoki qurol bilan bo‘lsa, jazo 2 yilgacha ozodlikni cheklash yoki ozodlikdan mahrum qilish. Jabrlansangiz, tibbiy ko‘rikdan o‘tib, ichki ishlar organiga ariza bering.",
             "card": {"pill": "Jabrlansangiz", "steps": ["Tibbiy ko‘rikdan o‘ting", "Guvohlarni yozib oling", "IIBga ariza bering"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Janjalda urib, jarohat yetkazsa, qanday jazo bor? 🥊\n\n"
            "Sog‘liqning 6 kundan ortiq, ammo 21 kundan ko‘p bo‘lmagan muddatga buzilishiga olib kelgan qasddan shikast — badanga yengil shikast. Jazo: BHM ning 25 baravaridan 50 baravarigacha jarima yoki 2 yilgacha axloq tuzatish ishlari, yoki 1 yilgacha ozodlikni cheklash, yoki 1 yilgacha ozodlikdan mahrum qilish.\n"
            "✅ Guruh bo‘lib, qurol yoki sovuq qurol sifatida ishlatiladigan narsa bilan yoxud diniy taassub zamirida sodir etilsa — 1 yildan 2 yilgacha ozodlikni cheklash yoki ozodlikdan mahrum qilish.\n"
            "✅ Jabrlansangiz, darhol tibbiy ko‘rikdan o‘ting, guvohlarni yozib oling va ichki ishlar organiga ariza bering.\n\n"
            + SRC.format(law="Jinoyat kodeksi, 109-modda") + "\n\n"
            "Janjalni tinch hal qilishning eng yaxshi yo‘li nima deb o‘ylaysiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #jinoyatkodeksi #janjal #jarohat"
        ),
    },
    {
        "key": "hayot_20261228_hisoblagich",
        "date": "2026-12-28", "slot": "2100",
        "palette": "sky",
        "hook": "Hisoblagichga\ntegsangiz — jarima?",
        "topic": "HISOBLAGICH",
        "law": "MJtK, 101-modda",
        "law_short": "MJtK 101-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Hisoblagichni to‘xtatsangiz yoki tokka o‘zboshimcha ulansangiz, nima bo‘ladi?",
             "sub": "Hisoblagichni to‘xtatsangiz yoki tokka o‘zboshimcha ulansangiz, nima bo‘ladi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz birinchi moddasiga ko‘ra, tarmoqqa o‘zboshimcha ulanish yoki hisoblagich ko‘rsatkichini o‘zgartirish uchun fuqarolarga o‘n beshdan yigirma baravargacha bazaviy hisoblash miqdorida jarima.",
             "sub": "Men Qonun sharhiman. MJtK 101-modda: tarmoqqa o‘zboshimcha ulanish yoki hisoblagich ko‘rsatkichini o‘zgartirish uchun fuqarolarga 15 baravardan 20 baravargacha BHM jarima.",
             "card": {"pill": "MJtK · 101-modda", "rows": [["Fuqaro", "15–20 BHM"], ["Mansabdor", "25–30 BHM"]], "note": "o‘zboshimcha ulanish uchun"}},
            {"who": "qiz",
             "tts": "Plombasi uzilgan bo‘lsa-chi?",
             "sub": "Plombasi uzilgan bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Plombani qasddan buzish ham shu moddaga kiradi. Hisoblagich nosoz bo‘lsa, o‘zingiz tegmang, korxonaga yozma murojaat qiling.",
             "sub": "Plombani qasddan buzish ham shu moddaga kiradi. Hisoblagich nosoz bo‘lsa, o‘zingiz tegmang, korxonaga yozma murojaat qiling.",
             "card": {"pill": "Hisoblagich nosoz bo‘lsa", "steps": ["O‘zingiz tegmang", "Korxonaga yozma murojaat", "Dalolatnoma oling"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Hisoblagichni to‘xtatsangiz yoki tokka o‘zboshimcha ulansangiz, nima bo‘ladi? ⚡\n\n"
            "Elektr, issiqlik energiyasi va gaz tarmoqlariga o‘zboshimchalik bilan ulanish, hisoblagich yoki uning plombasini qasddan shikastlash, hisoblagich ko‘rsatkichini o‘zgartirish uchun fuqarolarga BHM ning 15 baravaridan 20 baravarigacha, mansabdor shaxslarga 25 baravaridan 30 baravarigacha jarima solinadi.\n"
            "✅ Tijorat maqsadida ulanib oz miqdorda talon-toroj qilish esa MJtK 61-moddasi bo‘yicha alohida javobgarlikka sabab bo‘ladi.\n"
            "✅ Hisoblagich nosoz bo‘lsa, o‘zingiz tegmang — taʼminot korxonasiga yozma murojaat qiling.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 101-modda") + "\n\n"
            "Hisoblagichingiz to‘g‘ri ishlayaptimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #elektr #hisoblagich #jarima"
        ),
    },
    {
        "key": "hayot_20261229_uskuna",
        "date": "2026-12-29", "slot": "0800",
        "palette": "peach",
        "hook": "Ishda narsa\nbuzib qo‘ydingizmi?",
        "topic": "MODDIY JAVOBGARLIK",
        "law": "Mehnat kodeksi, 340, 342, 347-moddalar",
        "law_short": "Mehnat kodeksi 340, 342, 347-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishda kompyuter yoki uskunani bilmasdan buzib qo‘ysangiz, butun narxini to‘laysizmi?",
             "sub": "Ishda kompyuter yoki uskunani bilmasdan buzib qo‘ysangiz, butun narxini to‘laysizmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining uch yuz qirqinchi moddasiga ko‘ra, odatda xodim o‘zining o‘rtacha oylik ish haqi doirasida javob beradi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksining 340-moddasiga ko‘ra, odatda xodim o‘zining o‘rtacha oylik ish haqi doirasida javob beradi.",
             "card": {"pill": "Mehnat kodeksi · 340-modda", "big": "1 oylik", "note": "o‘rtacha oylik ish haqi doirasida"}},
            {"who": "qiz",
             "tts": "Qachon to‘liq to‘lanadi?",
             "sub": "Qachon to‘liq to‘lanadi?"},
            {"who": "yigit",
             "tts": "Qasddan yoki mast holda zarar yetkazilsa, to‘liq to‘lanadi. Zarar oylikdan ko‘p bo‘lsa yoki bir oy o‘tsa, faqat sud orqali undiriladi. Avval yozma tushuntirish bering.",
             "sub": "Qasddan yoki mast holda zarar yetkazilsa, to‘liq to‘lanadi. Zarar oylikdan ko‘p bo‘lsa yoki 1 oy o‘tsa, faqat sud orqali undiriladi. Avval yozma tushuntirish bering.",
             "card": {"pill": "342, 347-moddalar", "rows": [["Qasddan", "to‘liq"], ["Mast holda", "to‘liq"], ["Oylikdan ko‘p", "sudda"]], "note": "buyruq bilan — 1 oy ichida"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Ishda uskunani bilmasdan buzib qo‘ysangiz, butun narxini to‘laysizmi? 🛠️\n\n"
            "Odatda xodim yetkazilgan to‘g‘ridan-to‘g‘ri haqiqiy zarar uchun o‘zining o‘rtacha oylik ish haqi doirasida javob beradi.\n"
            "✅ Qasddan, mast holda yoki jinoyat natijasida zarar yetkazilsa — to‘liq miqdorda.\n"
            "✅ Zarar o‘rtacha oylikdan oshsa yoki aniqlanganiga 1 oy o‘tgan bo‘lsa — faqat sud orqali undiriladi.\n"
            "✅ Ish beruvchi qaror qilishdan oldin xizmat tekshiruvi o‘tkazib, sizdan yozma tushuntirish oladi.\n\n"
            + SRC.format(law="Mehnat kodeksi, 340, 342, 347-moddalar") + "\n\n"
            "Ishda shunday holatga tushganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnat #ishhaqi #xodim"
        ),
    },
    {
        "key": "hayot_20261229_tirnash",
        "date": "2026-12-29", "slot": "1300",
        "palette": "teal",
        "hook": "Mashinangizni\ntirnab ketishdimi?",
        "topic": "MULKKA ZARAR",
        "law": "MJtK, 61²-modda",
        "law_short": "MJtK 61²-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Kimdir mashinangizni ataylab tirnab yoki oynasini sindirib ketsa, unga nima bo‘ladi?",
             "sub": "Kimdir mashinangizni ataylab tirnab yoki oynasini sindirib ketsa, unga nima bo‘ladi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining oltmish bir ikki prim moddasiga ko‘ra, zarar o‘ttiz bazaviy hisoblash miqdorigacha bo‘lsa, besh baravargacha jarima solinadi.",
             "sub": "Men Qonun sharhiman. MJtK 61²-moddasiga ko‘ra, zarar 30 BHMgacha bo‘lsa, 5 baravargacha BHM jarima solinadi.",
             "card": {"pill": "MJtK · 61²-modda", "rows": [["30 BHMgacha", "≤5 BHM"], ["30–100 BHM", "5–10 BHM"]], "note": "jarima zarar miqdoriga bog‘liq"}},
            {"who": "qiz",
             "tts": "Zarar kattaroq bo‘lsa-chi?",
             "sub": "Zarar kattaroq bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Zarar o‘ttizdan yuz bazaviy miqdorgacha bo‘lsa, besh baravardan o‘n baravargacha jarima yoki o‘n besh sutkagacha qamoq. Videoni saqlang va ichki ishlar organiga ariza bering.",
             "sub": "Zarar 30 dan 100 BHMgacha bo‘lsa, 5 baravardan 10 baravargacha jarima yoki 15 sutkagacha qamoq. Videoni saqlang va ichki ishlar organiga ariza bering.",
             "card": {"pill": "Zarar ko‘rsangiz", "steps": ["Videoni saqlang", "Zararni suratga oling", "IIBga ariza bering"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va haydovchi do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Kimdir mashinangizni ataylab tirnab yoki oynasini sindirib ketsa, unga nima bo‘ladi? 🚗\n\n"
            "Birovning mulkini qasddan nobud qilish yoki unga zarar yetkazish uchun ma’muriy javobgarlik bor.\n"
            "✅ Zarar 30 BHMgacha bo‘lsa — BHM ning 5 baravarigacha jarima.\n"
            "✅ Zarar 30 dan 100 BHMgacha bo‘lsa — 5 baravaridan 10 baravarigacha jarima yoki 15 sutkagacha maʼmuriy qamoq.\n"
            "✅ Kamera yozuvini saqlang, zararni suratga oling va ichki ishlar organiga ariza bering.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik to‘g‘risidagi kodeks, 61²-modda") + "\n\n"
            "Mashinangizga shunday zarar yetganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mashina #haydovchi #jarima"
        ),
    },
    {
        "key": "hayot_20261229_ushlangan",
        "date": "2026-12-29", "slot": "2100",
        "palette": "lavender",
        "hook": "Ushlab qolishsa —\nhuquqingiz nima?",
        "topic": "USHLANGANDA",
        "law": "Jinoyat-protsessual kodeksi, 48, 226-moddalar",
        "law_short": "JPK 48, 226-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Sizni gumon bilan ushlab qolishsa, qanday huquqlaringiz bor?",
             "sub": "Sizni gumon bilan ushlab qolishsa, qanday huquqlaringiz bor?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Jinoyat-protsessual kodeksining qirq sakkizinchi moddasiga ko‘ra, nimada gumon qilinayotganingizni bilish, himoyachi olish va advokat yoki yaqin qarindoshga qo‘ng‘iroq qilish huquqingiz bor.",
             "sub": "Men Qonun sharhiman. JPK 48-moddasiga ko‘ra, nimada gumon qilinayotganingizni bilish, himoyachi olish va advokat yoki yaqin qarindoshga qo‘ng‘iroq qilish huquqingiz bor.",
             "card": {"pill": "JPK · 48-modda", "steps": ["Gumonni bilish", "Himoyachi olish", "Qarindoshga qo‘ng‘iroq"]}},
            {"who": "qiz",
             "tts": "Ko‘rsatuv berishga majburmanmi?",
             "sub": "Ko‘rsatuv berishga majburmanmi?"},
            {"who": "yigit",
             "tts": "Yo‘q, ko‘rsatuv berishdan bosh tortishingiz mumkin. Ushlab turish ko‘pi bilan qirq sakkiz soat, uni faqat sud uzaytira oladi. Avval himoyachi talab qiling.",
             "sub": "Yo‘q, ko‘rsatuv berishdan bosh tortishingiz mumkin. Ushlab turish ko‘pi bilan 48 soat, uni faqat sud uzaytira oladi. Avval himoyachi talab qiling.",
             "card": {"pill": "JPK · 226-modda", "big": "48 soat", "note": "ko‘pi bilan; sud yana 48 soatga uzaytirishi mumkin"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Sizni gumon bilan ushlab qolishsa, qanday huquqlaringiz bor? ⚖️\n\n"
            "Gumon qilinuvchi nimada gumon qilinayotganini bilish, ushlangan paytdan himoyachiga ega bo‘lish va advokat yoki yaqin qarindoshiga qo‘ng‘iroq qilish huquqiga ega.\n"
            "✅ Ko‘rsatuv berish majburiy emas — undan bosh tortish mumkin.\n"
            "✅ Ushlab turish ko‘pi bilan 48 soat; uni faqat sud yana 48 soatga uzaytirishi mumkin.\n"
            "✅ So‘roqdan oldin himoyachi bilan uchrashishni talab qiling.\n\n"
            + SRC.format(law="Jinoyat-protsessual kodeksi, 48, 226-moddalar") + "\n\n"
            "Bu huquqlarni bilarmidingiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #huquqlarim #advokat #himoya"
        ),
    },
    {
        "key": "hayot_20261230_hisobkitob",
        "date": "2026-12-30", "slot": "0800",
        "palette": "mint",
        "hook": "Ishdan ketdingiz —\npulingiz qachon?",
        "topic": "HISOB-KITOB",
        "law": "Mehnat kodeksi, 171, 172-moddalar",
        "law_short": "MK 171, 172-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ishdan bo‘shadingiz, lekin oxirgi oylik va ta’til pulini berishmayapti. Qachon to‘lashlari shart?",
             "sub": "Ishdan bo‘shadingiz, lekin oxirgi oylik va ta’til pulini berishmayapti. Qachon to‘lashlari shart?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining bir yuz yetmish ikkinchi moddasiga ko‘ra, ish haqi va foydalanilmagan ta’til uchun kompensatsiya ishdan bo‘shagan kuningiz to‘lanadi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksining 172-moddasiga ko‘ra, ish haqi va foydalanilmagan ta’til uchun kompensatsiya ishdan bo‘shagan kuningiz to‘lanadi.",
             "card": {"pill": "Mehnat kodeksi · 172-modda", "steps": ["Qolgan ish haqi", "Ta’til kompensatsiyasi", "Bo‘shagan kuni to‘lanadi"]}},
            {"who": "qiz",
             "tts": "O‘sha kuni ishga chiqmagan bo‘lsam-chi?",
             "sub": "O‘sha kuni ishga chiqmagan bo‘lsam-chi?"},
            {"who": "yigit",
             "tts": "Unda talab qilganingizdan keyin uch kundan kechiktirmay to‘lanadi. Mehnat daftarchasi va buyruq nusxasi esa bo‘shagan kuni beriladi. Talabingizni yozma topshiring.",
             "sub": "Unda talab qilganingizdan keyin 3 kundan kechiktirmay to‘lanadi. Mehnat daftarchasi va buyruq nusxasi esa bo‘shagan kuni beriladi. Talabingizni yozma topshiring.",
             "card": {"pill": "Mehnat kodeksi · 172-modda", "big": "3 kun", "note": "talab qilingandan keyin, kechiktirmay"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Ishdan bo‘shadingiz, oxirgi oylik va ta’til pulini qachon berishlari shart? 💼\n\n"
            "Mehnat shartnomasi bekor qilinganda qolgan ish haqi, foydalanilmagan ta’til uchun kompensatsiya va boshqa to‘lovlar ishdan bo‘shagan kuni to‘lanadi.\n"
            "✅ O‘sha kuni ishlamagan bo‘lsangiz — hisob-kitob talab qilinganidan keyin 3 kundan kechiktirmay to‘lanadi.\n"
            "✅ Mehnat daftarchasi va bo‘shatish haqidagi buyruq nusxasi bo‘shagan kuni beriladi.\n"
            "✅ Talabingizni yozma topshiring va nusxasini saqlang.\n\n"
            + SRC.format(law="Mehnat kodeksi, 171, 172-moddalar") + "\n\n"
            "Sizga hisob-kitobni o‘z vaqtida berishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnathuquqi #ishhaqi #xodim"
        ),
    },
    {
        "key": "hayot_20261230_uysotish",
        "date": "2026-12-30", "slot": "1300",
        "palette": "peach",
        "hook": "Uyni tilxat bilan\nolsa bo‘ladimi?",
        "topic": "UY OLDI-SOTDI",
        "law": "Fuqarolik kodeksi, 480, 488-moddalar",
        "law_short": "FK 480, 488-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Uyni tilxat yozib, qo‘lma-qo‘l pul berib sotib olsa bo‘ladimi?",
             "sub": "Uyni tilxat yozib, qo‘lma-qo‘l pul berib sotib olsa bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Fuqarolik kodeksining to‘rt yuz sakson sakkizinchi moddasiga ko‘ra, uy yoki kvartirani sotish shartnomasi notarial tasdiqlanishi va davlat ro‘yxatidan o‘tkazilishi shart.",
             "sub": "Men Qonun sharhiman. Fuqarolik kodeksining 488-moddasiga ko‘ra, uy yoki kvartirani sotish shartnomasi notarial tasdiqlanishi va davlat ro‘yxatidan o‘tkazilishi shart.",
             "card": {"pill": "FK · 488-modda", "steps": ["Notarial tasdiq", "Davlat ro‘yxati"]}},
            {"who": "qiz",
             "tts": "Faqat tilxat bilan qolsa-chi?",
             "sub": "Faqat tilxat bilan qolsa-chi?"},
            {"who": "yigit",
             "tts": "To‘rt yuz sakseninchi moddaga ko‘ra, shartnoma shakliga rioya qilinmasa, u haqiqiy emas. Pul berishdan oldin notariusga boring va uy hujjatlarini tekshiring.",
             "sub": "480-moddaga ko‘ra, shartnoma shakliga rioya qilinmasa, u haqiqiy emas. Pul berishdan oldin notariusga boring va uy hujjatlarini tekshiring.",
             "card": {"pill": "FK · 480-modda", "big": "Haqiqiy emas", "note": "shakliga rioya qilinmagan shartnoma"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va uy olmoqchi bo‘lganlarga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va uy olmoqchi bo‘lganlarga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Uyni tilxat yozib, qo‘lma-qo‘l pul berib sotib olsa bo‘ladimi? 🏠\n\n"
            "Uy yoki kvartirani sotish shartnomasi notarial tasdiqlanishi va davlat ro‘yxatidan o‘tkazilishi shart.\n"
            "✅ Ko‘chmas mulkni sotish shartnomasi shakliga rioya qilinmasa, u haqiqiy emas.\n"
            "✅ Pul berishdan oldin notariusga boring va uy hujjatlarini tekshiring.\n\n"
            + SRC.format(law="Fuqarolik kodeksi, 480, 488-moddalar") + "\n\n"
            "Tanishlaringiz orasida tilxat bilan uy olganlar bormi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #uyjoy #notarius #mulk"
        ),
    },
    {
        "key": "hayot_20261230_alkogol",
        "date": "2026-12-30", "slot": "2100",
        "palette": "sky",
        "hook": "Ko‘chada ichsangiz —\njarima?",
        "topic": "ALKOGOL",
        "law": "MJtK, 187-modda",
        "law_short": "MJtK 187-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Yangi yil kechasi ko‘chada yoki parkda ichimlik ichsangiz, jarima bormi?",
             "sub": "Yangi yil kechasi ko‘chada yoki parkda ichimlik ichsangiz, jarima bormi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz sakson yettinchi moddasiga ko‘ra, ko‘cha, park yoki jamoat transportida ichganlik uchun yarim bazaviy miqdorda jarima.",
             "sub": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining 187-moddasiga ko‘ra, ko‘cha, park yoki jamoat transportida ichganlik uchun 0,5 BHM jarima.",
             "card": {"pill": "MJtK · 187-modda", "rows": [["Birinchi marta", "0,5 BHM"], ["Takroran", "0,5–2 BHM"]], "note": "takroran — yoki 15 sutkagacha qamoq"}},
            {"who": "qiz",
             "tts": "To‘y yoki restoranda-chi?",
             "sub": "To‘y yoki restoranda-chi?"},
            {"who": "yigit",
             "tts": "To‘y, marosim joylari va ruxsati bor kafelar bundan mustasno. Bir yil ichida takrorlansa, o‘n besh sutkagacha qamoq ham mumkin. Bayramni uyda nishonlang.",
             "sub": "To‘y, marosim joylari va ruxsati bor kafelar bundan mustasno. Bir yil ichida takrorlansa, 15 sutkagacha qamoq ham mumkin. Bayramni uyda nishonlang.",
             "card": {"pill": "Bir yil ichida takror", "big": "15 sutka", "note": "gacha qamoq yoki 2 BHMgacha jarima"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Yangi yil kechasi ko‘chada yoki parkda ichimlik ichsangiz, jarima bormi? 🎆\n\n"
            "Ko‘cha, park, stadion, jamoat transporti kabi jamoat joylarida alkogol mahsulotini iste’mol qilish uchun BHMning yarmi miqdorida jarima solinadi.\n"
            "✅ To‘y, marosim joylari hamda ruxsati bor kafe va restoranlar bundan mustasno.\n"
            "✅ Bir yil ichida takrorlansa — BHMning yarmidan 2 baravarigacha jarima yoki 15 sutkagacha ma’muriy qamoq.\n"
            "✅ Bayramni xavfsiz, uyda nishonlang.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik toʻgʻrisidagi kodeks, 187-modda") + "\n\n"
            "Yangi yilni qayerda kutib olasiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #yangiyil #jarima #mjtk"
        ),
    },
    {
        "key": "hayot_20261231_kasallik",
        "date": "2026-12-31", "slot": "0800",
        "palette": "teal",
        "hook": "Kasal paytingizda\nbo‘shatisha oladimi?",
        "topic": "KASALLIK",
        "law": "Mehnat kodeksi, 163, 174-moddalar",
        "law_short": "MK 163, 174-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Kasal bo‘lib, kasallik varaqasida yotibman. Shu paytda ish beruvchi meni ishdan bo‘shatishi mumkinmi?",
             "sub": "Kasal bo‘lib, kasallik varaqasida yotibman. Shu paytda ish beruvchi meni ishdan bo‘shatishi mumkinmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining bir yuz oltmish uchinchi moddasiga ko‘ra, kasallik va ta’til davrida ish beruvchi tashabbusi bilan bo‘shatish taqiqlanadi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksining 163-moddasiga ko‘ra, kasallik va ta’til davrida ish beruvchi tashabbusi bilan bo‘shatish taqiqlanadi.",
             "card": {"pill": "Mehnat kodeksi · 163-modda", "steps": ["Kasallik davri", "Ta’til davri", "Bo‘shatish taqiqlanadi"]}},
            {"who": "qiz",
             "tts": "Istisno bormi?",
             "sub": "Istisno bormi?"},
            {"who": "yigit",
             "tts": "Faqat tashkilot tugatilsa. Baribir bo‘shatishsa, bir yuz yetmish to‘rtinchi moddaga ko‘ra shikoyat qiling yoki sudga boring. Kasallik varaqasi nusxasini saqlang.",
             "sub": "Faqat tashkilot tugatilsa. Baribir bo‘shatishsa, 174-moddaga ko‘ra shikoyat qiling yoki sudga boring. Kasallik varaqasi nusxasini saqlang.",
             "card": {"pill": "Mehnat kodeksi · 174-modda", "big": "Sudga", "note": "qonuniyligini ish beruvchi isbotlaydi"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va hamkasblaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Kasallik varaqasida yotganingizda ishdan bo‘shatishlari mumkinmi? 🤒\n\n"
            "Vaqtincha mehnatga qobiliyatsizlik (kasallik) va ta’til davrida ish beruvchi tashabbusi bilan mehnat shartnomasini bekor qilish taqiqlanadi.\n"
            "✅ Istisno — tashkilot tugatilishi munosabati bilan bekor qilish.\n"
            "✅ Baribir bo‘shatishsa — ish beruvchiga yoki sudga shikoyat qilishingiz mumkin; bo‘shatish qonuniyligini ish beruvchi isbotlaydi.\n"
            "✅ Kasallik varaqasi va buyruq nusxasini saqlang.\n\n"
            + SRC.format(law="Mehnat kodeksi, 163, 174-moddalar") + "\n\n"
            "Sizda yoki tanishlaringizda shunday holat bo‘lganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnathuquqi #xodim #kasallikvaraqasi"
        ),
    },
    {
        "key": "hayot_20261231_xatopul",
        "date": "2026-12-31", "slot": "1300",
        "palette": "lavender",
        "hook": "Kartangizga xato\npul tushdimi?",
        "topic": "XATO PUL",
        "law": "Fuqarolik kodeksi, 1023, 1028-moddalar",
        "law_short": "FK 1023, 1028-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Kartamga notanish odamdan xato pul tushib qoldi. Endi u pul meniki bo‘ladimi?",
             "sub": "Kartamga notanish odamdan xato pul tushib qoldi. Endi u pul meniki bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Fuqarolik kodeksining bir ming yigirma uchinchi moddasiga ko‘ra, asossiz olingan mol-mulk, shu jumladan pul, egasiga qaytarilishi shart.",
             "sub": "Men Qonun sharhiman. Fuqarolik kodeksining 1023-moddasiga ko‘ra, asossiz olingan mol-mulk, shu jumladan pul, egasiga qaytarilishi shart.",
             "card": {"pill": "FK · 1023-modda", "steps": ["Asos yo‘q", "Pul sizniki emas", "Egasiga qaytariladi"]}},
            {"who": "qiz",
             "tts": "Ishlatib qo‘ysam-chi?",
             "sub": "Ishlatib qo‘ysam-chi?"},
            {"who": "yigit",
             "tts": "Bir ming yigirma sakkizinchi moddaga ko‘ra, xatoni bilgan yoki bilishingiz kerak bo‘lgan paytdan foiz ham hisoblanadi. Pulni ishlatmang, bankka murojaat qiling.",
             "sub": "1028-moddaga ko‘ra, xatoni bilgan yoki bilishingiz kerak bo‘lgan paytdan foiz ham hisoblanadi. Pulni ishlatmang, bankka murojaat qiling.",
             "card": {"pill": "FK · 1028-modda", "big": "+ foiz", "note": "xatoni bilgan paytdan boshlab"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Kartangizga notanish odamdan xato pul tushdimi? 💳\n\n"
            "Qonun yoki bitimga asoslanmagan holda olingan mol-mulk, shu jumladan pul, egasiga qaytarilishi shart.\n"
            "✅ Asossiz olingan pulga uni asossiz ekanini bilgan yoki bilishi lozim bo‘lgan vaqtdan foiz hisoblanadi.\n"
            "✅ Pulni ishlatmang — bankka murojaat qilib, qaytarish yo‘lini aniqlang.\n\n"
            + SRC.format(law="Fuqarolik kodeksi, 1023, 1028-moddalar") + "\n\n"
            "Sizga ham xato pul tushganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #karta #pul #fuqarolikhuquqi"
        ),
    },
    {
        "key": "hayot_20261231_daraxt",
        "date": "2026-12-31", "slot": "2100",
        "palette": "mint",
        "hook": "Daraxt kessangiz —\njarima bormi?",
        "topic": "DARAXT",
        "law": "MJtK, 79-modda",
        "law_short": "MJtK 79-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Ko‘cha bo‘yidagi daraxt xalaqit beryapti. O‘zim kesib tashlasam, jarima bormi?",
             "sub": "Ko‘cha bo‘yidagi daraxt xalaqit beryapti. O‘zim kesib tashlasam, jarima bormi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining yetmish to‘qqizinchi moddasiga ko‘ra, daraxtni qonunga xilof kesgan fuqaroga yigirma beshdan ellik bazaviy miqdorgacha jarima.",
             "sub": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining 79-moddasiga ko‘ra, daraxtni qonunga xilof kesgan fuqaroga 25 dan 50 BHMgacha jarima.",
             "card": {"pill": "MJtK · 79-modda", "rows": [["Fuqaro", "25–50 BHM"], ["Mansabdor", "50–75 BHM"]]}},
            {"who": "qiz",
             "tts": "Takrorlansa-chi?",
             "sub": "Takrorlansa-chi?"},
            {"who": "yigit",
             "tts": "Bir yil ichida takrorlansa, ellikdan yetmish besh bazaviy miqdorgacha jarima va asbob musodara qilinadi. Daraxt xavfli bo‘lsa, o‘zingiz kesmang, hokimlikka murojaat qiling.",
             "sub": "Bir yil ichida takrorlansa, 50 dan 75 BHMgacha jarima va asbob musodara qilinadi. Daraxt xavfli bo‘lsa, o‘zingiz kesmang, hokimlikka murojaat qiling.",
             "card": {"pill": "Bir yil ichida takror", "big": "50–75 BHM", "note": "fuqarolar uchun, musodara bilan"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va qo‘shnilaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Ko‘chadagi daraxtni o‘zboshimchalik bilan kessangiz, jarima bormi? 🌳\n\n"
            "Daraxt va butalarni qonunga xilof ravishda kesish, shikastlantirish yoki yo‘q qilish uchun fuqarolarga BHMning 25 baravaridan 50 baravarigacha jarima solinadi.\n"
            "✅ Bir yil ichida takrorlansa — fuqarolarga 50 baravaridan 75 baravarigacha jarima, huquqbuzarlik quroli musodara qilinadi.\n"
            "✅ Daraxt xavf tug‘dirsa, o‘zingiz kesmang — hokimlikka murojaat qiling.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik toʻgʻrisidagi kodeks, 79-modda") + "\n\n"
            "Mahallangizda daraxtlar asraladimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #daraxt #ekologiya #jarima"
        ),
    },
    {
        "key": "hayot_20270101_osmir",
        "date": "2027-01-01", "slot": "0800",
        "palette": "teal",
        "hook": "O‘smir ta’tilda\nishlasa bo‘ladimi?",
        "topic": "O‘SMIR ISHI",
        "law": "Mehnat kodeksi, 118, 415-moddalar",
        "law_short": "MK 118, 415-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "O‘g‘lim o‘n besh yoshda, qishki ta’tilda ishlamoqchi. Bunga ruxsat bormi?",
             "sub": "O‘g‘lim 15 yoshda, qishki ta’tilda ishlamoqchi. Bunga ruxsat bormi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Mehnat kodeksining bir yuz o‘n sakkizinchi moddasiga ko‘ra, ishga o‘n olti yoshdan olinadi. O‘n besh yoshli o‘quvchi esa ota-ona yozma roziligi bilan bo‘sh vaqtida yengil ishda ishlay oladi.",
             "sub": "Men Qonun sharhiman. Mehnat kodeksining 118-moddasiga ko‘ra, ishga 16 yoshdan olinadi. 15 yoshli o‘quvchi esa ota-ona yozma roziligi bilan bo‘sh vaqtida yengil ishda ishlay oladi.",
             "card": {"pill": "Mehnat kodeksi · 118-modda", "rows": [["Umumiy", "16 yosh"], ["O‘quvchi", "15 yosh"]], "note": "15 yoshda — ota-ona yozma roziligi"}},
            {"who": "qiz",
             "tts": "Necha soat ishlashi mumkin?",
             "sub": "Necha soat ishlashi mumkin?"},
            {"who": "yigit",
             "tts": "To‘rt yuz o‘n beshinchi moddaga ko‘ra, o‘n olti yoshgacha haftasiga yigirma to‘rt soatdan oshmaydi. Roziligini yozma rasmiylashtiring.",
             "sub": "415-moddaga ko‘ra, 16 yoshgacha haftasiga 24 soatdan oshmaydi. Roziligini yozma rasmiylashtiring.",
             "card": {"pill": "MK · 415-modda", "rows": [["15–16 yosh", "24 soat"], ["16–18 yosh", "36 soat"]], "note": "haftasiga ko‘pi bilan"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va ota-onalarga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va ota-onalarga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "O‘smir farzandingiz ta’tilda ishlasa bo‘ladimi? 👦\n\n"
            "Ishga qabul qilish umumiy qoidaga ko‘ra 16 yoshdan yo‘l qo‘yiladi.\n"
            "✅ 15 yoshli o‘quvchilar o‘qishdan bo‘sh vaqtida, sog‘lig‘iga zarar yetkazmaydigan yengil ishda ota-ona (yoki o‘rnini bosuvchi shaxs)ning yozma roziligi bilan ishlashi mumkin.\n"
            "✅ Ish vaqti: 15–16 yoshda haftasiga 24 soatdan, 16–18 yoshda 36 soatdan oshmaydi.\n"
            "✅ 18 yoshgacha bo‘lganlarni tungi va ish vaqtidan tashqari ishlarga jalb qilish mumkin emas (417-modda).\n\n"
            + SRC.format(law="Mehnat kodeksi, 118, 415, 417-moddalar") + "\n\n"
            "Siz necha yoshda birinchi marta ishlagansiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mehnathuquqi #osmir #tatil"
        ),
    },
    {
        "key": "hayot_20270101_chek",
        "date": "2027-01-01", "slot": "1300",
        "palette": "peach",
        "hook": "Do‘kon chek\nbermadimi?",
        "topic": "CHEK",
        "law": "Isteʼmolchilar huquqlari qonuni, 6, 10-moddalar",
        "law_short": "Qonun 6, 10-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Do‘kondan narsa oldim, sotuvchi chek bermadi. U chek berishga majburmi?",
             "sub": "Do‘kondan narsa oldim, sotuvchi chek bermadi. U chek berishga majburmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Iste’molchilar huquqlarini himoya qilish qonunining o‘ninchi moddasiga ko‘ra, xaridorga kassa yoki tovar cheki beriladi. Cheksiz sotish taqiqlanadi.",
             "sub": "Men Qonun sharhiman. Iste’molchilar huquqlarini himoya qilish qonunining 10-moddasiga ko‘ra, xaridorga kassa yoki tovar cheki beriladi. Cheksiz sotish taqiqlanadi.",
             "card": {"pill": "Qonun · 10-modda", "steps": ["Xarid qildingiz", "Chek beriladi", "Cheksiz sotish taqiqlanadi"]}},
            {"who": "qiz",
             "tts": "Narx haqida-chi?",
             "sub": "Narx haqida-chi?"},
            {"who": "yigit",
             "tts": "Oltinchi moddaga ko‘ra, sotuvchi narx va yaroqlilik muddati haqida to‘g‘ri, tushunarli ma’lumot berishi shart. Chekni talab qiling va saqlang, u xaridingizni tasdiqlaydi.",
             "sub": "6-moddaga ko‘ra, sotuvchi narx va yaroqlilik muddati haqida to‘g‘ri, tushunarli ma’lumot berishi shart. Chekni talab qiling va saqlang, u xaridingizni tasdiqlaydi.",
             "card": {"pill": "Qonun · 6-modda", "big": "Narx + muddat", "note": "to‘g‘ri va tushunarli ma’lumot"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Do‘kon sizga chek bermadimi? 🧾\n\n"
            "Oldi-sotdi amalga oshirilganda iste’molchiga kassa yoki tovar cheki beriladi; tovarni cheksiz sotish taqiqlanadi.\n"
            "✅ Sotuvchi tovarning narxi, yaroqlilik muddati va boshqa zarur ma’lumotlarni to‘g‘ri va tushunarli qilib berishi shart.\n"
            "✅ Chekni talab qiling va saqlang — u xaridingizni tasdiqlaydi.\n\n"
            + SRC.format(law="«Isteʼmolchilarning huquqlarini himoya qilish toʻgʻrisida»gi Qonun, 6, 10-moddalar") + "\n\n"
            "Siz chekni har doim olasizmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #istemolchi #chek #dokon"
        ),
    },
    {
        "key": "hayot_20270101_mayda",
        "date": "2027-01-01", "slot": "2100",
        "palette": "sky",
        "hook": "Arzon narsa —\njazosizmi?",
        "topic": "TALON-TOROJ",
        "law": "MJtK, 61-modda",
        "law_short": "MJtK 61-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Bir yigit do‘kondan arzon narsani yashirib chiqibdi. Arzon bo‘lsa, jazo yo‘qmi?",
             "sub": "Bir yigit do‘kondan arzon narsani yashirib chiqibdi. Arzon bo‘lsa, jazo yo‘qmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining oltmish birinchi moddasiga ko‘ra, korxona yoki tashkilot mulkini oz miqdorda talon-toroj qilganga birdan besh bazaviy miqdorgacha jarima.",
             "sub": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining 61-moddasiga ko‘ra, korxona yoki tashkilot mulkini oz miqdorda talon-toroj qilganga 1 dan 5 BHMgacha jarima.",
             "card": {"pill": "MJtK · 61-modda", "rows": [["Birinchi", "1–5 BHM"], ["Takror", "5–10 BHM"]], "note": "takror — bir yil ichida"}},
            {"who": "qiz",
             "tts": "Oz miqdor qancha?",
             "sub": "Oz miqdor qancha?"},
            {"who": "yigit",
             "tts": "O‘ttiz bazaviy miqdordan oshmagan mulk. Bir yil ichida takrorlansa, beshdan o‘n bazaviy miqdorgacha jarima. Guvoh bo‘lsangiz, do‘kon xodimiga xabar bering.",
             "sub": "30 BHMdan oshmagan mulk. Bir yil ichida takrorlansa, 5 dan 10 BHMgacha jarima. Guvoh bo‘lsangiz, do‘kon xodimiga xabar bering.",
             "card": {"pill": "Oz miqdor", "big": "≤ 30 BHM", "note": "o‘g‘irlangan mulk qiymati"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Do‘kondan arzon narsa olib chiqilsa — jazosizmi? 🛒\n\n"
            "Korxona, muassasa yoki tashkilot mulkini oz miqdorda talon-toroj qilish uchun BHMning 1 baravaridan 5 baravarigacha jarima solinadi.\n"
            "✅ Oz miqdor — o‘g‘irlangan mulk qiymati BHMning 30 baravaridan oshmasa.\n"
            "✅ Jazodan keyin bir yil ichida takrorlansa — BHMning 5 baravaridan 10 baravarigacha jarima.\n"
            "✅ Guvoh bo‘lsangiz, do‘kon xodimiga yoki ichki ishlar organiga xabar bering.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik toʻgʻrisidagi kodeks, 61-modda") + "\n\n"
            "Sizningcha, bunday holatlarga qanday qarash kerak? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mjtk #jarima #dokon"
        ),
    },
    {
        "key": "hayot_20270102_huquqdan",
        "date": "2027-01-02", "slot": "0800",
        "palette": "lavender",
        "hook": "Huquqdan mahrum\nqilsa bo‘ladimi?",
        "topic": "OTA-ONALIK HUQUQI",
        "law": "Oila kodeksi, 79, 80, 81-moddalar",
        "law_short": "OK 79, 80, 81-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Bolasiga umuman qaramaydigan otani ota-onalik huquqidan mahrum qilsa bo‘ladimi?",
             "sub": "Bolasiga umuman qaramaydigan otani ota-onalik huquqidan mahrum qilsa bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Oila kodeksining yetmish to‘qqizinchi moddasiga ko‘ra, ota-ona burchidan bo‘yin tovlasa, bolaga shafqatsiz munosabatda bo‘lsa yoki surunkali ichkilikboz bo‘lsa, huquqdan mahrum qilinishi mumkin.",
             "sub": "Men Qonun sharhiman. Oila kodeksining 79-moddasiga ko‘ra, ota-ona burchidan bo‘yin tovlasa, bolaga shafqatsiz munosabatda bo‘lsa yoki surunkali ichkilikboz bo‘lsa, huquqdan mahrum qilinishi mumkin.",
             "card": {"pill": "Oila kodeksi · 79-modda", "steps": ["Burchdan bo‘yin tovlash", "Shafqatsiz munosabat", "Ichkilik, giyohvandlik"]}},
            {"who": "qiz",
             "tts": "Unda aliment to‘lamay qo‘yadimi?",
             "sub": "Unda aliment to‘lamay qo‘yadimi?"},
            {"who": "yigit",
             "tts": "Yo‘q. Sakson birinchi moddaga ko‘ra, bolani ta’minlash majburiyati saqlanadi. Da’voni ota-onadan biri, prokuror yoki vasiylik organi sudga beradi.",
             "sub": "Yo‘q. 81-moddaga ko‘ra, bolani ta’minlash majburiyati saqlanadi. Da’voni ota-onadan biri, prokuror yoki vasiylik organi sudga beradi.",
             "card": {"pill": "OK · 80, 81-moddalar", "big": "Aliment saqlanadi", "note": "huquqdan mahrum qilish — faqat sud orqali"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va yaqinlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Bolasiga qaramaydigan ota yoki onani ota-onalik huquqidan mahrum qilsa bo‘ladimi? 👨‍👧\n\n"
            "Ota-ona (ulardan biri) burchini bajarishdan, shu jumladan aliment to‘lashdan bo‘yin tovlasa, huquqlarini suiiste’mol qilsa, bolaga shafqatsiz munosabatda bo‘lsa yoki surunkali alkogolizm yoxud giyohvandlikka chalingan bo‘lsa, huquqdan mahrum qilinishi mumkin.\n"
            "✅ Bu faqat sud tartibida hal qilinadi; da’voni ota-onadan biri, prokuror, vasiylik va homiylik organi kabi tashkilotlar beradi.\n"
            "✅ Huquqdan mahrum qilish bolani ta’minlash majburiyatidan ozod qilmaydi — sud aliment masalasini ham hal qiladi.\n\n"
            + SRC.format(law="Oila kodeksi, 79, 80, 81-moddalar") + "\n\n"
            "Sizningcha, bu qoida bolalarni yetarlicha himoya qiladimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #otaona #bolahuquqi"
        ),
    },
    {
        "key": "hayot_20270102_kartanarx",
        "date": "2027-01-02", "slot": "1300",
        "palette": "mint",
        "hook": "Kartaga to‘lasangiz\nqimmatmi?",
        "topic": "KARTA NARXI",
        "law": "MJtK, 164-modda",
        "law_short": "MJtK 164-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Kartaga to‘lasam qimmat, naqdga arzon deyishdi. Mumkinmi?",
             "sub": "Kartaga to‘lasam qimmat, naqdga arzon deyishdi. Mumkinmi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining bir yuz oltmish to‘rtinchi moddasiga ko‘ra, to‘lov naqd yoki kartaligiga qarab narxni sun’iy oshirish yoki tushirish uchun o‘ttiz bazaviy miqdorda jarima solinadi.",
             "sub": "Men Qonun sharhiman. Ma’muriy javobgarlik kodeksining 164-moddasiga ko‘ra, to‘lov naqd yoki kartaligiga qarab narxni sun’iy oshirish yoki tushirish uchun 30 BHM jarima solinadi.",
             "card": {"pill": "MJtK · 164-modda", "big": "30 BHM", "note": "to‘lov turiga qarab narxni o‘zgartirish"}},
            {"who": "qiz",
             "tts": "Xaridor nima qilsin?",
             "sub": "Xaridor nima qilsin?"},
            {"who": "yigit",
             "tts": "Chek va narx yorlig‘ini suratga olib, shikoyat qiling. Savdo qoidalarini buzgan fuqaroga o‘n, mansabdor shaxsga yigirma bazaviy miqdorda jarima solinadi.",
             "sub": "Chek va narx yorlig‘ini suratga olib, shikoyat qiling. Savdo qoidalarini buzgan fuqaroga 10, mansabdor shaxsga 20 BHM jarima solinadi.",
             "card": {"pill": "MJtK · 164-modda, 1-qism", "rows": [["Fuqaro", "10 BHM"], ["Mansabdor", "20 BHM"]], "note": "savdo qoidalarini buzish"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Kartaga to‘lasangiz narx qimmatroq bo‘ladimi? 💳\n\n"
            "To‘lov naqd pulda yoki bank kartasi orqali amalga oshirilishiga qarab tovar yoki xizmat narxini sun’iy oshirish yoxud pasaytirish uchun BHMning 30 baravari miqdorida jarima solinadi.\n"
            "✅ Savdo yoki xizmat ko‘rsatish qoidalarini buzish uchun fuqarolarga BHMning 10, mansabdor shaxslarga 20 baravari miqdorida jarima nazarda tutilgan.\n"
            "✅ Narx yorlig‘i va chekni suratga olib, vakolatli organga shikoyat qiling.\n\n"
            + SRC.format(law="Maʼmuriy javobgarlik toʻgʻrisidagi kodeks, 164-modda") + "\n\n"
            "Sizga ham kartaga to‘lasangiz qimmat deyishganmi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #mjtk #istemolchi #karta"
        ),
    },
    {
        "key": "hayot_20270102_pora",
        "date": "2027-01-02", "slot": "2100",
        "palette": "teal",
        "hook": "Pora so‘rashsa,\nnima qilasiz?",
        "topic": "PORA",
        "law": "Jinoyat kodeksi, 211-modda",
        "law_short": "JK 211-modda",
        "lines": [
            {"who": "qiz",
             "tts": "Idorada ishimni tez bitirish uchun pul so‘rashdi. Bersam, menga ham jazo bormi?",
             "sub": "Idorada ishimni tez bitirish uchun pul so‘rashdi. Bersam, menga ham jazo bormi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Jinoyat kodeksining ikki yuz o‘n birinchi moddasiga ko‘ra, pora bergan ham javob beradi: ellikdan yuz bazaviy miqdorgacha jarima yoki besh yilgacha ozodlikdan mahrum qilish.",
             "sub": "Men Qonun sharhiman. Jinoyat kodeksining 211-moddasiga ko‘ra, pora bergan ham javob beradi: 50 dan 100 BHMgacha jarima yoki 5 yilgacha ozodlikdan mahrum qilish.",
             "card": {"pill": "Jinoyat kodeksi · 211-modda", "rows": [["Jarima", "50–100 BHM"], ["Qamoq", "5 yilgacha"]], "note": "yoki ozodlikni cheklash"}},
            {"who": "qiz",
             "tts": "Majburlab so‘rashgan bo‘lsa-chi?",
             "sub": "Majburlab so‘rashgan bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Izohga ko‘ra, tovlamachilik qilingan bo‘lsa va siz o‘ttiz kun ichida o‘zingiz xabar berib, pushaymon bo‘lib, jinoyatni ochishga yordam bersangiz, javobgarlikdan ozod qilinasiz.",
             "sub": "Izohga ko‘ra, tovlamachilik qilingan bo‘lsa va siz 30 kun ichida o‘zingiz xabar berib, pushaymon bo‘lib, jinoyatni ochishga yordam bersangiz, javobgarlikdan ozod qilinasiz.",
             "card": {"pill": "JK 211-modda · izoh", "steps": ["Tovlamachilik qilindi", "30 kun ichida xabar", "Yordam bersangiz — ozod"]}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va tanishlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va tanishlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Sizdan pora so‘rashsa, nima qilasiz? 🚫\n\n"
            "Pora bergan shaxs ham javobgar: BHMning 50 baravaridan 100 baravarigacha jarima, 2 yildan 5 yilgacha ozodlikni cheklash yoki 5 yilgacha ozodlikdan mahrum qilish.\n"
            "✅ Agar pora so‘rab tovlamachilik qilingan bo‘lsa va shaxs 30 sutka ichida ixtiyoriy ravishda xabar bersa, chin ko‘ngildan pushaymon bo‘lib, jinoyatni ochishga faol yordam bersa — javobgarlikdan ozod qilinadi.\n"
            "✅ Pora bermang — darhol huquqni muhofaza qiluvchi organlarga xabar bering.\n\n"
            + SRC.format(law="Jinoyat kodeksi, 211-modda") + "\n\n"
            "Sizningcha, poraxo‘rlikka qarshi eng samarali yo‘l qaysi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #jinoyatkodeksi #pora #korrupsiya"
        ),
    },
    {
        "key": "hayot_20270105_aliment",
        "date": "2027-01-05", "slot": "0800",
        "palette": "peach",
        "hook": "Bolaga qancha\naliment?",
        "topic": "ALIMENT",
        "law": "Oila kodeksi, 99, 136-moddalar",
        "law_short": "OK 99, 136-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ajrashgandan keyin bolaga qancha aliment to‘lanadi?",
             "sub": "Ajrashgandan keyin bolaga qancha aliment to‘lanadi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Oila kodeksining to‘qson to‘qqizinchi moddasiga ko‘ra, kelishuv bo‘lmasa, sud daromaddan bir bola uchun to‘rtdan bir, ikki bola uchun uchdan bir, uch va undan ortiq bola uchun yarmini undiradi.",
             "sub": "Men Qonun sharhiman. Oila kodeksining 99-moddasiga ko‘ra, kelishuv bo‘lmasa, sud daromaddan bir bola uchun 1/4, ikki bola uchun 1/3, uch va undan ortiq bola uchun 1/2 qismini undiradi.",
             "card": {"pill": "Oila kodeksi · 99-modda", "rows": [["1 bola", "1/4"], ["2 bola", "1/3"], ["3+ bola", "1/2"]], "note": "oylik ish haqi va boshqa daromaddan"}},
            {"who": "qiz",
             "tts": "Daromadi kam bo‘lsa-chi?",
             "sub": "Daromadi kam bo‘lsa-chi?"},
            {"who": "yigit",
             "tts": "Bir bola uchun eng kam ish haqining yigirma olti yarim foizidan kam bo‘lmaydi. O‘tgan davr uchun esa ko‘pi bilan uch yillik aliment undiriladi, shuning uchun sudga kechiktirmay ariza bering.",
             "sub": "Bir bola uchun eng kam ish haqining 26,5 foizidan kam bo‘lmaydi. O‘tgan davr uchun esa ko‘pi bilan 3 yillik aliment undiriladi, shuning uchun sudga kechiktirmay ariza bering.",
             "card": {"pill": "OK · 99, 136-moddalar", "big": "26,5%", "note": "EKIH dan kam emas · o‘tgan davr — 3 yilgacha"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va kerakli odamga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va kerakli odamga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Ajrashgandan keyin bolaga qancha aliment to‘lanadi? 👶\n\n"
            "Ota-ona o‘rtasida kelishuv bo‘lmasa, sud ish haqi va boshqa daromaddan har oy undiradi: bir bola uchun — 1/4, ikki bola uchun — 1/3, uch va undan ortiq bola uchun — 1/2 qismi.\n"
            "✅ Bir bola uchun aliment eng kam ish haqining 26,5 foizidan kam bo‘lmasligi kerak.\n"
            "✅ O‘tgan davr uchun aliment, undirish choralari ko‘rilgan bo‘lsa, sudga murojaat qilingan kundan oldingi 3 yil doirasida undiriladi — arizani kechiktirmang.\n\n"
            + SRC.format(law="Oila kodeksi, 99, 136-moddalar") + "\n\n"
            "Sizningcha, aliment miqdori bolaga yetarlimi? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #oilakodeksi #aliment #bolahuquqi"
        ),
    },
    {
        "key": "hayot_20270105_topilma",
        "date": "2027-01-05", "slot": "2000",
        "palette": "sky",
        "hook": "Topgan narsa\nsizniki bo‘ladimi?",
        "topic": "TOPILMA",
        "law": "Fuqarolik kodeksi, 192, 193, 194-moddalar",
        "law_short": "FK 192, 193, 194-moddalar",
        "lines": [
            {"who": "qiz",
             "tts": "Ko‘chadan telefon topib oldim. Endi u meniki bo‘ladimi?",
             "sub": "Ko‘chadan telefon topib oldim. Endi u meniki bo‘ladimi?"},
            {"who": "yigit",
             "tts": "Men Qonun sharhiman. Fuqarolik kodeksining bir yuz to‘qson ikkinchi moddasiga ko‘ra, topilmani darhol egasiga qaytarish shart. Egasi noma’lum bo‘lsa, ichki ishlar organiga yoki mahallaga xabar bering.",
             "sub": "Men Qonun sharhiman. Fuqarolik kodeksining 192-moddasiga ko‘ra, topilmani darhol egasiga qaytarish shart. Egasi noma’lum bo‘lsa, ichki ishlar organiga yoki mahallaga xabar bering.",
             "card": {"pill": "Fuqarolik kodeksi · 192-modda", "steps": ["Egasiga qaytaring", "Noma’lum bo‘lsa — IIO", "Yoki mahallaga xabar"]}},
            {"who": "qiz",
             "tts": "Egasi chiqmasa-chi?",
             "sub": "Egasi chiqmasa-chi?"},
            {"who": "yigit",
             "tts": "Xabar berganingizdan keyin olti oyda egasi topilmasa, ashyo sizniki bo‘ladi. Egasi topilsa, qiymatining yigirma foizigacha mukofot so‘rashingiz mumkin. Yashirgan kishiga mukofot yo‘q.",
             "sub": "Xabar berganingizdan keyin 6 oyda egasi topilmasa, ashyo sizniki bo‘ladi. Egasi topilsa, qiymatining 20 foizigacha mukofot so‘rashingiz mumkin. Yashirgan kishiga mukofot yo‘q.",
             "card": {"pill": "FK · 193, 194-moddalar", "rows": [["Muddat", "6 oy"], ["Mukofot", "20% gacha"]], "note": "yashirsangiz — mukofot yo‘q"}},
            {"who": "qiz",
             "tts": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "sub": "Saqlab qo‘ying va do‘stlaringizga yuboring. Men Qonun sharhiman.",
             "end": True},
        ],
        "caption": (
            "Ko‘chadan topgan narsangiz sizniki bo‘ladimi? 📱\n\n"
            "Topib olgan shaxs egasini darhol xabardor qilib, ashyoni qaytarishi shart. Egasi noma’lum bo‘lsa, ichki ishlar organiga, davlat organiga yoki mahallaga xabar beriladi.\n"
            "✅ Xabar berilgan kundan 6 oy ichida egasi aniqlanmasa, topilma topib olgan shaxsning mulkiga aylanadi.\n"
            "✅ Egasidan ashyo qiymatining 20 foizigacha mukofot va saqlash xarajatlarini talab qilish mumkin. Topilmani yashirgan yoki xabar bermagan kishiga mukofot berilmaydi.\n\n"
            + SRC.format(law="Fuqarolik kodeksi, 192, 193, 194-moddalar") + "\n\n"
            "Siz topib olgan narsani egasiga qaytarganmisiz? Izohda yozing 👇\n\n"
            "#qonunsharhi #huquq #xorazm #urganch #fuqarolikkodeksi #topilma #halollik"
        ),
    },
]
