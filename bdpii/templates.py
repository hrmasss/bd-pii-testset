"""Carrier texts, written one by one for each form. Not translated from each other by software.

Each entry is (document type, domain, text). Words in braces are filled in by generate.py:

  people       {name} {first}            person 1, full name and first name
               {name2} {first2}          person 2
               {father} {mother}         a man's and a woman's full name
  labelled     {phone} {nid} {brn} {tin} {passport} {account} {address}
  look-alikes  {order} {invoice} {trx} {tracking} {ticket} {bond} {model} {hotline} {amount} {date}
  grammar      {gen}                     Bangla possessive ending for the word before it
               {bhai} {sir}              how you address person 1, by gender; {bhai2} {sir2} for person 2

A trailing digit on a value ({amount2}) asks for a second, different value. Texts with no
person and no labelled value are the look-alike only texts (pii_free).
"""

BANGLA = [
    ("chat_sms", "personal", "{first} {bhai}, আমার নতুন নাম্বার {phone}। আগেরটা আর চালু নাই, এটায় কল দিয়েন।"),
    ("chat_sms", "ecommerce", "আপা, কুরিয়ারের জন্য ঠিকানাটা লিখে নিন: {address}। রিসিভ করবে {name}, মোবাইল {phone}।"),
    ("chat_sms", "banking", "ভাইয়া বিকাশ করে দিছি {amount}, নাম্বার {phone}। পাইলে একটু জানাইয়েন। ট্রানজেকশন আইডি {trx}।"),
    ("chat_sms", "government", "আম্মু, {name}{gen} এনআইডি নম্বরটা ফর্মে লাগবে। কার্ডে দেখলাম {nid} লেখা, ঠিক আছে তো?"),
    ("chat_sms", "banking", "প্রিয় গ্রাহক, আপনার হিসাব নং {account} এ {amount} জমা হয়েছে। তারিখ: {date}। প্রয়োজনে কল করুন {hotline}।"),
    ("form", "government", "আবেদনকারীর নাম: {name}\nপিতার নাম: {father}\nজাতীয় পরিচয়পত্র নম্বর: {nid}\nমোবাইল: {phone}\nবর্তমান ঠিকানা: {address}"),
    ("form", "government", "জন্ম নিবন্ধন সনদ সংশোধনের আবেদন\nনাম: {name}\nমাতার নাম: {mother}\nজন্ম নিবন্ধন নম্বর: {brn}\nস্থায়ী ঠিকানা: {address}"),
    ("form", "tax", "করদাতার নাম: {name}\nTIN: {tin}\nNID: {nid}\nকর অঞ্চল: ০৭, ঢাকা\nকরবর্ষ: ২০২৪-২০২৫"),
    ("form", "government", "পাসপোর্ট রি-ইস্যু আবেদন\nআবেদনকারী: {name}\nপুরাতন পাসপোর্ট নম্বর: {passport}\nএনআইডি নম্বর: {nid}\nযোগাযোগ: {phone}"),
    ("form", "banking", "হিসাবধারীর নাম: {name}\nহিসাব নম্বর: {account}\nশাখা: মতিঝিল\nনমিনির নাম: {name2}\nনমিনির মোবাইল: {phone}"),
    (
        "support_chat",
        "ecommerce",
        "কাস্টমার: আমার অর্ডার {order} এখনো আসেনি।\nএজেন্ট: দুঃখিত। আপনার নাম আর মোবাইল নম্বরটা বলবেন?\n"
        "কাস্টমার: {name}, {phone}।\nএজেন্ট: ধন্যবাদ। ডেলিভারি ঠিকানা কি {address}?\nকাস্টমার: জি, ঠিক আছে।",
    ),
    (
        "support_chat",
        "banking",
        "গ্রাহক: আমার একাউন্ট থেকে টাকা কেটেছে কিন্তু ট্রান্সফার হয়নি।\nপ্রতিনিধি: আপনার হিসাব নম্বরটি বলুন।\n"
        "গ্রাহক: {account}\nপ্রতিনিধি: ধন্যবাদ, {first} {sir}। আপনার অভিযোগ নম্বর {ticket} নথিভুক্ত করা হয়েছে।",
    ),
    (
        "support_chat",
        "telecom",
        "গ্রাহক: সিমটা আমার নামে রেজিস্ট্রেশন করা আছে কিনা দেখবেন?\nএজেন্ট: নম্বর আর এনআইডি বলুন।\n"
        "গ্রাহক: নম্বর {phone}, এনআইডি {nid}।\nএজেন্ট: জি, সিমটি {name}{gen} নামে নিবন্ধিত।",
    ),
    (
        "email_letter",
        "work",
        "বরাবর,\nব্যবস্থাপক\n\nবিষয়: বেতন হিসাব পরিবর্তন প্রসঙ্গে\n\nজনাব,\nআমি {name}, আপনার প্রতিষ্ঠানের হিসাব বিভাগে কর্মরত। "
        "আগামী মাস থেকে আমার বেতন নতুন হিসাব নম্বর {account} এ পাঠানোর অনুরোধ করছি। প্রয়োজনে {phone} নম্বরে যোগাযোগ করবেন।\n\nবিনীত,\n{name}",
    ),
    (
        "email_letter",
        "travel",
        "প্রিয় {first},\nতোমার পাসপোর্টের কপি পেয়েছি। {passport} নম্বর দিয়ে টিকিট বুক করছি, নামের বানানটা মিলিয়ে নিও। ফ্লাইট {date}।\n\nশুভেচ্ছা,\n{name2}",
    ),
    ("email_letter", "housing", "ভাড়াটিয়া তথ্য ফরম জমা দিলাম। নাম {name}, এনআইডি {nid}, আগের ঠিকানা {address}। থানায় জমা দেওয়ার আগে একবার দেখে নিবেন।"),
    ("chat_sms", "tax", "{first}, তোর টিন সার্টিফিকেটের নম্বরটা দে তো, ব্যাংকে চাইছে।\n{tin}, লিখে নে।"),
    ("chat_sms", "government", "কাল {name2} {sir2}ের সাথে কথা হয়েছে। উনি বললেন জন্ম নিবন্ধন নম্বর {brn} দিয়ে অনলাইনে যাচাই করতে।"),
    ("chat_sms", "personal", "ভাবি, বাসা পাল্টাইছি। নতুন ঠিকানা {address}। শুক্রবারে আইসেন কিন্তু।"),
    ("chat_sms", "work", "স্যার, আমি {name}। আগামীকাল অফিসে আসতে পারব না, আম্মা খুব অসুস্থ। জরুরি হলে {phone} এ কল দিবেন।"),
    ("chat_sms", "banking", "{name}কে টাকাটা পাঠিয়ে দিও। একাউন্ট নম্বর {account}, সোনালী ব্যাংক। {amount} এর বেশি লাগবে না।"),
    ("chat_sms", "government", "জনাব {name}, আপনার ই-পাসপোর্ট ({passport}) বিতরণের জন্য প্রস্তুত। ডেলিভারি স্লিপ সহ আঞ্চলিক পাসপোর্ট অফিসে যোগাযোগ করুন।"),
    ("chat_sms", "health", "জরুরি রক্ত লাগবে, বি পজিটিভ। রোগী {name}, ঢাকা মেডিকেলে ভর্তি। যোগাযোগ: {phone} ({first2})।"),
    (
        "form",
        "education",
        "শিক্ষার্থীর নাম: {name}\nজন্ম নিবন্ধন নং: {brn}\nঅভিভাবকের নাম: {name2}\nঅভিভাবকের এনআইডি: {nid}\nঅভিভাবকের মোবাইল: {phone}",
    ),
    ("chat_sms", "housing", "ভাই ফ্ল্যাটটা কি ভাড়া হবে? আমি {name}, {phone}। ছোট পরিবার, আমরা দুইজন।"),
    ("chat_sms", "work", "অফিসের এইচআর চাইছে টিআইএন {tin} আর ব্যাংক হিসাব {account}। দুইটাই মেইলে পাঠায় দিছি, তুমি একটু কনফার্ম করো।"),
    # look-alike only
    ("chat_sms", "ecommerce", "আপনার অর্ডার {order} কনফার্ম হয়েছে। মোট {amount}। ডেলিভারি {date} এর মধ্যে। যেকোনো প্রয়োজনে {hotline}।"),
    ("chat_sms", "telecom", "{amount} রিচার্জ সফল হয়েছে। ট্রানজেকশন আইডি {trx}। মেয়াদ {date} পর্যন্ত।"),
    ("chat_sms", "work", "ইনভয়েস নম্বর {invoice} এর পেমেন্ট এখনো বাকি, {amount}। {date} এর মধ্যে ক্লিয়ার করতে হবে।"),
    (
        "email_letter",
        "government",
        "বিজ্ঞপ্তি নং {ticket}, তারিখ {date}। জরুরি প্রয়োজনে ৯৯৯ এ কল করুন। সরকারি তথ্য ও সেবার জন্য ৩৩৩, স্বাস্থ্য বাতায়ন ১৬২৬৩।",
    ),
    ("chat_sms", "ecommerce", "পার্সেলের ট্র্যাকিং নম্বর {tracking}। কুরিয়ার বলছে {date} এ পৌঁছাবে।"),
    ("support_chat", "ecommerce", "গ্রাহক: টিকিট নম্বর {ticket} এর আপডেট কী?\nএজেন্ট: আপনার রিফান্ড {amount} প্রসেস হয়েছে, রেফারেন্স {trx}।"),
    ("chat_sms", "personal", "বিদ্যুৎ বিল এই মাসে {amount} আসছে! গত মাসে ছিল {amount2}। {date} এর আগে দিতে হবে।"),
    ("chat_sms", "personal", "প্রাইজবন্ডের ড্র হইছে, আমার নম্বর {bond} মিলে নাই। তোমারটা দেখছো?"),
    ("chat_sms", "travel", "ট্রেন নং ৭০৫, কোচ ঝ, আসন ২৩। পিএনআর {trx}। যাত্রার তারিখ {date}, ছাড়ার সময় সকাল ৭টা।"),
    ("chat_sms", "ecommerce", "স্টকে আছে। মডেল {model}, দাম {amount}, ওয়ারেন্টি ২ বছর। অর্ডার করতে ইনবক্স করুন।"),
]

