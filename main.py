import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import random
import os


TOKEN = os.environ.get("8853364892:AAGRRHuK7ruoCvdXokLd3V4XenRWW94yzLY")

bot = telebot.TeleBot(TOKEN)

# Savollar
questions = [
    {
        "question": "'Sud tibbiyoti' predmetini nomi kim tomonidan kiritilgan:",
        "options": ["Sun-Tsi","A.Pare", "I.Bonn", "N.Pirogov", "N.Minakov"],
        "correct": 2
    },
    {
        "question": "Ekspert xulosasi kim tomonidan baxolanadi:",
        "options": ["byuro boshligi","qayta ekspertiza o'tkazgan ekspertkar komissiyasi tomonidan", "ekspertiza tayorlagan shaxs tomonidan", "bosh shifokor", "advokat"],
        "correct": 2
    },
    {
        "question": "Ekspertning xuquq-majburiyatlari JPKning qaysi moddasida keltirilgan:",
        "options": ["45 moddasi", "73 moddasi", "68 moddasi (UPK)", "172 moddasi","203 moddasi"],
        "correct": 2
    },
    {
        "question": "Xulosa berishdan bosh tortganligi uchun javobgarlik qaysi Kodeksda ko'zda tutilgan:",
        "options": ["jinoiy-protsessual kodeks", "jinoiy kodeks (240 UK)", "fuqarolik kodeks", "ma'muriy kodeks","javobgarlikka qaramaydi"],
        "correct": 2
    },
    {
        "question": "Xuquqning ma'lum bir soxasiga taaluqli konunlar to'plami:",
        "options": ["nizom", "kodeks", "yuriqnoma", "qoida","qaror"],
        "correct": 1
    },
    {
        "question": "Ekspertning xuquq va majburiyatlari qayd etilgan O'zR.JPK moddasi:",
        "options": ["67", "68", "70", "72","86"],
        "correct": 1
    },    {
        "question": "O'lim kategoriyasini aniqlash kimning tasarrufiga kiradi:",
        "options": ["sud-tibbiy ekspert", "sud-tergov organlari", "patalogoanatom", "uchastka vrachi","uchastka militsioneri"],
        "correct": 0
    },
    {
        "question": "O'zbekiston Respublikasi Kostitutsiyasining qaysi moddasida fuqarolarning malakali tibbiy yordam olish xuquqi kafolatlangan?",
        "options": ["40 modda", "37 modda", "39 modda", "41 modda","45 modda"],
        "correct": 0
    },
{
    "question": "'Fuqarolar sogligini saqlash xaqida'gi Qonunning qaysi moddasida sud-tibbiy ekspertiza belgilangan?",
    "options": ["39 modda", "37 modda", "38 modda", "40 modda","21 modda "],
    "correct": 0
},
{
    "question": "Ma'naviy zararda ko'zda tutiladigan azoblanish turi:",
    "options": ["ma'naviy va jismoniy", "ma'naviy", "jismoniy", "madaniy","iqtisodiy"],
    "correct": 0
},{
    "question": "Tibbiyot xodimlarning qilmishlari:",
    "options": ["jinoiy javobgarlikni yuzaga keltirmaydi", "jinoiy javobgarlikni yuzaga keltiradi", "ma'muriy javobgarlikni yuzaga keltiradi", "fuqaroviy javobgarlikni yuzaga keltiradi","intizomiy javobgarlikni yuzaga keltiradi"],
    "correct": 2
},{
    "question": "O'zbekiston Respublikasi 'Jinoyat Kodeksi'ning qaysi moddasida mansab soxtakorlik uchun javobgarlik ko'zda tutilgan?",
    "options": ["209 modda", "211 modda", "212 modda", "225 modda","221 modda"],
    "correct": 0
},
{
    "question": "O'zR. Konstitutsiyasining qaysi moddasida davlat fuqarolarining xuquq va erkinliklarini kafolatlangan?",
    "options": ["43 modda", "40 modda", "45 modda", "47 modda","50 modda"],
    "correct": 0
},
{
    "question": "'Fuqarolar sogligini saqlash xaqida'gi Qonunning qaysi moddasida bemor xuquqi bayon etilgan?",
    "options": ["24 modda", "18 modda", "21 modda", "27 modda","42 modda"],
    "correct": 0
},
{
    "question": "'Fuqarolar sogligini saqlash xaqida'gi Qonunning qaysi moddasida patologo-anatomik tekshiruv belgilangan?",
    "options": ["40 modda", "34 modda", "36 modda", "38 modda","22 modda"],
    "correct": 0
},
{
    "question": "'Iste'molchilar xuquqlarini ximoya etish xaqida'gi O'zbekiston Respublikasi Qonunning qaysi moddasida yetkazilgan  zarar uchun mulkiy javobgarlik ko'zda tutilgan",
    "options": ["20 modda", "18 modda", "19 modda", "22 modda","12 modda"],
    "correct": 0
},
{
    "question": "Mexnat qonunchiligida quyida keltirilgan jazo turlarining qaysilari ko'zda tutilmagan?",
    "options": ["qattiq xayfsan", "xayfsan", "mexnat shartnomasini bekor qilish", "qamoq jazosi","ogoxlantirish"],
    "correct": 3
},{
    "question": "Vrach xatosi bu:",
    "options": ["qilmish", "o'z-o'ziga ortiqcha ishonish", "evtanaziya", "qilmish xam emas jinoyat xam emas"],
    "correct": 3
},{
    "question": "O'zR Konstitutsiyasining fuqarolarning xuquq va erkinliklarining tengligi kafolatlangan moddasi?",
    "options": ["18 modda", "16 modda", "17 modda", "19 modda","21 modda"],
    "correct": 0
},{
    "question": "Oila-oila shifokorini tanlash xuquqiga egami?",
    "options": ["xa", "yo'q", "istisno xolatlarda", "litsenziyasi bo'lgan xolatlarda","bolalari betob bulgan xolatlarda"],
    "correct": 0
},{
    "question": "Xususiy tibbiy amaliyot bilan shugullanish xuquqini olish uchun lozim bo'lgan xujjatlar?",
    "options": ["tibbiyot instituti diplomi, faoliyat ko'rsatish uchun litsenziya", "tibbiyot instituti diplomi", "tibbiyot instituti diplomi, maxsus sertifikat", "ilmiy unvoni va toifasi bo'lgan xolatlarda","doimiy ro'xatda bo'lgan xolatda"],
    "correct": 0
},{
    "question": "'Iste'molchilar xuquqlarini ximoya etish xaqida'gi O'zbekiston Respublikasi Qonunining qaysi moddasida ma'naviy zarari qoplash tartibi keltirilgan?",
    "options": ["22 modda", "19 modda", "24 modda", "42 modda","91 modda"],
    "correct": 0
},
{
    "question": "Tibbiy amaliyotda baxtsiz xodisa:",
    "options": ["qilmish", "jinoyat", "xolatga ko'ra qilmish xam jinoyat xam bo'lishi mumkin", "o'z-o'ziga ortiqcha ishonish","evtanziya"],
    "correct": 0
},{
    "question": "Tibbiyot xodimlarining kasb xuquqbuzarliklari xolatlarida qanday turdagi sud-tibbiy ekspertiza tayinlanadi?",
    "options": ["komission", "10.11.1998", "26.04.1996", "09.11.1995","10.03.1996"],
    "correct": 0
},{
    "question": "Vrach bemorga kasallikning noxush oqibati xaqida ma'lum qilishi kerakmi?",
    "options": ["xa", "yo'q", "vrachning xoxishiga ko'ra", "ayrim xolatlarda","xammasi to'gri"],
    "correct": 0
},
{
    "question": "Tibbiy yordam ko'rsatishda yetkazilgan ma'naviy zarar xajmini kim aniqlaydi?",
    "options": ["sud", "bemor", "ekspertlar", "prokuror","advokat"],
    "correct": 0
},{
    "question": "'Vrach xatosi' iborasi birinchi marta kim tomonidan ko'llanilgan:",
    "options": ["N.I.Pirogov", "Gippokrat", "Avitsenna", "Bentam","Laroshfuko"],
    "correct": 0
},{
    "question": "Bemor roziligisiz tibbiy muolaja qilinishi mumkinmi?",
    "options": ["ayrim xolatlarda", "xa", "yo'q", "qarindoshlar iltimosiga ko'ra","muolaja puli to'langandan so'ng"],
    "correct": 0
},{
    "question": "Vrach qasamiyodi 'Fuqarolar sogligini saqlash xaqida'gi Qonunning qaysi moddasida keltirilgan?",
    "options": ["44 modda", "42 modda", "43 modda", "46 modda","40 modda"],
    "correct": 0
},{
    "question": "O‘zbekiston Respublikasining “Fuqarolik kodeksi”ning qaysi moddasida ma’naviy zararni qoplashning usullari va hajmini ko‘zda tutilgan?",
    "options": ["1022 modda","1019 modda", "1027 modda", "1091 modda", "1072 modda"],
    "correct": 1
},{
    "question": "Vrachning vijdonan adashishi — bu:",
    "options": ["vrach xatosi", "mansabga sovuqqonlik", "baxtsiz hodisa", "o‘z kasb vazifalarini lozim darajada bajarmaslik","kasbiy soxtakorlik"],
    "correct": 0
},{
    "question": "Sog‘liqni saqlash tizimiga taalluqli me’yoriy hujjatlarni ishlab chiqish kimning tasarrufiga kiradi?",
    "options": ["Sog‘liqni saqlash vazirligi", "Vazirlar Mahkamasi", "Joylardagi Davlat boshqaruv idoralari", "Adliya vazirligi","Ijtimoiy ta’minot vazirligi"],
    "correct": 0
},{
    "question": "14 yoshga to‘lmagan bemorlarning ota-onasi yoki qonuniy vakili bo‘lmagan holatlarda tibbiy yordam ko‘rsatish masalasini kim hal etadi?",
    "options": ["vrachlar konsiliumi", "navbatchi vrach", "stomatolog", "mahalla raisi","kasaba uyushmasi"],
    "correct": 0
},{
    "question": "Shifokor siri “Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi Qonunning qaysi moddasida keltirilgan?",##  41
    "options": ["45 modda", "42 modda", "46 modda", "47 modda","24 modda"],
    "correct": 0
},{
    "question": "O‘zbekiston Respublikasining “Ma’muriy huquqbuzarliklar to‘g‘risidagi Kodeks”ning qaysi moddasida davlat sanitariya idoralarining vakolatlari keltirilgan?",
    "options": ["257 modda", "243 modda ", "265 modda", "234 modda"],
    "correct": 0
},{
    "question": "O‘zbekiston Respublikasining “Jinoyat Kodeksi”ning qaysi moddasida tanosil kasalliklari yoki OITS tarqatganligi uchun javobgarlik ko‘zda tutilgan?",
    "options": ["113 modda", "112 modda", "115 modda", "265 modda","235 modda"],
    "correct": 0
},{
    "question": "Komission ekspertiza xulosasini kim baholaydi?",
    "options": ["ekspertiza tayinlagan idora","sud", "prokuror", "advokat", "jabrlanuvchi"],
    "correct": 0
},{
    "question": "Xususiy tibbiy amaliyot bilan shug‘ullanish uchun litsenziyani berish kimning tasarrufiga kiradi?",
    "options": ["Sog‘liqni saqlash vazirligi", "Vazirlar Mahkamasi", "Joylardagi Davlat boshqaruv idoralari", "Ijtimoiy ta’minot vazirligi","Adliya vazirligi"],
    "correct": 0
},{
    "question": "Muomalaga layoqatsiz deb topilgan bemorlarning qonuniy vakillari bo‘lmagan holatlarda tibbiy yordam ko‘rsatish masalasini kim hal etadi?",
    "options": ["vrachlar konsilium", "navbatchi vrach", "bosh vrach", "kasaba uyushmasi raisi","mahalla raisi"],
    "correct": 0
},{
    "question": "Tibbiy aralashuv natijasida yuzaga kelgan va vrach oldindan ko‘rishi va bartaraf etishi mumkin bo‘lmagan tasodifiy holatlar bilan bog‘liq noxush oqibat qanday nomlanadi:",
    "options": ["vrach xatosi", "baxtsiz hodisa", "o‘z kasb vazifalarini lozim darajada bajarmaslik", "sovuqqonlik","kasbiy soxtakorlik"],
    "correct": 1
},{
    "question": "O‘zbekiston Respublikasi “Jinoyat Kodeksi”ning qaysi moddasida kriminal abort uchun javobgarlik ko‘zda tutilgan?",
    "options": ["115 modda", "114 modda", "117 modda", "171 modda","141 modda"],
    "correct": 1
},{
    "question": "Tibbiy yordamni rad etish qanday rasmiylashtiriladi?",
    "options": ["bemorning yozma tasdiqi bilan", "notarius", "guvohlar ishtirokida tuzilgan dalolatnoma", "advokat","kasaba uyushmasi"],
    "correct": 0
},{
    "question": "Tibbiy yordam ko‘rsatishda etkazilgan zararni qoplash haqidagi ish kim tomonidan ko‘rib chiqiladi?",
    "options": ["fuqarolik ishlari bo‘yicha sudlar", "xo‘jalik sudlari", "prokuratura", "jinoyat ishlari bo‘yicha sudlar"," advokatlar"],
    "correct": 0
},{
    "question": "'Deontologiya' tushunchasi kim tomonidan taklif etilgan?",
    "options": ["Bentam", "Gippokrat", "Laroshkufo", "Avdeev","Pirogov"],
    "correct": 0
},{
    "question": "O‘zbekiston Respublikasi “Jinoyat Kodeksi”ning qaysi moddasida kasbiy vazifasini lozim darajada bajarmaganligi uchun javobgarlik ko‘zda tutilgan?",
    "options": ["116 modda", "117 modda", "118 modda", "181 modda","161 modda"],
    "correct": 0
},{
    "question": "Yetkazilgan zararni qoplash vrachni ma’muriy jazodan ozod etadimi?",
    "options": ["yo'q", "xa", "qisman", "ayrim holatlarda","ikkilanaman"],
    "correct": 0
},{
    "question": "Xodim asosiy ishi va uning vaqtidan tashqari haq to‘lanadigan boshqa ish bilan ham shug‘ullanadi. Bu:",
    "options": ["o‘rindoshlik", "lavozimni qo‘shib olib borish", "o‘rinbosarlik", "muovinlik","raislik"],
    "correct": 0
},{
    "question": "O‘zbekiston Respublikasi “Jinoyat Kodeksi”ning qaysi moddasida xavf ostida qoldirganligi uchun javobgarlik ko‘zda tutilgan?",
    "options": ["117 modda", "115 modda", "119 modda", "151 modda","171 modda "],
    "correct": 0
},{
    "question": "O‘z.R. Konstitutsiyasining qaysi moddasida fuqarolarning malakali tibbiy yordam olish huquqi kafolatlangan?",
    "options": ["37 modda", "39 modda", "40 modda", "41 modda"],
    "correct": 2
},{
    "question": "O‘z.R. Konstitutsiyasining qaysi moddasida fuqarolarning huquq va erkinliklari kafolatlangan?",
    "options": ["40 modda", "43 modda", "45 modda", "47 modda"],
    "correct": 1
},{
    "question": "Fuqarolarning teng huquqli va erkinligi to‘g‘risidagi O‘z.R. Konstitutsiyasining moddasi?",
    "options": ["16 modda", "17 modda", "18 modda", "19 modda"],
    "correct": 2
},{
    "question": "Xususiy tibbiy amaliyot bilan shug‘ullanish uchun litsenziyalarni berish kimning vakolatiga mansub?",
    "options": ["O‘z.R. Vazirlar Mahkamasining", "O‘z.R. Sog‘liqni saqlash vazirligining", "Joylardagi davlat hokimiyati idoralarining"],
    "correct": 1
},{
    "question": "Xususiy klinikalar Sog‘liqni saqlash tizimiga kiradimi?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida fuqarolarning sog‘lig‘ini saqlash huquqi kafolatlangan?",
    "options": ["11 modda", "13 modda", "15 modda", "17 modda"],
    "correct": 1
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida fuqarolarning tibbiy-ijtimoiy yordam olish huquqi kafolatlangan?",
    "options": ["10 modda", "12 modda", "14 modda", "16 modda"],
    "correct": 3
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida oila salomatligini saqlash masalasi ko‘rsatilgan?",
    "options": ["18 modda", "23 modda", "24 modda", "27 modda"],
    "correct": 0
},{
    "question": "Oila oilaviy vrach tanlash huquqiga egami?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "Bemorda davolash muassasasini tashlash huquqiga egami?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "SBemorga kasallikning noqulay prognozi to‘g‘risida xabar berish kerakmi?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "Bemorga roziligisiz tibbiy aralashuv mumkinmi?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 2
},{
    "question": "14 yoshga to‘lmaganlarga ularning ota-onalari yoki qonuniy vakillari bo‘lmagan holatda tibbiy aralashuv to‘g‘risidagi qaror kim tomonidan hal etiladi?",
    "options": ["vrachlar konsiliumi", "navbatchi vrach", "bosh vrach"],
    "correct": 0
},{
    "question": "Muomalaga layoqatsiz deb topilgan shaxslarga tibbiy aralashuv to‘g‘risidagi qaror kim tomonidan hal etiladi?",
    "options": ["vrachlar konsiliumi", "navbatchi vrach", "bosh vrach"],
    "correct": 0
},{
    "question": "Tibbiy aralashuvni rad etish qanday rasmiylashtiriladi?",
    "options": ["notarius tomonidan", "guvohlar ishtirokida dalolatnoma tuzish bilan", "bemorning yozma tasdiqlashi bilan"],
    "correct": 2
},{
    "question": "Sanitariya-gigiyena va epidemiyaga qarshi choralar birlamchi tibbiy yordamga kiradimi?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "Fuqarolar xususiy davolash muassasalarida shoshilinch tibbiy yordam olish huquqiga egami?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "Ixtisoslashgan tibbiy yordam ko‘rsatiladi:",
    "options": ["barcha klinik shifoxonalarda", "maxsus litsenziyaga ega bo‘lgan shifoxonalarda", "barcha yirik korxonalarda"],
    "correct": 1
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida vaqtinchalik mehnatga layoqatsizlik ekspertizasi belgilangan?",
    "options": ["34 modda", "35 modda", "36 modda", "39 modda"],
    "correct": 1
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida tibbiy-mehnat ekspertizasi belgilangan?",
    "options": ["34 modda", "37 modda", "39 modda", "41 modda"],
    "correct": 1
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida harbiy-tibbiy ekspertizasi belgilangan?",
    "options": ["37 modda", "38 modda", "39 modda", "40 modda"],
    "correct": 1
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida sud-tibbiy ekspertiza ko‘rsatilgan?",
    "options": ["37 modda", "38 modda", "39 modda", "40 modda"],
    "correct": 2
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida patologoanatomik tekshiruv ko‘rsatilgan?",
    "options": ["34 modda", "36 modda", "38 modda", "40 modda"],
    "correct": 3
},{
    "question": "Xususiy tibbiy amaliyot bilan shug‘ullanish uchun nimalar zarur?",
    "options": ["tibbiyot instituti diplomi", "tibbiyot instituti diplomi va maxsus sertifikat", "tibbiyot instituti diplomi va faoliyat turi uchun litsenziya"],
    "correct": 2
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida vrach qasamyodi keltirilgan?",
    "options": ["42 modda", "43 modda", "44 modda", "46 modda"],
    "correct": 2
},{
    "question": "“Fuqarolar sog‘lig‘ini saqlash to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida vrach siri shartlari keltirilgan?",
    "options": ["42 modda", "45 modda", "46 modda", "47 modda"],
    "correct": 1
},{
    "question": "Zararni o‘rnini qoplash vrachni jinoyat javobgarligidan ozod etadimi?",
    "options": ["xa", "yo'q", "qisman", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "Vrach siri hisoblangan ma’lumot belgilangan tartibda etkazilgan shaxslar vrach bilan bir xilda javobgarlikka egami?",
    "options": ["xa", "yo'q", "qisman", "faqat ayrim xolatlarda"],
    "correct": 0
},{
    "question": "Vrach xatosi — bu:",
    "options": ["qilmish","jinoyat","holatga ko‘ra jinoyat ham emas, qilmish ham emas"],
    "correct": 2
},{
    "question": "Tibbiyot amaliyotida baxtsiz hodisa:",
    "options": ["qilmish","jinoyat","holatga ko‘ra jinoyat ham bo‘lishi mumkin, qilmish ham"],
    "correct": 0
},{
    "question": "Yatrogen kasallik — bu:",
    "options": ["qilmish", "jinoyat", "holatga ko‘ra jinoyat ham bo‘lishi mumkin, qilmish ham"],
    "correct": 2
},{
    "question": "“Vrach xatosi” so‘zi birinchi marta kim tomonidan qo‘llanilgan?",
    "options": ["Gippokrat", "Ibn Sino", "N.I. Pirogov"],
    "correct": 2
},{
    "question": "Vrachning vijdonan adashishi — bu:",
    "options": ["Lavozimiga sovuqqonlik", "vrach xatosi", "baxtsiz hodisa"],
    "correct": 1
},{
    "question": "Hozirgi vaqtda “Vrach xatosi” tushunchasi kim tomonidan kiritilgan?",
    "options": ["N.I. Pirogov", "I.P. Pavlov", "I.V. Davydovskiy"],
    "correct": 2
},{
    "question": "Tibbiy aralashuv natijasida yuzaga kelgan va tasodifiy sharoit bilan bog‘liq bo‘lgan,\
    ammo kelib chiqishini vrach oldindan bila olmagan yoki uni bartaraf etish imkoni bo‘lmagan noxush oqibat qanday ataladi?",
    "options": ["vrach siri", "baxtsiz hodisa", "o‘z vazifalarini lozim darajada bajarmaslik"],
    "correct": 1
},{
    "question": "“Deontologiya” iborasini kim taklif etgan?",
    "options": ["Gippokrat", "Laroshfuko", "Bentam", "Dekart"],
    "correct": 2
},{
    "question": "“Eutanaziya” tushunchasini kim taklif etgan?",
    "options": ["N. Byush", "A. Pare", "F. Bekon", "I. Bentam"],
    "correct": 2
},{
    "question": "Aktiv eutanaziyaga qonunchilikda ruxsat etilganmi?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 1
},{
    "question": "Passiv eutanaziyaga qonunchilikda ruxsat etilganmi",
    "options": ["xa", "yo'q", "ba’zi turlari"],
    "correct": 2
},{
    "question": "Davolash imkoni bo‘lmagan kasallik bilan og‘rigan bemor hayotini saqlab qolish va uzaytirishda. Bu:",
    "options": ["aktiv eutanaziya", "ortotanaziya", "distanaziya"],
    "correct": 2
},{
    "question": "Dori moddalari bilan jismoniy va ruhiy azoblarni yengillashtirish. Bu:",
    "options": ["ortotanaziya", "medikotanaziya", "distanaziya"],
    "correct": 1
},{
    "question": "Og‘ir kasallangan bemorning hayotini maksimal darajada uzaytirish. Bu:",
    "options": ["ortotanaziya", "medikotanaziya", "distanaziya"],
    "correct": 2
},{
    "question": "Qonunchilikda hayotligida roziligisiz yoki uning qarindoshlarining roziligisiz o‘limidan so‘ng ichki a’zolarini olishga ruxsat etilganmi?",
    "options": ["xa", "yo'q", "istisno xolatlarda", "faqat juft a'zolar"],
    "correct": 1
},{
    "question": "Ma’naviy zararda quyidagi azoblanishlar farqlanadi:",
    "options": ["ma’naviy", "jismoniy", "ma’naviy va jismoniy"],
    "correct": 2
},{
    "question": "“Iste’molchilar huquqini himoya qilish to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida yetkazilgan zararga mulkiy javobgarlik keltirilgan?",
    "options": ["18 modda", "19 modda", "20 modda"],
    "correct": 2
},{
    "question": "“Iste’molchilar huquqini himoya qilish to‘g‘risida”gi O‘z.R. qonunning qaysi moddasida ma’naviy zararga to‘lov nazarda tutilgan?",
    "options": ["19 modda", "22 modda", "24 modda"],
    "correct": 1
},{
    "question": "Tibbiy yordam ko‘rsatishda yetkazilgan ma’naviy zarar hajmini kim aniqlaydi?",
    "options": ["pasient", "ekspertlar komissiyasi", "sud"],
    "correct": 2
},{
    "question": "O‘z.R. Fuqarolik kodeksining qaysi moddasida ma’naviy zararning hajmi va o‘rnini qoplash usullari keltirilgan?",
    "options": ["1019 modda", "1022 modda", "1027 modda"],
    "correct": 1
},{
    "question": "Vrach bemorga yetkazilgan ma’naviy zararni o‘rnini qoplash to‘g‘risida da’vo qilishi mumkinmi?",## 104
    "options": ["xa ", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},{
    "question": "O‘z.R. Ma’muriy kodeksining qaysi moddasida davlat sanitariya nazorati organlarining vakolatlari keltirilgan?",
    "options": ["243 modda", "257 modda", "265 modda"],
    "correct": 1
},{
    "question": "O‘z.R. Jinoyat kodeksining qotillik haqidagi moddasi:",
    "options": ["97 modda", "102 modda", "104 modda"],
    "correct": 0
},{
    "question": "O‘z.R. Jinoyat kodeksining xavf qoldirganligi uchun javobgarlikni ko‘zda tutuvchi moddasi:",
    "options": ["115 modda", "117 modda", "119 modda"],
    "correct": 1
},{
    "question": "O‘z.R. Jinoyat kodeksining inson a’zolari va to‘qimalarini olganligi uchun javobgarlikni ko‘zda tutuvchi moddasi:",
    "options": ["130 modda", "132 modda", "133 modda"],
    "correct": 2
},{
    "question": "O‘z.R. Jinoyat kodeksining mansabga sovuqqonlik uchun javobgarlikni ko‘zda tutuvchi moddasi:",
    "options": ["203 modda", "206 modda", "207 modda"],
    "correct": 2
},{
    "question": "O‘z.R. Jinoyat kodeksining pora olganligi uchun javobgarlikni ko‘zda tutuvchi moddasi:",
    "options": ["210 modda", "212 modda", "214 modda", "211 modda"],
    "correct": 0
},{
    "question": "O‘z.R. Jinoyat kodeksining yolg‘on guvohlik berganligi uchun javobgarlikni ko‘zda tutuvchi moddasi:",
    "options": ["236 modda", "238 modda", "242 modda"],
    "correct": 1
},{
    "question": "O‘z.R. Jinoyat kodeksining dastlabki tergov sirlarini oshkor qilganligi uchun javobgarlikni ko‘zda tutuvchi moddasi:",
    "options": ["237 modda", "239 modda", "241 modda"],
    "correct": 1
},{
    "question": "O‘z.R. Jinoyat kodeksining jinoyat protsessida o‘ziga yuklatilgan burchini bajarishdan bosh tortganligi uchun javobgarligi ko‘zda tutilgan moddasi:",
    "options": ["240 modda", "242 modda", "244 modda"],
    "correct": 0
},{
    "question": "Tibbiyot xodimlarining kasb huquq buzarligi holatlarida qanday turdagi sud-tibbiy ekspertiza tayinlanadi?",
    "options": ["qayta", "komission", "kompleks"],
    "correct": 1
},{
    "question": "O‘zbekiston Respublikasi shifokorning qasamyodi matnida tibbiyotning qaysi atoqli namoyandalarining nomi keltirilgan?",
    "options": ["Gippokrat", "Ibn Sino", "Asklepiy", "Farobiy"],
    "correct": 1
},{
    "question": "O‘zbekiston Respublikasi Vazirlar Mahkamasining qarorida qaysi kasalliklar bo‘yicha nikohdan o‘tuvchilar tibbiy tekshiruvdan o‘tishi kerak?",
    "options": ["ruhiy kasalliklar", "narkologik kasalliklar", "sifilis", "tuberkulyoz","OITS"],
    "correct": 4
},{
    "question": "Murda chirishi boshlanadi?",
    "options": ["miyada", "oshqozonda", "o‘pkada", "o‘g‘on ichakda"],
    "correct": 3
},{
    "question": "Muzlagan murda eriganddan so‘ng tekshiriladi. Bunda murda dog‘lari rangi?",
    "options": ["ko‘kimtir binafsha", "pushti qizil", "kul rang ko‘kimtir"],
    "correct": 1
},{
    "question": "Yarimsimon shilinmalar aksariyat holatlarda etkaziladi:",
    "options": ["o‘tkir jismlar bilan", "inson tirnoqlari bilan", "o‘tkir jismlar bilan", "inson tishlari bilan"],
    "correct": 1
},{
    "question": "14 yoshga to‘lmagan bemorlarning ota-onasi bilan qonuniy vakili bo‘lmagan holatlarda tibbiy yordam ko‘rsatish masalasini kim hal etadi?",
    "options": ["vrachlar konsiliumi", "navbatchi vrach", "stomatolog", "mahalla raisi","kasaba uyushmasi"],
    "correct": 0
},{
    "question": "Shifokor siri “Fuqarolar sog‘lig‘ini saqlash haqida”gi Qonunning qaysi moddasida keltirilgan?",
    "options": ["45 modda", "42 modda", "46 modda", "47 modda","24 modda"],
    "correct": 0
},{
    "question": "O‘zbekiston Respublikasining “Ma’muriy huquqbuzarliklar to‘g‘risida”gi kodeksining qaysi moddasida davlat sanitariya idoralarining vakolatlari keltirilgan?",
    "options": ["257 modda", "243 modda", "265 modda", "255 modda","234 modda"],
    "correct": 0
},{
    "question": "O‘zbekiston Respublikasining “Jinoyat kodeksi”ning qaysi moddasida tanosil kasalliklari yoki OITS tarqatganligi uchun javobgarlik ko‘zda tutilgan?",
    "options": ["113 modda", "112 modda", " 115 modda", "265 modda","235 modda"],
    "correct": 0
},{
    "question": "Komission ekspertiza xulosasini kim baholaydi?",
    "options": ["ekspertiza tayinlagan idora","sud", "prokuror", "advokat", "jabrlanuvchi"],
    "correct": 0
},{
    "question": "Xususiy tibbiy amaliyot bilan shug‘ullanish uchun litsenziya berish kimning tasarrufiga kiradi?",
    "options": ["Sog‘liqni saqlash vazirligi", "Vazirlar Mahkamasi", "Joylardagi Davlat boshqaruv idoralari", "Ijtimoiy ta’minot vazirligi","Adliya vazirligi"],
    "correct": 0
},{
    "question": "Muomalaga layoqatsiz deb topilgan bemorlarning qonuniy vakillari bo‘lmagan holatlarda tibbiy yordam ko‘rsatish masalasini kim hal etadi?",
    "options": ["vrachlar konsiliumi", "navbatchi vrach", "bosh vrach", "kasaba uyushmasi","mahalla raisi"],
    "correct": 0
},{
    "question": "Tibbiy aralashuv natijasida yuzaga kelgan va vrach oldindan ko‘rishi va bartaraf etishi mumkin bo‘lmagan tasodifiy holatlar bilan bog‘liq noxush oqibat qanday nomlanadi?",
    "options": ["vrach xatosi", "baxtsiz hodisa", "o‘z kasb vazifalarini lozim darajada bajarmaslik", "sovuqqonlik","kasbiy soxtakorlik"],
    "correct": 1
},{
    "question": "O‘zbekiston Respublikasi “Jinoyat Kodeksi”ning qaysi moddasida kriminal abort uchun javobgarlik ko‘zda tutilgan?",
    "options": ["115 modda", "114 modda", "117 modda","171 modda","141 modda"],
    "correct": 1
},
{
    "question": "Tibbiy yordamni rad etish qanday rasmiylashtiriladi?",
    "options": ["bemorning yozma tasdiqi bilan", "notarius", "guvohlar ishtirokida", "advokat","kasaba uyushmasi"],
    "correct": 0
},
{
    "question": "Tibbiy yordam ko‘rsatishda yetkazilgan zararni qoplash haqidagi ish kim tomonidan ko‘rib chiqiladi?",
    "options": ["fuqarolik ishlari bo‘yicha sudlar", "xo‘jalik sudlari", "prokuratura", "jinoyat ishlari bo‘yicha sudlar","advokatlar"],
    "correct": 0
},
{
    "question": "“Deontologiya” tushunchasi kim tomonidan taklif etilgan?",
    "options": ["Bentam", "Gippokrat", "Laroshfuko", "Avdeev","Pirogov"],
    "correct": 0
},
{
    "question": "O‘zbekiston Respublikasi “Jinoyat Kodeksi”ning qaysi moddasida kasbiy vazifasini lozim darajada bajarmaganligi uchun javobgarlik ko‘zda tutilgan?",
    "options": ["116 modda", "117 modda", "118 modda", "181 modda","161 modda"],
    "correct": 0
},
{
    "question": "Yetkazilgan zararni qoplash vrachni ma’muriy jazodan ozod etadimi?",
    "options": ["yo'q", "xa", "qisman", "ayrim xolatlarda","ikkilanaman"],
    "correct": 0
},
{
    "question": "Xodim asosiy ishi va uning vaqtidan tashqari haq to‘lanadigan boshqa ish bilan ham shug‘ullanadi. Bu:",
    "options": ["o‘rindoshlik", "lavozimni qo‘shib olib borish", "o‘rinbosarlik", "muovinlik","raislik"],
    "correct": 0
},
{
    "question": "O‘zbekiston Respublikasi “Jinoyat Kodeksi”ning qaysi moddasida xavf ostida qoldirganligi uchun javobgarlik ko‘zda tutilgan?",
    "options": ["117 modda", "115 modda", "119 modda", "151 modda","171 modda"],
    "correct": 0
},
{
    "question": "O‘z.R. Konstitutsiyasining qaysi moddasida fuqarolarning malakali tibbiy yordam olish huquqi kafolatlangan?",
    "options": ["37 modda", "39 modda", "40 modda", "41 modda"],
    "correct": 2
},
{
    "question": "O‘z.R. Konstitutsiyasining qaysi moddasida fuqarolarning huquq va erkinliklari kafolatlangan?",
    "options": ["40 modda", "43 modda", "45 modda", "47 modda"],
    "correct": 1
},
{
    "question": "Fuqarolarning teng huquqli va erkinligi to‘g‘risidagi O‘z.R. Konstitutsiyasining moddasi?",
    "options": ["16 modda", "17 modda", "18 modda", "19 modda"],
    "correct": 2
},
{
    "question": "Xususiy tibbiy amaliyot bilan shug‘ullanish uchun litsenziyalarni berish kimning vakolatiga mansub?",
    "options": ["O‘z.R. Vazirlar Mahkamasining", "O‘z.R. Sog‘liqni saqlash vazirligining", "Joylardagi davlat hokimiyati idoralarining"],
    "correct": 1
},
{
    "question": "Xususiy klinikalar Sog‘liqni saqlash tizimiga kiradimi?",
    "options": ["xa", "yo'q", "ayrim xolatlarda"],
    "correct": 0
},
{
    "question": "Biologik kelib chiqishga ega bo‘lmagan ashyoviy dalillarga kiradi:",
    "options": ["kiyimlar", "so‘laklar", "qon", "sperma"],
    "correct": 0
},
{
    "question": "Qanday hollarda sud-tibbiy tekshiruv o‘tkazilmaydi?",
    "options": ["tirik shaxsning kimligini aniqlashda", "o‘lim sababini aniqlashda", "sog‘liq holatiga baho berilganda"],
    "correct": 0
},
{
    "question": "Majburiy sud tibbiy ekspertizalarga kiradi:",
    "options": ["sud-tibbiy ekspertiza", "kriminalistik ekspertiza", "buxgalterlik ekspertizasi", "yozuv ekspertizasi"],
    "correct": 0
},
{
    "question": "Sud-tibbiy ekspertiza bo‘lmaydi:",
    "options": ["ikkilamchi", "birikma", "qayta", "komission"],
    "correct": 0
},
{
    "question": "Sud-tibbiy ekspert bo‘lib jalb qilinadi:",
    "options": ["sud-tibbiy ekspertiza katta hamshirasi", "sud-tibbiy ekspert", "pediatriya fakultetini bitirgan vrach", "davolash ishini bitirgan vrach mutaxasis"],
    "correct": 0
},
{
    "question": "Sud-tibbiy ekspert nimani qilish man etiladi:",
    "options": ["ekspertiza predmetiga taalluqli shubhalanuvchi va guvohlarni so‘roq qilish", "ish materiallari bilan tanishish", "soroqda qatnashish", "qo'shimcha materiallarni so'rash"],
    "correct": 0
},
    {
        "question": "Sud-tibbiy eksperti majbur emas:",
        "options": ["Jabrlanuvchi yoki guvohlashtirilgan shaxs chaqiruviga binoan sudga borish", "prokuror, sud, tergovchi chaqiruviga binoan kelishi", "qo'yilgan savollarga holisona javob berish", "ekspert xulosasini yozish"],
        "correct": 0
    },
{
    "question": "Qo‘shimcha ekspertiza o‘tkaziladi:",
    "options": ["birlamchi ekspertiza to‘liq bo‘lmagan hollarda", "sud-tibbiy ekspertiza to'griligiga shubxa bo'lganida", "birlamchi sud-tibbiy tekshiruv asoslanmaganida", "birlamchi ekspert xulosasi noto'gri bo'lganida"],
    "correct": 0
},
{
    "question": "Qayta ekspertiza tayinlanadi:",
    "options": ["sud-tibbiy ekspertiza to‘g‘riligiga shubha bo‘lganida", "birlamchi ekspertiza to'liq bo'lmagan xollarda", "birlamchi sud-tibbiy tekshiruv asoslanmaganida", "vrach xatosi xolatlarida"],
    "correct": 0
},
    {
        "question": "Murda sud-tibbiy tekshiruvlari quyidagilarga asosan o‘tkaziladi:",
        "options": ["tergovchi qarori", "uchastka terapevti yo'llanmasi", "tez tibbiy yordam signal varaqasi", "bosh shifokor yo'llanmasi"],
        "correct": 0
    },
    {
    "question": "Qanday hujjatlar sud-tibbiy tekshiruv ob’ektlari bo‘la olmaydi:",
    "options": ["tibbiy hujjatlarning nusxalari", "jinoiy ish materiallari", "kasalning individual ambklator kartasi", "statsionar kasalning individual kartasi"],
    "correct": 0
},
{
    "question": "Sud-tibbiy ekspertiza ob’ekti bo‘lishi mumkin:",
    "options": ["tirik shaxs", "murda", "tibbiy hujjatlar"],
    "correct": 1
},
    {
        "question": "Sud-tibbiy eksperti quyidagi tergov jarayonlarida ishtirok eta olmaydi:",
        "options": ["shaxsan o'zi shubxalanuvchi yoki jabrlanuvchini so'row qilish", "tergov eksperimentida ishtirok etish", "voqea sodir bo'lgan joyini ko'zda kechirish"],
        "correct": 0
    },
    {
    "question": "Ekspertiza qilishdan bosh tortishi mumkin bo‘lgan:",
    "options": ["ishda ekspert sifatida ishtirok etgan bo'lsa ", "agar u shubxalanuvchi yoki guvoxlantiriluvchidan kandaydir bog'liqlik bo'lsa", "agar uning malakasi yetmasa", "agar uning guvoxlantiruvchiga yoki ayblanuvchiga qarindoshligi aniqlanmasa"],
    "correct": 3
},
{
    "question": "Qaysi hollarda ekspert ekspertiza qilishdan bosh tortishi mumkin:",
    "options": ["agar uning malakasi yetmasa", "agar sud-tibbiy tekshiruvga jinoiy ish materiallari berilmagan bolsa", "agar sud-tibbiy ekspertizaga barcha tibbiy xujjatlar keltirilgan bo'lsa", "agar sud-tibbiy tekshiruvni tayinlagan shaxs sud-tibbiy tekshiruvda ishtirok etmagan bo'lsa"],
    "correct": 0
},
    {
        "question": "Tan jarohatining og‘irlik darajasini aniqlash kriteriyasiga kirmaydi:",
        "options": ["Anogironlik guruxi", "xayot uchun xafli", "sogliqni buzilish davomiyligi", "turgun sogliqni buzilish foizi"],
        "correct": 0
    },
{
    "question": "O‘rta darajadagi tan jarohatiga kirmaydi:",
    "options": ["a'zoni qisman yo'qolishi", "xayot uchun xafning yo'qligi", "ish faoliyatinign 10dan 33% gacha turgun yo'qolishi", "21 kundan ortiq bo'lgan sogliqni buzilish xolati"],
    "correct": 1
},
{
    "question": "Tan jarohatlarining og‘irlik darajasini quyidagilar mavjud bo‘lsa aniqlash mumkin:",
    "options": ["qandaydir tan-jaroxatlar", "terining qizarishi", "terida toshmalarning bo'lishi", "qandaydir tan-jaroxatlarining yo'qligi va tibbiy xujjatlarning mavjudligi"],
    "correct": 0
},
    {
        "question": "Qanday hollarda kalla suyaklarining jarohatlari og‘ir tan jarohatlari kabi baholanmaydi:",
        "options": ["tashqi suyak plastinkasining chegaralangan (izolyatsiyalangan) sinishi", "ichki suyak plastinkasining chegaralangan (izolyatsiyalangan) sinishi", "tepa suyagning botgan sinishi", "kalla gumbazning teshilib sinishi"],
        "correct": 1
    },
{
    "question": "Savol matni",
    "options": ["A", "B", "C", "D"],
    "correct": 1
},

]





import threading
from flask import Flask

app = Flask(__name__)

@app.route('/')
def health():
    return 'OK', 200

def run_flask():
    app.run(host='0.0.0.0', port=8080)

# Flask ni alohida threadda ishga tushirish
flask_thread = threading.Thread(target=run_flask)
flask_thread.daemon = True
flask_thread.start()

# Botingizni polling bilan ishga tushirish
# application.run_polling()  ← shu qator oxirida bo'lsin

# Foydalanuvchi sessiyalari
user_sessions = {}


def send_next_question(chat_id):
    if chat_id not in user_sessions:
        user_sessions[chat_id] = []

    remaining = [
        i for i in range(len(questions))
        if i not in user_sessions[chat_id]
    ]

    if not remaining:
        markup = ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(KeyboardButton("🔄 Qayta boshlash"))

        bot.send_message(
            chat_id,
            "✅ Test tugadi!\n\nQayta ishlash uchun tugmani bosing.",
            reply_markup=markup
        )
        return

    question_index = random.choice(remaining)
    user_sessions[chat_id].append(question_index)

    q = questions[question_index]

    bot.send_poll(
        chat_id=chat_id,
        question=q["question"],
        options=q["options"],
        type="quiz",
        correct_option_id=q["correct"],
        is_anonymous=False
    )


@bot.message_handler(commands=["start"])
def start(message):
    user_sessions[message.chat.id] = []

    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("🚀 Testni boshlash"))

    bot.send_message(
        message.chat.id,
        "Salom!\nTestni boshlash uchun tugmani bosing.",
        reply_markup=markup
    )


@bot.message_handler(func=lambda m: m.text in ["🚀 Testni boshlash", "🔄 Qayta boshlash"])
def begin_test(message):
    user_sessions[message.chat.id] = []
    send_next_question(message.chat.id)


@bot.poll_answer_handler()
def handle_poll_answer(poll_answer):
    user_id = poll_answer.user.id

    try:
        send_next_question(user_id)
    except:
        pass


print("Bot ishga tushdi...")
bot.infinity_polling(skip_pending=True)

