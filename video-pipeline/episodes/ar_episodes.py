"""Arabic comparison channel - test batch (5 topics x 2 styles).
race items: (name, value[, sub])  sorted DESC (#1 first).
scale items: (name, size, kind, label) sorted ASC; kind in tower|person|rect|wide|circle|square.
"""
import math

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

THEMES = {
    "desert": dict(bg1="#2a1206", bg2="#0d0603", acc="#ffb02e", gold="#ffd84a", motif="rays",
                   pal=["#ff7a2e", "#ff4f6d", "#c94dff", "#4da6ff", "#2ee6c5", "#9be14d", "#ff9e7a"]),
    "pitch": dict(bg1="#06301a", bg2="#02110a", acc="#7dff6a", gold="#ffe14a", motif="grid",
                  pal=["#38d97a", "#2ec5ff", "#a66bff", "#ff6b9e", "#ffb347"]),
    "space": dict(bg1="#0b0a2e", bg2="#02020c", acc="#8f7dff", gold="#ffcf4a", motif="stars",
                  pal=["#ff8a4a", "#e8c07a", "#7fe3ff", "#3d7bff", "#3ad1a0", "#ffd27a", "#ff5a3d", "#b8b8c8"]),
    "savanna": dict(bg1="#2b1d05", bg2="#0e0902", acc="#ffd23f", gold="#ffe66b", motif="dots",
                    pal=["#ff6b35", "#f7c548", "#3ec1d3", "#ff3c7e", "#8bd450", "#b98cff", "#ff9f1c", "#5ad2ff"]),
    "map": dict(bg1="#052a2e", bg2="#01100f", acc="#2ee8d0", gold="#ffd447", motif="waves",
                pal=["#2ee8d0", "#3da9ff", "#a77bff", "#ff6fa5", "#ffb24a", "#7be36b", "#ff7a59", "#59e0ff"]),
    "night": dict(bg1="#1d0830", bg2="#08020f", acc="#ff4fd8", gold="#ffd84a", motif="grid",
                  pal=["#ff4fd8", "#7a5cff", "#38c8ff", "#3dffb2", "#ffd84a"]),
    "ocean": dict(bg1="#032447", bg2="#010a16", acc="#4fc3ff", gold="#ffd84a", motif="waves",
                  pal=["#ffb347", "#c08a5a", "#f2d16b", "#3fd4c4", "#4f8bff"]),
    "sunset": dict(bg1="#3a0d24", bg2="#0f030a", acc="#ff7a59", gold="#ffd84a", motif="rays",
                   pal=["#ff7a59", "#ffb347", "#ff4f8b", "#c56bff"]),
    "aurora": dict(bg1="#062b2b", bg2="#020c10", acc="#5cffb0", gold="#ffe04a", motif="stars",
                   pal=["#c0c0d0", "#3d8bff", "#ffb35c", "#ffcf4a"]),
    "sand": dict(bg1="#2e2208", bg2="#0f0b03", acc="#ffc94a", gold="#ffe066", motif="dots",
                 pal=["#ff6b6b", "#8a5cff", "#2ec5b6", "#ffc94a"]),
}

def theme(ep):
    t = dict(THEMES[ep["theme"]])
    for k in ("bg1", "bg2", "acc", "gold"):
        t[k] = hexc(t[k])
    t["pal"] = [hexc(p) for p in t["pal"]]
    t["seed"] = ep.get("seed", 1)
    return t