ENGLISH = [
    ("chat_sms", "personal", "{first} {bhai}, this is my new number {phone}. The old one is off, please save this one."),
    ("chat_sms", "ecommerce", "Please send the parcel to {address}. Receiver is {name}, phone {phone}."),
    ("chat_sms", "banking", "Bhaiya I have bKashed {amount} to {phone}. Please confirm when you get it. TrxID {trx}."),
    ("chat_sms", "government", "Ammu, I need the NID number of {name} for the form. The card says {nid}, is that right?"),
    ("chat_sms", "banking", "Dear customer, your A/C {account} has been credited with {amount} on {date}. For queries call {hotline}."),
    ("form", "government", "Applicant Name: {name}\nFather's Name: {father}\nNID No: {nid}\nMobile: {phone}\nPresent Address: {address}"),
    (
        "form",
        "government",
        "Birth Registration Correction Request\nName: {name}\nMother's Name: {mother}\nBirth Registration No: {brn}\nPermanent Address: {address}",
    ),
    ("form", "tax", "Taxpayer Name: {name}\ne-TIN: {tin}\nNID: {nid}\nTax Zone: 07, Dhaka\nAssessment Year: 2024-2025"),
    (
        "form",
        "government",
        "Passport Re-issue Application\nApplicant: {name}\nPrevious Passport No: {passport}\nNID No: {nid}\nContact: {phone}",
    ),
    ("form", "banking", "Account Title: {name}\nAccount No: {account}\nBranch: Motijheel\nNominee: {name2}\nNominee Contact: {phone}"),
    (
        "support_chat",
        "ecommerce",
        "Customer: My order {order} has not arrived yet.\nAgent: Sorry for the inconvenience. May I have your name and mobile number?\n"
        "Customer: {name}, {phone}.\nAgent: Thank you. Is the delivery address {address}?\nCustomer: Yes, correct.",
    ),
    (
        "support_chat",
        "banking",
        "Customer: Money was deducted from my account but the transfer failed.\nAgent: Please share your account number.\n"
        "Customer: {account}\nAgent: Thank you, {first} {sir}. Your complaint has been logged, reference {ticket}.",
    ),
    (
        "support_chat",
        "telecom",
        "Customer: Can you check if this SIM is registered under my NID?\nAgent: Sure. Number and NID please.\n"
        "Customer: {phone}, NID {nid}\nAgent: Yes, the SIM is registered in the name of {name}.",
    ),
    (
        "email_letter",
        "work",
        "Dear Sir,\n\nI am {name}, working in the accounts department. Kindly transfer my salary to my new account {account} "
        "from next month. For any query please call me at {phone}.\n\nRegards,\n{name}",
    ),
    (
        "email_letter",
        "travel",
        "Hi {first},\n\nReceived your passport copy. I am booking the ticket with passport no. {passport}, please confirm "
        "the spelling of your name. The flight is on {date}.\n\nThanks,\n{name2}",
    ),
    (
        "email_letter",
        "housing",
        "Tenant information form is submitted. Name {name}, NID {nid}, previous address {address}. "
        "Please check once before it goes to the thana.",
    ),
    ("chat_sms", "tax", "{first}, send me your TIN, the bank is asking for it.\n{tin}, note it down."),
    ("chat_sms", "government", "Talked to {name2} {sir2} yesterday. Told me to verify online with birth registration number {brn}."),
    ("chat_sms", "personal", "We have shifted. New address: {address}. Do come on Friday."),
    (
        "chat_sms",
        "work",
        "Sir, this is {name}. I will not be able to attend office tomorrow, my mother is very sick. If urgent please call {phone}.",
    ),
    ("chat_sms", "banking", "Send the money to {name}. Account no {account}, Sonali Bank. Not more than {amount} please."),
    (
        "chat_sms",
        "government",
        "Dear {name}, your e-passport ({passport}) is ready for delivery. Please contact the regional passport office with your delivery slip.",
    ),
    ("chat_sms", "health", "Urgent B positive blood needed. Patient {name}, admitted at Dhaka Medical. Contact: {phone} ({first2})."),
    ("form", "education", "Student Name: {name}\nBirth Reg. No: {brn}\nGuardian: {name2}\nGuardian NID: {nid}\nGuardian Mobile: {phone}"),
    ("chat_sms", "housing", "Hello, is the flat still available? I am {name}, {phone}. Small family, two members only."),
    (
        "email_letter",
        "work",
        "Dear HR,\n\nAs requested, my details for payroll: TIN {tin}, bank account {account}. "
        "Please let me know if anything else is needed.\n\nBest regards,\n{name}",
    ),
    # look-alike only
    ("chat_sms", "ecommerce", "Your order {order} has been confirmed. Total {amount}. Delivery by {date}. For any query call {hotline}."),
    ("chat_sms", "telecom", "Recharge of {amount} successful. TrxID {trx}. Validity till {date}."),
    ("chat_sms", "work", "Payment for invoice {invoice} is still due, {amount}. Please clear it by {date}."),
    (
        "email_letter",
        "government",
        "Notice no. {ticket}, dated {date}. In an emergency call 999. For government information and services dial 333. Health helpline 16263.",
    ),
    ("chat_sms", "ecommerce", "Tracking number of your parcel is {tracking}. The courier says it will reach on {date}."),
    (
        "support_chat",
        "ecommerce",
        "Customer: Any update on ticket {ticket}?\nAgent: Your refund of {amount} has been processed, reference {trx}.",
    ),
    ("chat_sms", "personal", "Electricity bill is {amount} this month! Last month it was {amount2}. Have to pay before {date}."),
    ("chat_sms", "personal", "Prize bond draw is out. My number {bond} did not match. Did you check yours?"),
    ("chat_sms", "travel", "Train no. 705, coach JHA, seat 23. PNR {trx}. Journey date {date}, departure 7:00 AM."),
    ("chat_sms", "ecommerce", "In stock. Model {model}, price {amount}, 2 years warranty. Inbox to order."),
]

