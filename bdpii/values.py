"""Invented values: names, addresses, ID numbers and look-alikes.

Nothing here comes from a real record. Names are common Bangladeshi given names and family
names paired at random. Numbers are random digits in the shape described in SOURCES.md.
Every function takes a random.Random so the whole set repeats from one seed.
"""

BANGLA_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
WESTERN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
LETTERS = "ABCDEFGHJKLMNPRSTUVWXYZ"


def to_bangla_digits(text):
    return text.translate(BANGLA_DIGITS)


def to_western_digits(text):
    return text.translate(WESTERN_DIGITS)


def table(block):
    """'রহমান=Rahman, হক=Haque/Hoque' -> [("রহমান", ["Rahman"]), ("হক", ["Haque", "Hoque"])]"""
    rows = []
    for item in block.replace("\n", " ").split(","):
        if item.strip():
            bangla, latin = item.strip().split("=")
            rows.append((bangla, latin.split("/")))
    return rows


# ---------------------------------------------------------------- names

MALE = table("""
    তানভীর=Tanvir/Tanveer, রাকিব=Rakib, সজীব=Sajib/Sojib, মেহেদী=Mehedi/Mehedy, আরিফ=Arif,
    নাঈম=Nayeem/Naim, সোহেল=Sohel, রুবেল=Rubel, মাসুদ=Masud, ফারহান=Farhan, শাহরিয়ার=Shahriar,
    রাশেদ=Rashed, জুবায়ের=Zubayer/Jubayer, তৌহিদ=Touhid/Tawhid, আবির=Abir, রায়হান=Rayhan/Raihan,
    মনির=Monir, জসিম=Jasim/Joshim, বেলাল=Belal, দেলোয়ার=Delwar/Deloar, সাজ্জাদ=Sajjad,
    ফয়সাল=Faisal/Foysal, নাসির=Nasir, শফিক=Shafiq/Shofik, ইকবাল=Iqbal, মামুন=Mamun,
    রিয়াদ=Riyad/Riad, আনোয়ার=Anwar/Anowar, জাহিদ=Zahid/Jahid, শামীম=Shamim, লিটন=Liton,
    বাবুল=Babul, হারুন=Harun, সেলিম=Selim, মিলন=Milon
""")
MALE_LAST = table("""
    আহমেদ=Ahmed/Ahmad, হোসেন=Hossain/Hossen/Hosen, রহমান=Rahman, ইসলাম=Islam, খান=Khan,
    চৌধুরী=Chowdhury/Choudhury, মিয়া=Mia/Miah, সরকার=Sarkar/Sarker, তালুকদার=Talukder/Talukdar,
    মোল্লা=Molla/Mollah, শেখ=Sheikh/Shekh, ভূঁইয়া=Bhuiyan/Bhuiya, হাসান=Hasan/Hassan,
    উদ্দিন=Uddin, আলী=Ali, মাহমুদ=Mahmud, কবির=Kabir, সিদ্দিকী=Siddiqui/Siddique,
    মজুমদার=Majumder/Mojumder, প্রামানিক=Pramanik, হাওলাদার=Howlader, বিশ্বাস=Biswas,
    মন্ডল=Mondal, শিকদার=Sikder/Shikder, পাটোয়ারী=Patwary, খন্দকার=Khandaker/Khondokar,
    রানা=Rana, আলম=Alam, হক=Haque/Hoque, করিম=Karim
""")
# Two-part given names: the first part only goes with certain second parts.
MALE_PAIRS = [
    (
        table("""রফিকুল=Rafiqul, শহিদুল=Shahidul/Shohidul, কামরুল=Kamrul, নজরুল=Nazrul,
              আশরাফুল=Ashraful, মাহমুদুল=Mahmudul, সাইফুল=Saiful, নুরুল=Nurul, আমিনুল=Aminul,
              শফিকুল=Shafiqul/Shofiqul, জহিরুল=Zahirul/Johirul"""),
        table("ইসলাম=Islam, আলম=Alam, হক=Haque/Hoque"),
    ),
    (table("মিজানুর=Mizanur, হাবিবুর=Habibur, আনিসুর=Anisur, মাহবুবুর=Mahbubur, লুৎফর=Lutfor/Lutfur"), table("রহমান=Rahman")),
    (table("আব্দুল=Abdul"), table("করিম=Karim, কাদের=Kader/Quader, মালেক=Malek, জলিল=Jalil, হামিদ=Hamid, মান্নান=Mannan")),
]
MALE_PREFIX = [("মোঃ", "Md."), ("মো.", "Md"), ("মোহাম্মদ", "Mohammad"), ("মোহাম্মদ", "Muhammad")]

