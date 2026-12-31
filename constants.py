LITURGY_YEAR = "b" # just gonna hard code this since it changes not by year, but during advent

# try liturgy year, then a (since lagumisa uses a for special mass) then p for perayaan
TRIES = [LITURGY_YEAR, "a", "p"]
FILENAMES = ["responsorial_psalm.png", "gospel_acclamation.png"] 
# for readings, how many letters per slide approximately
SLIDE_CONTENT_THRESHOLD = 300

NUM_TO_MONTH_ID = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]

UNIVERSALIS_BASE_URL = "https://universalis.com/australia.brisbane/"
LAGUMISA_BASE_URL = "https://www.lagumisa.web.id/lagumz.php?&f="
IMANKATOLIK_BASE_URL = "https://imankatolik.or.id" # e.g. https://imankatolik.or.id/kalender.php?b=11&t=2025

# slide layouts index
BIRTHDAY_LAYOUT = 0
FIRST_READING_LAYOUT = 1
SECOND_READING_LAYOUT = 2
GOSPEL_LAYOUT = 3
PSALM_LAYOUT = 4
PSALM2_LAYOUT = 5
GOSPEL_ACCLAMATION_LAYOUT = 6
WARNING_LAYOUT = 7

# placeholders index
BIRTHDAY_PLACEHOLDER = 10

FIRST_READING_VERSES = 12
FIRST_READING_INDO = 10
FIRST_READING_EN = 11

SECOND_READING_VERSES = 12
SECOND_READING_INDO = 10
SECOND_READING_EN = 11

GOSPEL_VERSES = 12
GOSPEL_INDO = 10
GOSPEL_EN = 11

PSALM_VERSES = 10
PSALM1_IMAGE = 11

PSALM2_TEXT_INDO = 11
PSALM2_TEXT_EN = 12

GOSPEL_ACCLAMATION_IMAGE = 10
GOSPEL_ACCLAMATION_TEXT_INDO = 11
GOSPEL_ACCLAMATION_TEXT_EN = 12
GOSPEL_ACCLAMATION_VERSE = 13

WARNING_TEXT = 10

ABBREVS = {'Kej': 'Kejadian', 'Kel': 'Keluaran', 'Ima': 'Imamat', 'Bil': 'Bilangan', 'Ula': 'Ulangan', 'Ul': 'Ulangan', 'Yos': 'Yosua', 'Hak': 'Hakim-hakim', 'Rut': 'Rut', '1Sam': '1 Samuel', '2Sam': '2 Samuel', '1Raj': '1 Raja-raja', '2Raj': '2 Raja-raja', '1Taw': '1 Tawarikh', '2Taw': '2 Tawarikh', 'Ezr': 'Ezra', 'Neh': 'Nehemia', 'Est': 'Ester', 'Ayu': 'Ayub', 'Maz': 'Mazmur', 'Ams': 'Amsal', 'Pengk': 'Pengkotbah', 'Kid': 'Kidung Agung', 'Yes': 'Yesaya', 'Yer': 'Yeremia', 'Rat': 'Ratapan', 'Yeh': 'Yehezkiel', 'Dan': 'Daniel', 'Hos': 'Hosea', 'Yoe': 'Yoel', 'Amo': 'Amos', 'Oba': 'Obaja', 'Yun': 'Yunus', 'Mik': 'Mikha', 'Nah': 'Nahum', 'Hab': 'Habakuk', 'Zef': 'Zefanya', 'Hag': 'Hagai', 'Zak': 'Zakharia', 'Za': 'Zakharia', 'Mal': 'Maleakhi', 'Mat': 'Matius', 'Mar': 'Markus', 'Luk': 'Lukas', 'Yoh': 'Yohanes', 'Kis': 'Kisah', 'Rom': 'Roma', 'Rm': 'Roma', '1Kor': '1 Korintus', '2Kor': '2 Korintus', 'Gal': 'Galatia', 'Ef': 'Efesus', 'Fili': 'Filipi', 'Kol': 'Kolose', '1Tes': '1 Tesalonika', '2Tes': '2 Tesalonika', '1Tim': '1 Timotius', '2Tim': '2 Timotius', 'Tit': 'Titus', 'File': 'Filemon', 'Ibr': 'Ibrani', 'Yak': 'Yakobus', '1Ptr': '1 Petrus', '2Ptr': '2 Petrus', '1Yoh': '1 Yohanes', '2Yoh': '2 Yohanes', '3Yoh': '3 Yohanes', 'Yud': 'Yudas', 'Wah': 'Wahyu', 'Tob': 'Tobit', 'Ydt': 'Yudit', '1Mak': '1 Makabe', '2Mak': '2 Makabe', 'Keb': 'Kebijaksanaan', 'Sir': 'Sirakh', 'Bar': 'Barukh', "Mzm": "Mazmur", "Flp": "Filipi", 'Why': 'Wahyu', 'Mrk': 'Markus'}

SENTINEL = object()