BANGLISH = [
    ("chat_sms", "personal", "{first} {bhai} amar notun number {phone}. ager ta bondho, etay call diyen"),
    ("chat_sms", "ecommerce", "apu parcel er jonno address ta likhe nin: {address}. receive korbe {name}, mobile {phone}"),
    ("chat_sms", "banking", "vaiya bkash kore disi {amount}, number {phone}. paile ektu janaben. trx id {trx}"),
    ("chat_sms", "government", "ammu {name} er nid number ta form e lagbe. card e dekhlam {nid} lekha, thik ase to?"),
    (
        "chat_sms",
        "banking",
        "{first} {bhai} apnar bkash number ta den to, taka ta aj rate pathay dibo\n{phone} eta personal, send money koren",
    ),
    ("chat_sms", "government", "amar nid diye ektu check kore dekhen to, {nid}. smart card ekhono pai nai, 2 bochor hoye gelo"),
    ("chat_sms", "government", "babar nam {father}, jonmo nibondhon no {brn}. correction er jonno ki ki kagoj lagbe bolte parben?"),
    ("chat_sms", "tax", "tin certificate e nam {name}, tin {tin}. return joma dite gele ar ki ki lagbe vai?"),
    ("chat_sms", "travel", "visa r jonno passport no {passport} ar nid {nid} agent ke disi. uni bolse 15 din moto lagbe"),
    ("chat_sms", "work", "salary account change korte chai. notun account {account}, nam {name}. HR ke mail korsi, apni ektu dekhben sir"),
    (
        "support_chat",
        "ecommerce",
        "customer: vaiya amar order {order} ekhono pai nai\nagent: sorry, apnar nam ar mobile number ta bolben?\n"
        "customer: {name}, {phone}\nagent: thank you. delivery address ki {address}?\ncustomer: ji thik ase",
    ),
    (
        "support_chat",
        "banking",
        "customer: amar account theke taka kete nise kintu transfer hoy nai\nagent: apnar account number ta bolun please\n"
        "customer: {account}\nagent: dhonnobad {first} {sir}, apnar complain ta niye nisi, reference {ticket}",
    ),
    (
        "support_chat",
        "telecom",
        "customer: sim ta amar name registration kora ase kina dekhben?\nagent: number ar nid bolun please\n"
        "customer: number {phone} nid {nid}\nagent: ji, sim ti {name} er name registered ase",
    ),
    ("chat_sms", "education", "vorti form e guardian er nam {name2}, mobile {phone}, nid {nid} disi. student er jonmo nibondhon {brn}"),
    (
        "chat_sms",
        "travel",
        "{first} tomar passport er copy paisi. {passport} number diye ticket book kortesi, nam er banan ta milaye nio. flight {date}",
    ),
    ("chat_sms", "housing", "varatia form joma disi. nam {name}, nid {nid}, ager thikana {address}. thanay deyar age ekbar dekhe niben"),
    ("chat_sms", "tax", "dost tor tin number ta de to, bank e chaitese\n{tin} likhe ne"),
    (
        "chat_sms",
        "government",
        "kalke {name2} {sir2} er sathe kotha hoise. uni bollen jonmo nibondhon number {brn} diye online e check korte",
    ),
    ("chat_sms", "personal", "vabi basa change korsi. notun thikana {address}. shukrobar e aisen kintu"),
    ("chat_sms", "work", "sir ami {name}. kalke office e ashte parbo na, ammu khub osustho. joruri hole {phone} e call diben"),
    ("chat_sms", "banking", "{name} ke taka ta pathay dio. account no {account}, sonali bank. {amount} er beshi lagbe na"),
    ("chat_sms", "government", "passport office theke sms asche, {name} er passport {passport} ready. kalke giye niye ashbo"),
    ("chat_sms", "health", "rokto lagbe B positive, urgent. rogi {name}, dhaka medical e vorti. jogajog {phone} ({first2})"),
    ("chat_sms", "ecommerce", "apu cash on delivery hobe? thikana {address}, phone {phone}. kobe pabo janaben plz"),
    ("chat_sms", "housing", "vai flat ta ki vara hobe? ami {name}, {phone}. choto family, amra 2 jon matro"),
    ("chat_sms", "work", "office er HR chaitese TIN {tin} ar bank account {account}. duitai mail e pathay disi, tumi ektu confirm koro"),
    # look-alike only
    (
        "chat_sms",
        "ecommerce",
        "apnar order {order} confirm hoise. total {amount}. delivery {date} er moddhe paben. kono dorkar e call korun {hotline}",
    ),
    ("chat_sms", "telecom", "{amount} recharge successful. trx id {trx}. meyad {date} porjonto"),
    ("chat_sms", "work", "invoice {invoice} er payment ekhono baki ase, {amount}. {date} er moddhe clear korte hobe vai"),
    ("chat_sms", "government", "notice no {ticket}, tarikh {date}. joruri dorkar e 999 e call din. sorkari tottho o sebar jonno 333"),
    ("chat_sms", "ecommerce", "parcel er tracking number {tracking}. courier bolse {date} e pouchabe"),
    (
        "support_chat",
        "ecommerce",
        "customer: ticket {ticket} er update ki?\nagent: apnar refund {amount} process hoye gese, reference {trx}",
    ),
    ("chat_sms", "personal", "current bill ei mashe {amount} asche!! goto mashe chilo {amount2}. {date} er age dite hobe"),
    ("chat_sms", "personal", "prizebond er draw hoise, amar number {bond} mile nai. tomar ta dekhso?"),
    ("chat_sms", "travel", "train 705, coach jha, seat 23. PNR {trx}. jatra {date}, sokal 7 tay charbe"),
    ("chat_sms", "ecommerce", "stock e ase vaiya. model {model}, dam {amount}, 2 bochor warranty. order korte inbox korun"),
]

TEMPLATES = {"bangla": BANGLA, "english": ENGLISH, "banglish": BANGLISH}