FEMALE = table("""
    সাদিয়া=Sadia, নুসরাত=Nusrat, ফারজানা=Farzana/Forzana, তাসলিমা=Taslima, শারমিন=Sharmin,
    সুমাইয়া=Sumaiya/Sumaya, রোকেয়া=Rokeya, ফাতেমা=Fatema/Fatima, আয়েশা=Ayesha, খাদিজা=Khadija,
    নাসরিন=Nasrin, শাহনাজ=Shahnaz, রুমানা=Rumana, তানজিলা=Tanzila/Tanjila, মাহমুদা=Mahmuda,
    জান্নাতুল=Jannatul, সানজিদা=Sanjida, লাইলা=Laila, মরিয়ম=Mariam/Moriom, হালিমা=Halima,
    রাবেয়া=Rabeya, সালমা=Salma, শিরিন=Shirin, তাহমিনা=Tahmina, ইসরাত=Israt, মিতু=Mitu,
    রিমা=Rima, লিপি=Lipi, সাথী=Sathi, মুক্তা=Mukta, শিউলি=Shiuli, নাজমা=Nazma, রেহানা=Rehana,
    আফরোজা=Afroza, তানিয়া=Tania
""")
FEMALE_LAST = table("""
    আক্তার=Akter/Akhter/Aktar, বেগম=Begum, খাতুন=Khatun, সুলতানা=Sultana, জাহান=Jahan,
    পারভীন=Parvin/Parveen, ইয়াসমিন=Yasmin, ইসলাম=Islam, রহমান=Rahman, আহমেদ=Ahmed,
    হক=Haque/Hoque, চৌধুরী=Chowdhury, আফরিন=Afrin, ফেরদৌস=Ferdous, খানম=Khanam
""")
FEMALE_PREFIX = [("মোছাঃ", "Mst."), ("মোসাম্মৎ", "Mosammat")]

HINDU_MALE = table("""
    সুমন=Sumon/Suman, রতন=Ratan/Roton, বিপ্লব=Biplob, সঞ্জয়=Sanjoy/Sanjay, অমিত=Amit,
    রাজীব=Rajib, দীপক=Dipak, প্রদীপ=Prodip/Pradip, উত্তম=Uttam, তপন=Tapan/Topon, নিখিল=Nikhil,
    সুব্রত=Subrata
""")
HINDU_MALE_MIDDLE = table("চন্দ্র=Chandra, কুমার=Kumar")
HINDU_FEMALE = table("""
    প্রিয়াঙ্কা=Priyanka, শিল্পী=Shilpi, পূজা=Puja, রিতা=Rita, অনিতা=Anita, সুমি=Sumi,
    মিতালী=Mitali, স্বপ্না=Shopna/Swapna, লক্ষ্মী=Lakshmi/Laxmi, তৃষা=Trisha
""")
HINDU_FEMALE_MIDDLE = table("রানী=Rani")
HINDU_LAST = table("""
    দাস=Das, সাহা=Saha, রায়=Roy/Ray, সরকার=Sarkar/Sarker, ঘোষ=Ghosh, পাল=Paul/Pal, দে=Dey,
    চক্রবর্তী=Chakraborty, বিশ্বাস=Biswas, মন্ডল=Mondal, শীল=Shil, দত্ত=Datta/Dutta,
    বড়ুয়া=Barua, মজুমদার=Majumder
""")
# A small share of Christian and Chakma names, so the set is not only Muslim and Hindu names.
OTHER_MALE = table("পিটার=Peter, জন=John, রূপম=Rupam")
OTHER_FEMALE = table("মারিয়া=Maria, রোজি=Rosy, সুজাতা=Sujata")
OTHER_LAST = {
    "পিটার": "গোমেজ=Gomes, রোজারিও=Rozario",
    "জন": "গোমেজ=Gomes, ডি কস্তা=D'Costa",
    "মারিয়া": "গোমেজ=Gomes, রোজারিও=Rozario",
    "রোজি": "ডি কস্তা=D'Costa, গোমেজ=Gomes",
    "রূপম": "চাকমা=Chakma, বড়ুয়া=Barua",
    "সুজাতা": "চাকমা=Chakma, বড়ুয়া=Barua",
}


