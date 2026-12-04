"""The asterisms: the star patterns people know by a name of their own
that is not a constellation's, the Big Dipper, the Summer Triangle,
Orion's Belt. Each is its stars by Bayer or Flamsteed designation, placed
from the catalogue when first asked for, so `/` can find one and frame
it. They are offered under every tradition, as the planets and the
Messier objects are: the pattern is in the sky whatever figure is drawn
through it.
"""

import math

from linecast.sky.catalogue import star_names, star_vectors

# "stars" are designations, the constellation last. A star the catalogue
# gives a superscript (α¹ Cen) is matched by the bare letter, the
# brighter of the pair. "names" are the display languages' own where a
# language has one; "aliases" are other names in English, or names in
# wide use elsewhere. A name is one the language's own sources use: the
# title of its Wikipedia's article on the asterism, or the name that
# Wikipedia gives it in the article on the asterisms or on the
# constellation it lies in. The comment above a "names" gives the source
# of each name added since November 2026. A language with no name of its
# own for a pattern is left out, and reads the English.
ASTERISMS = [
    {"name": "Big Dipper",
     "stars": ["α UMa", "β UMa", "γ UMa", "δ UMa", "ε UMa", "ζ UMa", "η UMa"],
     "aliases": ["Plough", "Charles's Wain", "Charles' Wain", "Dipper"],
     "names": {"fr": "Grande Casserole", "es": "El Carro", "de": "Großer Wagen",
               "it": "Grande Carro", "nl": "Steelpannetje", "pl": "Wielki Wóz",
               "no": "Karlsvogna", "sv": "Karlavagnen", "da": "Karlsvognen",
               "fi": "Otava", "is": "Karlsvagninn", "ja": "北斗七星",
               "ko": "북두칠성", "zh": "北斗七星", "th": "ดาวจระเข้", "id": "Biduk",
               "zh-Hant": "北斗七星",
               "uk": "Великий Віз", "vi": "Bắc Đẩu",
               "eo": "Granda Ĉaro", "tr": "Büyük Kepçe", "fa": "هفت\u200cاورنگ",
               "ru": "Большой Ковш", "ro": "Carul Mare", "cs": "Velký vůz",
               "sk": "Veľký voz", "hu": "Göncölszekér", "cy": "Yr Aradr",
               # pt, ar: the article titles. he: he.wikipedia "אסטריזם
               # (אסטרונומיה)", lead.
               "pt": "Grande Carro", "ar": "بنات نعش الكبرى", "he": "העגלה הגדולה",
               # ca: the article title.
               "ca": "Carro Gros",
               # hr: hr.wikipedia "Veliki medvjed", lead, the name in
               # Croatian folk astronomy.
               "hr": "Velika kola",
               # lv: lv.wikipedia "Lielais Lācis", lead and text.
               "lv": "Lielie Greizie Rati",
               # et: et.wikipedia "Suur Vanker": "Suure Vankri asterism", known
               # in Estonian folk astronomy.
               "et": "Suur Vanker",
               # ga: ga.wikipedia "Camchéachta", and "An Béar Mór", lead.
               "ga": "An Camchéachta",
               # tl: the article title, tl.wikipedia "Malaking Pangsawsaw".
               "tl": "Malaking Pangsawsaw"}},
    {"name": "Little Dipper",
     "stars": ["α UMi", "β UMi", "γ UMi", "δ UMi", "ε UMi", "ζ UMi", "η UMi"],
     "aliases": [],
     "names": {"fr": "Petite Casserole", "es": "Carro Menor", "de": "Kleiner Wagen",
               "it": "Piccolo Carro", "pl": "Mały Wóz", "zh": "小北斗", "uk": "Малий Віз",
               "zh-Hant": "小北斗",
               "eo": "Malgranda Ĉaro", "tr": "Küçük Kepçe", "fa": "هفت\u200cاورنگ کهین",
               "ru": "Малый Ковш", "ro": "Carul Mic", "cs": "Malý vůz",
               "sk": "Malý voz", "hu": "Kis Göncöl",
               # he: he.wikipedia "הדובה הקטנה", lead. ar: ar.wikipedia
               # "الدب الأصغر (كوكبة)". fi: fi.wikipedia "Pieni karhu". nl:
               # nl.wikipedia "Kleine Beer (sterrenbeeld)", lead, and "Grote
               # Steelpan". ja: ja.wikipedia "こぐま座",
               # lead. id: id.wikipedia "Ursa Minor", lead.
               "he": "העגלה הקטנה", "ar": "بنات نعش الصغرى", "fi": "Pieni Otava",
               "nl": "Kleine Steelpan", "ja": "小北斗七星", "id": "Biduk Kecil",
               # ca: ca.wikipedia "Constel·lació de l'Ossa Menor", lead.
               "ca": "Carro Petit",
               # hr: hr.wikipedia "Mali medvjed", lead.
               "hr": "Mala kola",
               # lv: lv.wikipedia "Mazais Lācis", lead.
               "lv": "Mazie Greizie Rati",
               # et: et.wikipedia "Väike Vanker", a name "from Estonian folk
               # astronomy".
               "et": "Väike Vanker",
               # ga: ga.wikipedia "An Béar Beag", "an Liach Bheag".
               "ga": "An Liach Bheag"}},
    {"name": "Summer Triangle",
     "stars": ["α Lyr", "α Cyg", "α Aql"],
     "aliases": [],
     "names": {"fr": "Triangle d'été", "es": "Triángulo de verano", "de": "Sommerdreieck",
               "it": "Triangolo estivo", "pt": "Triângulo de Verão", "nl": "Zomerdriehoek",
               "pl": "Trójkąt letni", "no": "Sommertriangelet", "sv": "Sommartriangeln",
               "da": "Sommertrekanten", "fi": "Kesäkolmio", "ja": "夏の大三角",
               "ko": "여름의 대삼각형", "zh": "夏季大三角", "uk": "Літній трикутник",
               "zh-Hant": "夏季大三角",
               "vi": "Tam Giác Mùa Hè",
               "eo": "Somera Triangulo", "tr": "Yaz Üçgeni", "fa": "مثلث تابستانی",
               "ru": "Летний треугольник", "ro": "Triunghiul de vară", "cs": "Letní trojúhelník",
               "sk": "Letný trojuholník", "hu": "Nagy Nyári Háromszög",
               # he, ar, th, cy: the article titles. id: id.wikipedia
               # "Asterisma (astronomi)", lead.
               "he": "משולש הקיץ", "ar": "مثلث الصيف", "th": "สามเหลี่ยมฤดูร้อน",
               "cy": "Triongl yr Haf", "id": "Segitiga Musim Panas",
               # ca: the article title.
               "ca": "Triangle d'estiu",
               # hr: the article title.
               "hr": "Ljetni trokut",
               # lv: lv.wikipedia "Asterisms", its list.
               "lv": "Vasaras trijstūris",
               # et: the article title.
               "et": "Suvekolmnurk",
               # ga: ga.wikipedia "An Lir" and "An tIolar", "Thriantán an
               # tSamhraidh".
               "ga": "Triantán an tSamhraidh",
               # lt: lt.wikipedia "Asterizmas (astronomija)".
               "lt": "Vasaros trikampis"}},
    {"name": "Winter Triangle",
     "stars": ["α CMa", "α CMi", "α Ori"],
     "aliases": [],
     "names": {"fr": "Triangle d'hiver", "es": "Triángulo de invierno", "de": "Winterdreieck",
               "it": "Triangolo invernale", "pt": "Triângulo de Inverno",
               "nl": "Winterdriehoek", "pl": "Trójkąt zimowy", "sv": "Vintertriangeln",
               "da": "Vintertrekanten", "fi": "Talvikolmio", "ja": "冬の大三角",
               "ko": "겨울의 대삼각형", "zh": "冬季大三角", "uk": "Зимовий трикутник",
               "zh-Hant": "冬季大三角",
               "vi": "Tam Giác Mùa Đông",
               "eo": "Vintra Triangulo", "tr": "Kış Üçgeni", "fa": "مثلث زمستانی",
               "ru": "Зимний треугольник", "ro": "Triunghiul de iarnă", "cs": "Zimní trojúhelník",
               "sk": "Zimný trojuholník", "hu": "Nagy Téli Háromszög",
               # ar, th, cy, id: the article titles.
               "ar": "مثلث الشتاء", "th": "สามเหลี่ยมฤดูหนาว", "cy": "Triongl y Gaeaf",
               "id": "Segitiga Musim Dingin",
               # ca: the article title.
               "ca": "Triangle Hivernal",
               # hr: the article title.
               "hr": "Zimski trokut",
               # lv: lv.wikipedia "Asterisms", its list.
               "lv": "Ziemas trijstūris",
               # ga: ga.wikipedia "An Madra Mór" and "An Bodach", "Thriantán
               # an Gheimhridh".
               "ga": "Triantán an Gheimhridh",
               # lt: lt.wikipedia "Asterizmas (astronomija)".
               "lt": "Žiemos trikampis"}},
    {"name": "Winter Hexagon",
     "stars": ["α CMa", "α CMi", "β Gem", "α Aur", "α Tau", "β Ori"],
     "aliases": ["Winter Circle"],
     "names": {"fr": "Hexagone d'hiver", "es": "Hexágono de invierno", "de": "Wintersechseck",
               "it": "Esagono invernale", "nl": "Winterzeshoek", "pl": "Sześciokąt zimowy",
               "ja": "冬のダイヤモンド", "ko": "겨울의 대육각형", "zh": "冬季六边形",
               "zh-Hant": "冬季六邊形",
               "uk": "Зимовий шестикутник", "vi": "Lục Giác Mùa Đông",
               "eo": "Vintra Seslatero", "tr": "Kış Altıgeni", "fa": "شش\u200cضلعی زمستانی",
               "ru": "Зимний шестиугольник", "ro": "Hexagonul de iarnă",
               "cs": "Zimní šestiúhelník", "sk": "Zimný šesťuholník", "hu": "Téli Hatszög",
               # he, ar, th, no, sv, pt: the article titles. da: da.wikipedia
               # "Asterisme", the section on it.
               "he": "משושה החורף", "ar": "مسدس الشتاء", "th": "หกเหลี่ยมฤดูหนาว",
               "no": "Vintersekskanten", "sv": "Vintersexhörningen",
               "pt": "Hexágono do Inverno", "da": "Vintersekskanten",
               # ca: the article title.
               "ca": "Hexàgon hivernal",
               # hr: the article title.
               "hr": "Zimski šesterokut",
               # ga: ga.wikipedia "Betelgeuse", "lár an Heicseagáin
               # Gheimhridh".
               "ga": "An Heicseagán Geimhridh"}},
    {"name": "Spring Triangle",
     "stars": ["α Boo", "α Vir", "α Leo"],
     "aliases": [],
     "names": {"fr": "Triangle de printemps", "es": "Triángulo de primavera",
               "de": "Frühlingsdreieck", "it": "Triangolo primaverile", "nl": "Lentedriehoek",
               "pl": "Trójkąt wiosenny", "ja": "春の大三角", "ko": "봄의 대삼각형",
               "zh": "春季大三角", "uk": "Весняний трикутник",
               "zh-Hant": "春季大三角",
               "vi": "Tam Giác Mùa Xuân",
               "eo": "Printempa Triangulo", "tr": "İlkbahar Üçgeni", "fa": "مثلث بهاری",
               "ru": "Весенний треугольник", "ro": "Triunghiul de primăvară",
               "cs": "Jarní trojúhelník", "sk": "Jarný trojuholník",
               # he, ar, cy: the article titles. sv: sv.wikipedia "Asterism".
               # pt: pt.wikipedia "Asterismo (astronomia)".
               "he": "משולש האביב", "ar": "مثلث الربيع", "cy": "Triongl y Gwanwyn",
               "sv": "Vårtriangeln", "pt": "Triângulo da Primavera",
               # ca: the article title.
               "ca": "Triangle de Primavera",
               # hr: the article title.
               "hr": "Proljetni trokut",
               # lv: lv.wikipedia "Asterisms", its list.
               "lv": "Pavasara trijstūris",
               # ga: ga.wikipedia "An tAoire", "Thriantán an Earraigh".
               "ga": "Triantán an Earraigh",
               # lt: lt.wikipedia "Asterizmas (astronomija)".
               "lt": "Pavasario trikampis"}},
    {"name": "Great Square of Pegasus",
     "stars": ["α Peg", "β Peg", "γ Peg", "α And"],
     "aliases": ["Great Square", "Square of Pegasus"],
     "names": {"fr": "Grand Carré de Pégase", "es": "Cuadrado de Pegaso", "de": "Herbstviereck",
               "it": "Quadrato di Pegaso", "nl": "Herfstvierkant", "ja": "秋の四辺形",
               "zh": "秋季四边形", "uk": "Великий квадрат Пегаса",
               "zh-Hant": "秋季四邊形",
               "eo": "Granda Kvadrato de Pegazo", "tr": "Pegasus'un Büyük Karesi",
               "fa": "مربع پاییزی",
               "ru": "Большой квадрат Пегаса", "ro": "Pătratul lui Pegas",
               "cs": "Pegasův čtverec", "sk": "Pegasov štvorec", "hu": "Pegazus-négyszög",
               # ar, ko: the article titles. pl: pl.wikipedia "Gwiazdozbiór
               # Pegaza". sv: sv.wikipedia "Pegasus (stjärnbild)". he:
               # he.wikipedia "פגסוס (קבוצת כוכבים)". pt: pt.wikipedia
               # "Pegasus". fi: fi.wikipedia "Tähtikuvio". da:
               # da.wikipedia "Asterisme", the section on it.
               "ar": "مربع الخريف", "ko": "가을의 대사각형", "pl": "Wielki Kwadrat Pegaza",
               "sv": "Den stora kvadraten i Pegasus", "he": "ריבוע פגסוס",
               "pt": "Quadrado do Pégaso", "fi": "Pegasuksen neliö",
               "da": "Pegasus-firkanten",
               # ca: the article title.
               "ca": "Quadrat del Pegàs",
               # lv: lv.wikipedia "Pegazs (zvaigznājs)", which writes
               # "Pegasa kvadrātu"; the constellation's spelling there.
               "lv": "Pegaza kvadrāts",
               # ga: ga.wikipedia "Peigeasas (réaltbhuíon)" and "Andraiméide
               # (réaltbhuíon)".
               "ga": "Cearnóg Mhór Pheigeasais"}},
    {"name": "Northern Cross",
     "stars": ["α Cyg", "β Cyg", "γ Cyg", "δ Cyg", "ε Cyg"],
     "aliases": [],
     "names": {"fr": "Croix du Nord", "es": "Cruz del Norte", "de": "Kreuz des Nordens",
               "it": "Croce del Nord", "nl": "Noorderkruis", "pl": "Krzyż Północy",
               "ja": "北十字", "zh": "北十字", "uk": "Північний хрест",
               "zh-Hant": "北十字",
               "eo": "Norda Kruco", "tr": "Kuzey Haçı", "fa": "صلیب شمالی",
               "ru": "Северный Крест", "ro": "Crucea Nordului", "cs": "Severní kříž",
               "sk": "Severný kríž", "hu": "Északi Kereszt", "cy": "Croes y Gogledd",
               # The articles on Cygnus in he, el, ar, sv, da, no, is, id,
               # ko and th Wikipedia; pt: pt.wikipedia "Asterismo
               # (astronomia)".
               "he": "הצלב הצפוני", "el": "Βόρειος Σταυρός", "ar": "الصليب الشمالي",
               "sv": "Norra korset", "da": "Nordkorset", "no": "Nordkorset",
               "is": "Norðurkrossinn", "id": "Salib Utara", "ko": "북십자성",
               "th": "กางเขนเหนือ", "pt": "Cruz do Norte",
               # ca: the article title.
               "ca": "Creu del Nord",
               # hr: the article title.
               "hr": "Sjeverni križ",
               # lv: lv.wikipedia "Gulbis (zvaigznājs)", lead.
               "lv": "Ziemeļu krusts",
               # ga: ga.wikipedia "An Eala" and "An Chros".
               "ga": "Cros an Tuaiscirt"}},
    {"name": "Orion's Belt",
     "stars": ["δ Ori", "ε Ori", "ζ Ori"],
     "aliases": ["Belt of Orion", "Three Kings", "Three Sisters", "Tres Marías",
                 "Três Marias"],
     "names": {"fr": "Baudrier d'Orion", "es": "Cinturón de Orión", "de": "Oriongürtel",
               "it": "Cintura di Orione", "pt": "Cinturão de Órion", "nl": "Gordel van Orion",
               "pl": "Pas Oriona", "no": "Orions belte", "sv": "Orions bälte",
               "da": "Orions bælte", "fi": "Orionin vyö", "ja": "三つ星",
               "zh": "猎户座腰带", "uk": "Пояс Оріона", "vi": "Đai lưng Lạp Hộ",
               "zh-Hant": "獵戶座腰帶",
               "eo": "Zono de Oriono", "tr": "Orion Kuşağı", "fa": "کمربند شکارچی",
               "ru": "Пояс Ориона", "ro": "Centura lui Orion", "cs": "Orionův pás",
               "sk": "Oriónov pás", "hu": "Orion öve", "cy": "Gwregys Orïon",
               # el, ar, id, th, ko: the article titles (Thai ดาวไถ, the
               # plough). he: he.wikipedia "אוריון (קבוצת כוכבים)". is:
               # is.wikipedia "Veiðimaðurinn", the milkmaids.
               "el": "Ζώνη του Ωρίωνα", "ar": "نطاق الجبار", "id": "Sabuk Orion",
               "th": "ดาวไถ", "ko": "오리온의 허리띠", "he": "חגורת אוריון",
               "is": "Fjósakonurnar",
               # ca: the article title.
               "ca": "Cinturó d'Orió",
               # hr: the article title (its lead adds the folk Kosci, the
               # mowers).
               "hr": "Orionov pojas",
               # lv: the article title.
               "lv": "Oriona josta",
               # et: the article title.
               "et": "Orioni vöö",
               # ga: Ó Dónaill's dictionary, s.v. slat and rí ("Slat an Rí,
               # Belt of Orion"); ga.wikipedia "An Bodach" lists it among
               # the asterism's Irish names.
               "ga": "Slat an Rí",
               # lt: lt.wikipedia "Orionas (žvaigždynas)" and "Asterizmas
               # (astronomija)".
               "lt": "Oriono juosta",
               # tl: tl.wikipedia "Balatik (asterismo)", whose lead gives
               # "Sinturon ni Orion" as the Western name.
               "tl": "Balatik"}},
    {"name": "Teapot",
     "stars": ["λ Sgr", "φ Sgr", "δ Sgr", "ε Sgr", "ζ Sgr", "σ Sgr", "τ Sgr", "γ Sgr"],
     "aliases": [],
     "names": {"fr": "Théière", "es": "Tetera", "de": "Teekanne", "it": "Teiera",
               "nl": "Theepot", "uk": "Чайник",
               "eo": "Tekruĉo", "tr": "Çaydanlık",
               "ru": "Чайник", "ro": "Ceainicul", "cs": "Čajová konvice",
               "sk": "Čajník", "hu": "Teáskanna",
               # pl: pl.wikipedia "Gwiazdozbiór Strzelca". sv: sv.wikipedia
               # "Asterism". da: da.wikipedia "Asterisme", the section on it.
               # id: langitselatan.com, "Nova Baru di Teko Teh Rasi
               # Sagittarius".
               "pl": "Imbryk", "sv": "Tekannan", "da": "Tepotten", "id": "Teko Teh",
               # ca: ca.wikipedia "Constel·lació del Sagitari", "la tetera".
               "ca": "Tetera",
               # ga: ga.wikipedia "An Saighdeoir (réaltbhuíon)", "an Taephota".
               "ga": "An Taephota"}},
    {"name": "Sickle of Leo",
     "stars": ["α Leo", "η Leo", "γ Leo", "ζ Leo", "μ Leo", "ε Leo"],
     "aliases": ["Sickle"],
     "names": {"fr": "Faucille du Lion", "es": "Hoz de Leo", "de": "Sichel des Löwen",
               "it": "Falce del Leone", "nl": "Sikkel van de Leeuw", "ja": "ししの大鎌",
               "uk": "Серп Лева",
               "eo": "Falĉilo de Leono", "tr": "Aslan'ın Orağı", "ru": "Серп Льва",
               # The articles on Leo in sv, is, el, pl, vi and fa Wikipedia.
               "sv": "Skäran", "is": "Sigðin", "el": "Δρεπάνι", "pl": "Sierp",
               "vi": "Lưỡi Liềm", "fa": "داس",
               # ca: ca.wikipedia "Constel·lació del Lleó", a caption, "la Falç".
               "ca": "Falç",
               # ga: ga.wikipedia "An Leon".
               "ga": "Corrán an Leoin"}},
    {"name": "Keystone",
     "stars": ["ε Her", "ζ Her", "η Her", "π Her"],
     "aliases": ["Keystone of Hercules"],
     "names": {"sk": "Kľúčový kameň"}},
    {"name": "False Cross",
     "stars": ["δ Vel", "κ Vel", "ι Car", "ε Car"],
     "aliases": [],
     "names": {"fr": "Fausse Croix", "es": "Falsa Cruz", "de": "Falsches Kreuz",
               "it": "Falsa Croce", "pt": "Falso Cruzeiro", "zh": "假十字", "uk": "Хибний хрест",
               "zh-Hant": "假十字",
               "eo": "Falsa Kruco", "tr": "Sahte Haç",
               "ru": "Ложный Крест", "ro": "Crucea Falsă", "cs": "Falešný kříž",
               "sk": "Falošný kríž", "hu": "Hamis Kereszt",
               # pl, ko, ja: the article titles. fi, vi: the articles on Vela
               # in their Wikipedias. sv: sv.wikipedia "Asterism". ar:
               # ar.wikipedia "صورة نجمية".
               "pl": "Fałszywy Krzyż", "ko": "가짜 십자", "ja": "ニセ十字",
               "fi": "Väärä risti", "vi": "Chữ Thập Giả", "sv": "Falska korset",
               "ar": "الصليب الكاذب",
               # ca: the article title.
               "ca": "Falsa Creu"}},
    {"name": "Southern Pointers",
     "stars": ["α Cen", "β Cen"],
     "aliases": ["Pointers", "The Pointers"],
     "names": {}},
    {"name": "Job's Coffin",
     "stars": ["α Del", "β Del", "γ Del", "δ Del"],
     "aliases": [],
     "names": {"sk": "Jóbova truhla", "hu": "Jób koporsója",
               # ga: ga.wikipedia "An Deilf".
               "ga": "Cónra Iób"}},
]