EPISODES = {
    # ------------------------------------------------------------ 1 towers
    "ar01_towers_race": dict(
        style="race", theme="desert", seed=1, bpm=112,
        title="أطول 7 أبراج في العالم", subtitle="الارتفاع بالمتر",
        cover=["أطول برج", "في العالم؟"],
        cta="أيّها زرت؟ اكتب في التعليقات",
        items=[("برج خليفة", 828, "دبي"), ("ميرديكا 118", 679, "كوالالمبور"), ("برج شنغهاي", 632, "شنغهاي"),
               ("أبراج البيت", 601, "مكة المكرمة"), ("برج بينغ آن", 599, "شنتشن"), ("برج لوتي", 555, "سيول"),
               ("برج الحرية", 541, "نيويورك")],
        gamma=2.0, step=2.0, layout="columns"),
    "ar02_towers_scale": dict(
        style="scale", theme="night", seed=2, bpm=118,
        title="كم إنساناً يساوي برج خليفة؟", subtitle="مقارنة الارتفاع",
        cover=["برج خليفة", "ضد الإنسان"],
        cta="هل صعدت برج خليفة؟",
        items=[("الإنسان", 1.75, "person", "1.75 م"), ("تمثال الحرية", 93, "rect", "93 م"),
               ("برج إيفل", 330, "tower", "330 م"), ("برج خليفة", 828, "tower", "828 م")],
        ratio="أطول {r} مرة من {prev}",
        answer="= 473 إنساناً فوق بعض!"),
    # ------------------------------------------------------------ 2 football
    "ar03_ballon_race": dict(
        style="race", theme="pitch", seed=3, bpm=120,
        title="الأكثر فوزاً بالكرة الذهبية", subtitle="حتى عام 2025",
        cover=["ميسي أم رونالدو؟", "من فاز أكثر؟"],
        cta="من الأفضل برأيك؟ اكتب في التعليقات",
        items=[("ليونيل ميسي", 8, "الأرجنتين"), ("كريستيانو رونالدو", 5, "البرتغال"), ("يوهان كرويف", 3, "هولندا"),
               ("ميشيل بلاتيني", 3, "فرنسا"), ("ماركو فان باستن", 3, "هولندا")],
        step=2.4, bar="tube"),
    "ar04_pitch_scale": dict(
        style="scale", theme="ocean", seed=4, bpm=122,
        title="كم ملعباً يساوي برج خليفة؟", subtitle="لو أوقفنا الملعب عمودياً",
        cover=["ملعب كرة قدم", "ضد برج خليفة"],
        cta="هل توقعت هذا الرقم؟",
        items=[("كرة القدم", 0.22, "circle", "22 سم"), ("اللاعب", 1.8, "person", "1.8 م"),
               ("ملعب كرة القدم", 105, "rect", "105 م"), ("برج خليفة", 828, "tower", "828 م")],
        ratio="أطول {r} مرة من {prev}",
        answer="= 8 ملاعب تقريباً!"),
    # ------------------------------------------------------------ 3 space
    "ar05_planets_race": dict(
        style="race", theme="space", seed=5, bpm=104,
        title="أكبر كواكب المجموعة الشمسية", subtitle="القطر بالكيلومتر",
        cover=["أين ترتيب", "الأرض؟"],
        cta="هل توقعت ترتيب الأرض؟",
        items=[("المشتري", 139820), ("زحل", 116460), ("أورانوس", 50724), ("نبتون", 49244),
               ("الأرض", 12742), ("الزهرة", 12104), ("المريخ", 6779), ("عطارد", 4879)],
        gamma=0.8, step=1.7, bar="tube", ball=True),
    "ar06_sun_scale": dict(
        style="scale", theme="sunset", seed=6, bpm=100,
        title="ما حجم الشمس الحقيقي؟", subtitle="مقارنة القطر",
        cover=["كم أرضاً", "تتسع في الشمس؟"],
        cta="هل كنت تعرف هذا؟",
        items=[("القمر", 3474, "circle", "3,474 كم"), ("الأرض", 12742, "circle", "12,742 كم"),
               ("المشتري", 139820, "circle", "139,820 كم"), ("الشمس", 1392700, "circle", "1,392,700 كم")],
        ratio="أكبر {r} مرة من {prev}",
        answer="تتسع لـ 1.3 مليون أرض!"),
    # ------------------------------------------------------------ 4 animals
    "ar07_speed_race": dict(
        style="race", theme="savanna", seed=7, bpm=126,
        title="أسرع الحيوانات في العالم", subtitle="السرعة كم/ساعة",
        cover=["الصقر أم الفهد؟", "من الأسرع؟"],
        cta="هل توقعت الصقر؟ اكتب في التعليقات",
        items=[("الصقر الشاهين", 389, "أثناء الانقضاض"), ("العقاب الذهبي", 320, "أثناء الانقضاض"),
               ("الفهد", 110), ("الظبي الأمريكي", 88), ("الأسد", 80), ("الحصان", 70), ("الجمل", 65),
               ("الإنسان", 45, "يوسين بولت")],
        gamma=0.7, step=1.7, bar="gem"),
    "ar08_animals_scale": dict(
        style="scale", theme="aurora", seed=8, bpm=110,
        title="ما أكبر حيوان على الأرض؟", subtitle="مقارنة الطول",
        cover=["أكبر حيوان", "في التاريخ؟"],
        cta="هل رأيت حوتاً من قبل؟",
        items=[("الإنسان", 1.75, "person", "1.75 م"), ("الجمل", 2.1, "rect", "2.1 م"),
               ("الزرافة", 5.5, "rect", "5.5 م"), ("القرش الحوتي", 12, "fish", "12 م"),
               ("الحوت الأزرق", 30, "fish", "30 م")],
        answer="أكبر حيوان عاش على الأرض!"),
    # ------------------------------------------------------------ 5 countries
    "ar09_arab_area_race": dict(
        style="race", theme="map", seed=9, bpm=116,
        title="أكبر الدول العربية مساحة", subtitle="بالكيلومتر المربع",
        cover=["أكبر دولة", "عربية؟"],
        cta="دولتك في المركز كم؟",
        items=[("الجزائر", 2381741), ("السعودية", 2149690), ("السودان", 1861484), ("ليبيا", 1759540),
               ("موريتانيا", 1030700), ("مصر", 1002450), ("الصومال", 637657), ("اليمن", 527968)],
        step=1.8, bar="box"),
    "ar10_gulf_scale": dict(
        style="scale", theme="sand", seed=10, bpm=114,
        title="كم بحريناً تتسع في السعودية؟", subtitle="مقارنة المساحة",
        cover=["البحرين", "ضد السعودية"],
        cta="من أي دولة تشاهد؟",
        items=[("البحرين", math.sqrt(786), "square", "786 كم²"), ("قطر", math.sqrt(11586), "square", "11,586 كم²"),
               ("الإمارات", math.sqrt(83600), "square", "83,600 كم²"),
               ("السعودية", math.sqrt(2149690), "square", "2,149,690 كم²")],
        answer="أكثر من 2,700 بحرين!"),
}