def person(rng, gender=None):
    """An invented person: gender, and full and first name in Bangla and in Latin letters."""
    gender = gender or rng.choice("mf")
    group = rng.choices(["muslim", "hindu", "other"], weights=[86, 11, 3])[0]
    parts = []
    if group == "muslim" and gender == "m":
        if rng.random() < 0.35:
            parts.append(rng.choice(MALE_PREFIX))
        if rng.random() < 0.35:
            firsts, seconds = rng.choice(MALE_PAIRS)
            first, last = rng.choice(firsts), rng.choice(seconds)
        else:
            first, last = rng.choice(MALE), rng.choice(MALE_LAST)
        parts += [first, last]
    elif group == "muslim":
        if rng.random() < 0.1:
            parts.append(rng.choice(FEMALE_PREFIX))
        first = rng.choice(FEMALE)
        parts += [first, rng.choice(FEMALE_LAST)]
    elif group == "hindu":
        first = rng.choice(HINDU_MALE if gender == "m" else HINDU_FEMALE)
        parts.append(first)
        if rng.random() < 0.3:
            parts.append(rng.choice(HINDU_MALE_MIDDLE if gender == "m" else HINDU_FEMALE_MIDDLE))
        parts.append(rng.choice(HINDU_LAST))
    else:
        first = rng.choice(OTHER_MALE if gender == "m" else OTHER_FEMALE)
        parts += [first, rng.choice(table(OTHER_LAST[first[0]]))]
    latin = [p[1] if isinstance(p[1], str) else rng.choice(p[1]) for p in parts]
    return {
        "gender": gender,
        "bangla": " ".join(p[0] for p in parts),
        "latin": " ".join(latin),
        "first_bangla": first[0],
        "first_latin": latin[parts.index(first)],
    }


# ---------------------------------------------------------------- addresses