_SUPERSCRIPTS = str.maketrans("", "", "¹²³⁴⁵⁶⁷⁸⁹")
_records = None


def asterisms():
    """One record per asterism: `name`, `aliases`, `names` by language,
    `stars` as indices into the catalogue, `at` the centroid as an
    equatorial unit vector, and `spread`, the angular radius about it in
    degrees. An asterism the catalogue cannot place is left out."""
    global _records
    if _records is None:
        by_desig = _by_designation()
        vectors = star_vectors()
        out = []
        for a in ASTERISMS:
            stars = [by_desig[d] for d in a["stars"] if d in by_desig]
            if len(stars) < 2:
                continue
            x = sum(vectors[i][0] for i in stars)
            y = sum(vectors[i][1] for i in stars)
            z = sum(vectors[i][2] for i in stars)
            norm = math.sqrt(x * x + y * y + z * z) or 1.0
            at = (x / norm, y / norm, z / norm)
            spread = 0.0
            for i in stars:
                dot = max(-1.0, min(1.0, sum(p * q for p, q in zip(at, vectors[i]))))
                spread = max(spread, math.degrees(math.acos(dot)))
            out.append({"name": a["name"], "aliases": a["aliases"], "names": a["names"],
                        "stars": stars, "at": at, "spread": spread})
        _records = out
    return _records


def _by_designation():
    """{designation without superscripts: index of the brightest star so
    designated}. The stars are brightest first, so the lowest index wins."""
    out = {}
    for i, (_proper, desig) in star_names().items():
        bare = desig.translate(_SUPERSCRIPTS)
        if bare and (bare not in out or i < out[bare]):
            out[bare] = i
    return out