# Area, city, postcode. Place names are public geography. Postcodes are given only for the
# Dhaka areas below and were written from memory (see SOURCES.md).
URBAN = [
    ("মিরপুর 10=Mirpur 10", "ঢাকা=Dhaka", "1216"),
    ("ধানমন্ডি=Dhanmondi", "ঢাকা=Dhaka", "1209"),
    ("উত্তরা=Uttara", "ঢাকা=Dhaka", "1230"),
    ("গুলশান 2=Gulshan 2", "ঢাকা=Dhaka", "1212"),
    ("বনানী=Banani", "ঢাকা=Dhaka", "1213"),
    ("মোহাম্মদপুর=Mohammadpur", "ঢাকা=Dhaka", "1207"),
    ("বসুন্ধরা=Bashundhara", "ঢাকা=Dhaka", "1229"),
    ("খিলগাঁও=Khilgaon", "ঢাকা=Dhaka", "1219"),
    ("মগবাজার=Moghbazar", "ঢাকা=Dhaka", "1217"),
    ("যাত্রাবাড়ী=Jatrabari", "ঢাকা=Dhaka", ""),
    ("বাড্ডা=Badda", "ঢাকা=Dhaka", ""),
    ("শ্যামলী=Shyamoli", "ঢাকা=Dhaka", ""),
    ("আগ্রাবাদ=Agrabad", "চট্টগ্রাম=Chattogram/Chittagong", ""),
    ("হালিশহর=Halishahar", "চট্টগ্রাম=Chattogram/Chittagong", ""),
    ("জিন্দাবাজার=Zindabazar", "সিলেট=Sylhet", ""),
    ("আম্বরখানা=Ambarkhana", "সিলেট=Sylhet", ""),
    ("সাহেববাজার=Shaheb Bazar", "রাজশাহী=Rajshahi", ""),
    ("সোনাডাঙ্গা=Sonadanga", "খুলনা=Khulna", ""),
    ("খালিশপুর=Khalishpur", "খুলনা=Khulna", ""),
    ("নথুল্লাবাদ=Nathullabad", "বরিশাল=Barishal/Barisal", ""),
    ("কান্দিরপাড়=Kandirpar", "কুমিল্লা=Cumilla/Comilla", ""),
    ("গাঙ্গিনারপাড়=Ganginarpar", "ময়মনসিংহ=Mymensingh", ""),
    ("সাতমাথা=Satmatha", "বগুড়া=Bogura/Bogra", ""),
    ("চাষাঢ়া=Chashara", "নারায়ণগঞ্জ=Narayanganj", ""),
    ("জয়দেবপুর=Joydebpur", "গাজীপুর=Gazipur", ""),
]
# Upazila and district (real), for village addresses.
RURAL = [
    ("ত্রিশাল=Trishal", "ময়মনসিংহ=Mymensingh"),
    ("দাউদকান্দি=Daudkandi", "কুমিল্লা=Cumilla/Comilla"),
    ("শেরপুর=Sherpur", "বগুড়া=Bogura/Bogra"),
    ("মির্জাপুর=Mirzapur", "টাঙ্গাইল=Tangail"),
    ("বেগমগঞ্জ=Begumganj", "নোয়াখালী=Noakhali"),
    ("উল্লাপাড়া=Ullapara", "সিরাজগঞ্জ=Sirajganj"),
    ("ঝিকরগাছা=Jhikargacha", "যশোর=Jashore/Jessore"),
    ("বিরামপুর=Birampur", "দিনাজপুর=Dinajpur"),
    ("ঈশ্বরদী=Ishwardi", "পাবনা=Pabna"),
    ("ভাঙ্গা=Bhanga", "ফরিদপুর=Faridpur"),
    ("ভৈরব=Bhairab", "কিশোরগঞ্জ=Kishoreganj"),
    ("হাজীগঞ্জ=Hajiganj", "চাঁদপুর=Chandpur"),
    ("কসবা=Kasba", "ব্রাহ্মণবাড়িয়া=Brahmanbaria"),
    ("রায়পুরা=Raipura", "নরসিংদী=Narsingdi"),
    ("ছাতক=Chhatak", "সুনামগঞ্জ=Sunamganj"),
    ("উলিপুর=Ulipur", "কুড়িগ্রাম=Kurigram"),
    ("কলাপাড়া=Kalapara", "পটুয়াখালী=Patuakhali"),
    ("কালীগঞ্জ=Kaliganj", "সাতক্ষীরা=Satkhira"),
]
# Common village names. Many villages share each of these names.
VILLAGES = table("""
    চরপাড়া=Charpara, পূর্বপাড়া=Purbapara, দক্ষিণপাড়া=Dakshinpara, শান্তিনগর=Shantinagar,
    নয়াপাড়া=Noyapara, বালুচর=Baluchar, কাজীপাড়া=Kazipara, মধ্যপাড়া=Moddhopara, রসুলপুর=Rasulpur,
    গোপালপুর=Gopalpur, নারায়ণপুর=Narayanpur, ইসলামপুর=Islampur, রামচন্দ্রপুর=Ramchandrapur,
    হরিপুর=Haripur, লক্ষ্মীপুর=Lakshmipur, মাঝিপাড়া=Majhipara
""")
BANGLA_BLOCK = {"A": "এ", "B": "বি", "C": "সি", "D": "ডি", "E": "ই", "F": "এফ"}

URBAN_SHAPES = {
    "bangla": [
        "বাসা {h}, রোড {r}, ব্লক {b}, {area}, {city}{pc}",
        "বাড়ি নং {h}, রোড নং {r}, {area}, {city}{pc}",
        "ফ্ল্যাট {f}, বাসা {h}, রোড {r}, {area}, {city}",
        "{h}/{x} {area}, {city}",
    ],
    "english": [
        "House {h}, Road {r}, Block {b}, {area}, {city}{pc}",
        "House No. {h}, Road No. {r}, {area}, {city}{pc}",
        "Flat {f}, House {h}, Road {r}, {area}, {city}",
        "{h}/{x} {area}, {city}",
        "H# {h}, R# {r}, {area}, {city}",
    ],
    "banglish": [
        "basa {h}, road {r}, block {b}, {area}, {city}",
        "{area}, road {r}, basa no {h}",
        "house {h} road {r} {area} {city}",
        "{area} block {b}, road {r}, {h} number basa",
    ],
}
RURAL_SHAPES = {
    "bangla": ["গ্রাম: {v}, ডাকঘর: {po}, উপজেলা: {u}, জেলা: {d}", "গ্রাম {v}, পোস্ট {po}, থানা {u}, জেলা {d}", "{v}, {u}, {d}"],
    "english": ["Vill: {v}, P.O: {po}, Upazila: {u}, Dist: {d}", "Village {v}, Post Office {po}, Thana {u}, District {d}", "{v}, {u}, {d}"],
    "banglish": ["gram {v}, post {po}, thana {u}, jela {d}", "vill {v}, po {po}, {u}, {d}", "{v}, {u}, {d}"],
}


def address(rng, form):
    """An invented postal address in the given form (bangla, english or banglish), Western digits."""

    def pick(entry):
        bangla, latin = table(entry)[0]
        return bangla if form == "bangla" else rng.choice(latin)

    if rng.random() < 0.65:
        area, city, postcode = rng.choice(URBAN)
        block = rng.choice("ABCDEF")
        flat = f"{rng.randint(1, 9)}{'-' if form == 'bangla' else ''}{block}"
        if form == "bangla":
            block, flat = BANGLA_BLOCK[block], flat[:-1] + BANGLA_BLOCK[flat[-1]]
        return rng.choice(URBAN_SHAPES[form]).format(
            h=rng.randint(1, 180),
            r=rng.randint(1, 30),
            x=rng.randint(1, 9),
            b=block,
            f=flat,
            area=pick(area),
            city=pick(city),
            pc=rng.choice(["-", " "]) + postcode if postcode and rng.random() < 0.6 else "",
        )
    upazila, district = rng.choice(RURAL)
    village, post = (v[0] if form == "bangla" else v[1][0] for v in rng.sample(VILLAGES, 2))
    return rng.choice(RURAL_SHAPES[form]).format(v=village, po=post, u=pick(upazila), d=pick(district))


# ---------------------------------------------------------------- ID numbers (shapes: SOURCES.md)


def digits(rng, n, lead_zero=False):
    first = rng.choice("0123456789" if lead_zero else "123456789")
    return first + "".join(rng.choice("0123456789") for _ in range(n - 1))


def phone(rng):
    """Mobile number: 01, an operator digit 3 to 9, then 8 digits. Sometimes with the country code."""
    core = "01" + rng.choice("3456789") + digits(rng, 8, lead_zero=True)
    return rng.choice([core, core, core, f"{core[:5]}-{core[5:]}", f"+88{core}", f"+880 {core[1:5]}-{core[5:]}"])


def nid(rng, birth_year):
    """National ID: 10 digits (smart card), 13 digits, or 17 digits (birth year then 13 digits)."""
    length = rng.choice([10, 10, 13, 17])
    if length == 17:
        return str(birth_year) + digits(rng, 13, lead_zero=True)
    number = digits(rng, length)
    if length == 10 and rng.random() < 0.3:
        return f"{number[:3]} {number[3:6]} {number[6:]}"  # printed in groups on the smart card
    return number


def birth_registration(rng, birth_year):
    """17 digits: birth year, 2 digit district code, 1 digit office type, then 10 digits."""
    return str(birth_year) + digits(rng, 2, lead_zero=True) + rng.choice("12357890") + digits(rng, 10, lead_zero=True)


def tin(rng):
    """e-TIN: 12 digits. No check digit rule is published."""
    return digits(rng, 12)


def passport(rng):
    """9 characters: two letters and 7 digits, or one letter and 8 digits. Layout is not officially sourced."""
    if rng.random() < 0.5:
        return rng.choice(LETTERS) + rng.choice(LETTERS) + digits(rng, 7, lead_zero=True)
    return rng.choice(LETTERS) + digits(rng, 8, lead_zero=True)


def bank_account(rng):
    """13 to 17 digits. Each bank has its own layout; none is copied here."""
    number = digits(rng, rng.randint(13, 17))
    if rng.random() < 0.2:
        return f"{number[:4]}-{number[4:8]}-{number[8:]}"
    return number


# ---------------------------------------------------------------- look-alikes (never labelled)

MONTHS = {
    "bangla": ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"],
    "english": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "banglish": ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"],
}


def lakh_commas(n):
    """125000 -> '1,25,000', the grouping used in Bangladesh."""
    text = str(n)
    if len(text) <= 3:
        return text
    head, tail = text[:-3], text[-3:]
    groups = []
    while len(head) > 2:
        groups.insert(0, head[-2:])
        head = head[:-2]
    return ",".join([head, *groups, tail])


def amount(rng, form):
    n = rng.choice([rng.randrange(50, 1000, 10), rng.randrange(1000, 100000, 50), rng.randrange(100000, 2500000, 500)])
    shapes = {
        "bangla": ["{c} টাকা", "৳{c}", "{c}/-"],
        "english": ["BDT {c}", "Tk. {c}", "{c} taka"],
        "banglish": ["{n} tk", "{c} taka", "{n} taka"],
    }
    return rng.choice(shapes[form]).format(c=lakh_commas(n), n=n)


def date(rng, form):
    day, month, year = rng.randint(1, 28), rng.randint(1, 12), rng.choice([2024, 2025, 2026])
    name = MONTHS[form][month - 1]
    return rng.choice([f"{day:02d}/{month:02d}/{year}", f"{day:02d}-{month:02d}-{year}", f"{day} {name} {year}", f"{day} {name}"])


def order(rng):
    """Order number. The 10 digit shape is the same as a smart card NID."""
    return rng.choice(["#" + digits(rng, 7), "ORD-" + digits(rng, 8), digits(rng, 10), digits(rng, 10)])


def invoice(rng):
    return f"INV-{rng.choice([2024, 2025, 2026])}-{digits(rng, 5, lead_zero=True)}"


def transaction(rng):
    """10 letters and digits, the shape of a mobile wallet transaction ID or a ticket PNR."""
    return "".join(rng.choice(LETTERS + "23456789") for _ in range(10))


def tracking(rng):
    """Two letters and 7 or 8 digits: the same shape as a passport number."""
    return rng.choice(LETTERS) + rng.choice(LETTERS) + digits(rng, rng.choice([7, 8]), lead_zero=True)


def ticket(rng):
    return rng.choice(["TKT-" + digits(rng, 6), digits(rng, 8)])


def bond(rng):
    return digits(rng, 7, lead_zero=True)


def model(rng):
    return f"{rng.choice(LETTERS)}{rng.choice(LETTERS)}-{digits(rng, 4)}{rng.choice(LETTERS)}"


def hotline(rng):
    """A 5 digit short code of the kind companies use as a hotline."""
    return "16" + digits(rng, 3, lead_zero=True)
