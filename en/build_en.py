"""Angol változat az index.html-ből: en/index.html, en/privacy.html, en/imprint.html.
Csak helyi fájlok, a docs/ (élő oldal) nem változik."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
src = open(os.path.join(root, 'index.html'), encoding='utf-8').read()

T = [
# head + header
('SparkGen Studio: hidegemail és LinkedIn leadgenerálás alvállalkozóként. Megkeresem a döntéshozókat, az értékesítőd megkapja az érdeklődőket, vállalt számmal.',
 'SparkGen Studio: cold email and LinkedIn lead generation as your subcontractor. I reach the decision-makers, your sales rep gets the interested leads, in a guaranteed number.'),
('aria-label="Fejezetek"', 'aria-label="Sections"'),
('>Együttműködés</a>', '>Working together</a>'), ('>Folyamat</a>', '>Process</a>'), ('>Extrák</a>', '>Extras</a>'),
('>Kinek szól</a>', '>Who it\'s for</a>'), ('<a href="#gyik">GYIK</a>', '<a href="#gyik">FAQ</a>'), ('>Kapcsolat</a>', '>Contact</a>'),
('lang="hu"', 'lang="en"'),
# hero
('Leadgenerálás B2B cégeknek, <span class="mark">garanciával.</span>', 'Lead generation for B2B companies, <span class="mark">guaranteed.</span>'),
('Hideg piacból érdeklődők, a te értékesítődnek. A célzástól az átadásig mindent én viszek.', 'Interested leads from a cold market, straight to your sales rep. I handle everything from targeting to handover.'),
('<b>Garancia, szerződésben:</b> ha a vállalt érdeklődőszám a határidőre nincs meg, folytatom, amíg össze nem jön.', '<b>Guaranteed in the contract:</b> if I don\'t deliver the agreed number of leads by the deadline, I keep working until I do.'),
('Sziasztok! Léna vagyok, és szabadúszóként cégeknek segítek növekedni. Alvállalkozóként felépítem és viszem a teljes hidegemailes leadgenerálási folyamatot, mint pre-sales szolgáltatás. Az érdeklődőket egyből átadom, így az értékesítőnek már csak a saját feladatára, a tárgyalásra és a zárásra kell fókuszálnia.',
 'Hi! I\'m Léna, a freelancer who helps companies grow. As your subcontractor, I build and run the whole cold email lead generation process as a pre-sales service. I hand interested leads over right away, so your sales rep can focus on their own job: negotiating and closing.'),
('Az érdeklődők számára garanciát vállalok, de pont ezért nem dolgozom mindenkivel. Megnézem a cégeteket, a célcsoportot és csak ezután adok ajánlatot.', 'I guarantee the number of leads, which is exactly why I don\'t work with everyone. I look at your company and your target group first, and only then make an offer.'),
('Van egy jó terméked, de döcög az értékesítés? <b>Adjunk neki szikrát.', 'Great product, but sales are stalling? <b>Let\'s give it a spark.'),
('Érdekes lehet? Írj az <a href="#irj">info@sparkgen.hu</a> email címre és 48 órán belül válaszolok.', 'Sounds interesting? Email <a href="#irj">info@sparkgen.hu</a> and I\'ll reply within 48 hours.'),
('aria-label="Példa: egy beérkező érdeklődő átadása"', 'aria-label="Example: handing over an incoming lead"'),
('<span>LinkedIn-üzenet</span><i>9. nap</i>', '<span>LinkedIn message</span><i>Day 9</i>'),
('<span>Email: tender utáni kapacitás</span><i>2. nap</i>', '<span>Email: capacity after the tender</span><i>Day 2</i>'),
('Új érdeklődő<span class="mini-time">ma, 10:42</span>', 'New lead<span class="mini-time">today, 10:42</span>'),
('Példa Péter', 'Peter Sample'),
('ügyvezető · gyártó cég, 120 fő', 'Managing Director · manufacturer, 120 employees'),
('„Igen, ez most pont téma nálunk, szeretném hallani a részleteket. Telefonszámom az aláírásomban.”', '“Yes, we\'re looking into exactly this right now, I\'d like to hear the details. My number is in my signature.”'),
('Átadva az értékesítődnek →', 'Handed over to your sales rep →'),
# signs + table
('Honnan tudod, hogy hiányzik nálatok a direkt sales rendszer?', 'How do you know you\'re missing a direct sales system?'),
('Új ügyfelek csak ajánlásból jönnek</span>', 'New clients only come through referrals</span>'),
('A sales csapat csak a marketingből bejövő leadeken dolgozik', 'Your sales team only works on inbound leads from marketing'),
('Nem tudjátok előre, mennyi érdeklődő lesz a következő hónapban', 'You can\'t predict how many leads you\'ll get next month'),
('Ha legalább egyre rábólintottál, hiányzik egy csatorna, amit ti irányítotok. Nem kell lemondanod a bejövő érdeklődőkről, az outbound mellettük ad egy olyat, amit te indítasz el, és amit hétről hétre mérni lehet.', 'If you nodded at even one, you\'re missing a channel that you control. You don\'t have to give up inbound leads. Outbound adds a channel alongside them, one that you start and can measure week by week.'),
('alt="Céltábla, középen a nyíllal"', 'alt="Target with an arrow in the bullseye"'),
('aria-label="Bejövő és kimenő ügyfélszerzés összehasonlítása"', 'aria-label="Inbound and outbound comparison"'),
('Bejövő (inbound)<small>aki megtalál téged</small>', 'Inbound<small>whoever finds you</small>'),
('Kimenő (outbound)<small>akit te választasz</small>', 'Outbound<small>whoever you choose</small>'),
('Ki lép először?', 'Who makes the first move?'), ('Az ügyfél, ha épp keres', 'The client, if they happen to be looking'), ('Te, amikor neked megfelel', 'You, whenever it suits you'),
('Kiket érsz el?', 'Who do you reach?'), ('Csak azokat, akik most aktívan keresnek', 'Only those actively searching right now'), ('A teljes célpiacot, azokat is, akik még nem keresnek', 'Your whole target market, including those not searching yet'),
('Mennyire tervezhető?', 'How predictable is it?'), ('Hullámzik a szezonnal, a hirdetési kerettel és a Google-helyezéssel', 'Swings with the season, ad budget and Google ranking'), ('Hétről hétre mérhető, és a volumennel skálázható', 'Measurable week by week and scales with volume'),
('Ki választ kit?', 'Who chooses whom?'), ('Ő választ téged', 'They choose you'), ('Te döntöd el, kivel szeretnél dolgozni', 'You decide who you want to work with'),
# why + campaign
('Miért <span class="mark">dolgozz velem?</span>', 'Why <span class="mark">work with me?</span>'),
('Azért léptem erre a pályára, mert újra és újra ugyanazt a problémát láttam a piacon. Van egy kiváló értékesítő, aki nagyszerűen tárgyal, de az új ügyfelek csak ajánlásból jönnek, a szabad ideje nagy része pedig elmegy adatbázisok építésével és kapcsolatfelvétellel.', 'I got into this because I kept seeing the same problem. There\'s an excellent salesperson who negotiates brilliantly, but new clients only come through referrals, and most of their spare time goes into building databases and making first contact.'),
('Ezt a terhet veszem le a vállatokról. Nem az értékesítést veszem át tőletek, hanem folyamatos megkereséseket és érdemi érdeklődőket biztosítok a csapatodnak. Szakértelmemmel és egy bevált infrastruktúrával építek működő kampányokat, amik érdeklődőket hoznak neked.', 'That\'s the load I take off your shoulders. I don\'t take over your sales, I keep your team supplied with ongoing outreach and genuine leads. With my expertise and a proven infrastructure, I build campaigns that work and bring you leads.'),
('Mi szükséges egy jó kampányhoz?</h2>', 'What does a good campaign need?</h2>'),
('Egy jó kampányhoz három dolognak kell egyszerre teljesülnie. Ha egy is hiányzik, a másik kettő sem ér sokat. Ebben a háromban van tapasztalatom:', 'A good campaign needs three things at once. If one is missing, the other two aren\'t worth much. These three are what I\'m experienced in:'),
('<h3>Célzás</h3>', '<h3>Targeting</h3>'),
('Azok a cégek, akiknek most aktuális lehet az ajánlatod', 'The companies that may need your offer right now'),
('Cégek kiválasztása méret, iparág és aktuális jelek alapján: új pozíció, növekedés, új telephely, szabályozásváltozás', 'Selecting companies by size, industry and current signals: new roles, growth, new sites, regulatory changes'),
('A döntéshozó megtalálása', 'Finding the decision-maker'), ('Minden email-cím ellenőrzése küldés előtt', 'Verifying every email address before sending'),
('Hol csúszik el', 'Where it goes wrong'),
('Megvett vagy régi lista, info@ és titkarsag@ címek, rég távozott kollégák, rossz pozíciók. A levelek egy része oda sem ér, a többi rossz embernél landol.', 'A bought or outdated list, info@ and office@ addresses, people who left long ago, wrong roles. Some emails never arrive, the rest land with the wrong person.'),
('<h3>Infrastruktúra</h3>', '<h3>Infrastructure</h3>'),
('A levél a beérkezők közé érjen, ne a spambe', 'Your email should land in the inbox, not in spam'),
('Külön küldő domainek, így a fő domained hírnevét nem kockáztatjuk', 'Separate sending domains, so your main domain\'s reputation is never at risk'),
('Bemelegítés, napi küldési limit, fiókok rotálása', 'Warm-up, daily sending limits, mailbox rotation'),
('Visszapattanások és feketelisták folyamatos figyelése', 'Constant monitoring of bounces and blacklists'),
('Egy domain, egy postafiók, napi több száz ellenőrizetlen levél. Pár hét után minden a spamben landol, és a céges domain is megsínyli.', 'One domain, one mailbox, hundreds of unverified emails a day. After a few weeks everything lands in spam, and the company domain suffers too.'),
('<h3>Szövegírás</h3>', '<h3>Copywriting</h3>'),
('Az iparág és a pozíció nyelvén', 'In the language of the industry and the role'),
('Rövid bemutatkozás, ami a címzett cégének egy valós problémájára épít', 'A short introduction built around a real problem at the recipient\'s company'),
('Külön változat iparáganként és pozíciónként', 'A separate version for each industry and role'),
('Rövid, kíváncsiságot keltő levél, nem azonnali árajánlat', 'A short email that sparks curiosity, not an instant quote'),
('Megfelelő CTA: egy egyszerű, könnyen teljesíthető kérés vagy kérdés a levél végén', 'The right CTA: a simple, easy request or question at the end'),
('Tömeglevél-érzet: „Tisztelt Hölgyem/Uram, szeretnénk bemutatni szolgáltatásainkat…” Két másodperc, és törölve.', 'It feels like a mass email: “Dear Sir/Madam, we would like to introduce our services…” Two seconds and it\'s deleted.'),
# tasks
('>Miért velem</p>', '>Why me</p>'),
('Nektek csak az érdeklődőkkel kell foglalkoznotok.', 'All you have to handle is the interested leads.'),
('Nem ügynökségi struktúrában dolgozom, ahol a feladatok kézről kézre járnak a munkatársak között. Közvetlenül velem egyeztetsz, én építem az adatbázist, én írom a megkereséseket, és én szűröm a válaszokat is. Ha bármin változtatni szeretnél, 24 órán belül reagálok, a beérkező érdeklődőket pedig továbbítom.', 'I don\'t work like an agency, where tasks get passed from person to person. You talk directly to me: I build the database, I write the outreach and I filter the replies. If you want to change anything, I respond within 24 hours, and I forward incoming leads to you.'),
('Több éves tapasztalattal rendelkezem a leadgenerálásban, ügynökségi és saját partnerek oldalán is. Így neked nem kell próbálkoznod a megfelelő irány megtalálásával és a saját rendszered felépítésével, hanem én biztosítok mindent, ami a folyamathoz kell.', 'I have several years of lead generation experience, both at agencies and with my own clients. You don\'t need to experiment to find the right direction or build your own system, I provide everything the process needs.'),
('Amit közösen csinálunk', 'What we do together'),
('A célcsoport finomhangolása és véglegesítése', 'Fine-tuning and finalising the target group'), ('Domain és küldő név kiválasztása', 'Choosing the domain and sender name'), ('Ajánlat finomítása', 'Refining your offer'),
('Amit én vállalok', 'What I take care of'),
('Az infrastruktúra beállítása, karbantartása és folyamatos ellenőrzése', 'Setting up, maintaining and monitoring the infrastructure'),
('Külön küldő domainek megvásárlása, beállítása és bemelegítése', 'Buying, configuring and warming up separate sending domains'),
('Naprakész céglista összeállítása a releváns döntéshozókkal és ellenőrzött elérhetőségekkel', 'Building an up-to-date company list with relevant decision-makers and verified contacts'),
('Személyre szabott megkeresések megírása', 'Writing personalised outreach'),
('A beérkező válaszok kezelése, előszűrése és adminisztrációja', 'Handling, pre-qualifying and logging the replies'),
('A kész érdeklődők átadása közvetlenül a CRM-rendszeredbe vagy emailben', 'Handing over interested leads straight into your CRM or by email'),
('Amit ti csináltok', 'What you do'),
('Az elején jóváhagyjátok a célcsoportot és a megszólításokat', 'Approve the target group and the messaging at the start'),
('Gyorsan felveszitek a kapcsolatot az átadott érdeklődőkkel', 'Get in touch quickly with the leads I hand over'),
('Visszajelzést adtok a folyamat és a leadek minősége kapcsán', 'Give feedback on the process and lead quality'),
# journey
('Így dolgozunk együtt', 'How we work together'),
('data-phase="Bemutatkozás"', 'data-phase="Introduction"'),
('Online bemutatkozó meeting', 'Online intro meeting'),
('Átbeszéljük az ajánlatodat, a jelenlegi értékesítési folyamataitokat és a céljaitokat', 'We go through your offer, your current sales process and your goals'),
('Rád szabott ajánlat', 'A tailored offer'),
('Kiszámolom a piacodban rejlő lehetőségeket, és elküldöm a pontos vállalásokat', 'I estimate the potential in your market and send you exactly what I commit to'),
('Szerződéskötés</b>', 'Contract</b>'),
('Amennyiben szimpatikus a munkamódszerem és az ajánlat, rögzítjük a garanciát és az együttműködés kereteit', 'If you like how I work and the offer, we put the guarantee and the terms in writing'),
('Szerződéskötés után egyből küldök egy rövid kérdőívet, és még egyszer átbeszéljük a teljes képet. Ezután azonnal indul az előkészítés', 'Right after signing I send a short questionnaire and we go over the full picture once more. Then preparation starts immediately'),
('data-phase="2 hét"', 'data-phase="2 weeks"'),
('Setup időszak', 'Setup period'),
('Felépítem a technikai infrastruktúrát, az adatbázist, és előkészítem a szövegezést', 'I build the technical infrastructure and the database, and prepare the copy'),
('data-phase="Folyamatos"', 'data-phase="Ongoing"'),
('Aktív leadgenerálás', 'Active lead generation'),
('Elindul a kampány, az 1. héten beérkeznek az első válaszok, utána szállítom az ellenőrzött érdeklődőket, és monitorozom a kampányokat', 'The campaign goes live, the first replies arrive in week 1, then I deliver vetted leads and monitor the campaigns'),
# extras
('Ennél többre van szükséged?', 'Need more than this?'),
('LinkedIn-megkeresések az emailek mellé', 'LinkedIn outreach alongside email'),
('Kiegészítenéd az emaileket <b>LinkedIn-megkeresésekkel?</b> Ezt is vállalom. Ugyanazokat a döntéshozókat keresem meg, a ti profilotokról: megírom az üzeneteket, és a válaszokat is én kezelem.', 'Want to add <b>LinkedIn outreach</b> to your emails? I do that too. I contact the same decision-makers from your profile: I write the messages and handle the replies.'),
('Kapcsolódási kérések és üzenetek a ti profilotokról', 'Connection requests and messages from your profile'),
('Személyre szabott, nem sablonos szövegek', 'Personalised copy, no templates'),
('Utókezelés: válaszok szűrése és átadása', 'Follow-through: filtering and handing over replies'),
('<b>Miért működik a LinkedIn?</b> Sokkal személyesebb, ezért akár 10x nagyobb lehet a válaszadási arány.', '<b>Why does LinkedIn work?</b> It\'s much more personal, so the reply rate can be up to 10x higher.'),
('Konkrét cégeket keresnél meg?', 'Want to reach specific companies?'),
('Az sem akadály! Mondd meg, melyik cégekhez szeretnél eljutni, és milyen döntéshozókhoz. Én elkészítem a listát, és személyre szabott szöveggel keresem meg őket.', 'No problem! Tell me which companies you want to reach, and which decision-makers. I\'ll build the list and contact them with personalised messages.'),
('Te adod meg a cégeket és a pozíciókat', 'You name the companies and roles'),
('Én megkeresem a döntéshozókat és az elérhetőségeiket', 'I find the decision-makers and their contact details'),
('Minden levél az adott cégre szabva készül', 'Every email is tailored to that company'),
('<b>Célzott cégmegkeresés:</b> erre külön ajánlatot egyeztetünk! A célzott megkeresések rendre nagy sikert érnek el.', '<b>Targeted company outreach:</b> we agree a separate offer for this. Targeted outreach consistently performs very well.'),
('A három egyszerre is mehet.', 'All three can run at the same time.'),
('Kérj rá egyedi ajánlatot →', 'Ask for a custom offer →'),
# fit
('>Szűrő</p>', '>Fit check</p>'),
('Kinek tudok segíteni?', 'Who can I help?'),
('Ez a szolgáltatás nem való minden vállalkozásnak. Akkor tudunk hatékonyan együtt dolgozni, ha:', 'This service isn\'t for every business. We can work well together if:'),
('B2B szektorban értékesítesz', 'you sell B2B'),
('van felkészült értékesítőd a megkeresések fogadására', 'you have a salesperson ready to take the leads'),
('az ajánlatod tisztán kommunikálható', 'your offer is easy to explain clearly'),
# faq
('<p class="eyebrow">GYIK</p>', '<p class="eyebrow">FAQ</p>'),
('Gyakran ismételt kérdések', 'Frequently asked questions'),
('Van, amire nem kaptál választ? Írj az <a href="#irj">info@sparkgen.hu</a> címre, 48 órán belül válaszolok.', 'Didn\'t find your answer? Email <a href="#irj">info@sparkgen.hu</a> and I\'ll reply within 48 hours.'),
('Mit jelent pontosan a garancia?', 'What exactly does the guarantee mean?'),
('Megmondom, hány érdeklődőt vállalok a megállapodott időre, és ezt leírjuk a szerződésben. Ha az idő végére nincs meg, nem áll le a munka: folytatom, amíg a vállalt szám össze nem jön.', 'I tell you how many leads I commit to within the agreed period, and we write it into the contract. If I haven\'t reached it by the end, the work doesn\'t stop: I continue until I do.'),
('Miben más ez, mint egy ügynökség?', 'How is this different from an agency?'),
('Nincs account manager, szövegíró és kampánymenedzser külön-külön. Mindent én csinálok, ezért nem kell három embernek elmagyaráznod ugyanazt, és ez az árképzésben is megmutatkozik.', 'There\'s no separate account manager, copywriter and campaign manager. I do it all, so you don\'t have to explain the same thing to three people, and it shows in the price too.'),
('Csak magyar célcsoportra csinálsz kampányt?', 'Do you only run campaigns in Hungary?'),
('Nem. Külföldi piacon is ugyanezzel a módszerrel dolgozom, csak a szövegek a célpiac nyelvén készülnek.', 'No. I use the same method abroad, with the copy written in the language of the target market.'),
('Mennyibe kerül?', 'How much does it cost?'),
('Egyszeri setup díj és havidíj. Az összeg a célpiac méretétől és a kampányok számától függ, ezért a bemutatkozó meeting után küldök rátok szabott ajánlatot, írásban.', 'A one-time setup fee and a monthly fee. The amount depends on the size of the target market and the number of campaigns, so I send you a tailored written offer after our intro meeting.'),
('Meddig tart egy együttműködés?', 'How long does a collaboration last?'),
('Rugalmas keretek között dolgozunk, a garanciális vállalás teljesítéséig vagy a megbeszélt kampányidőszak végéig.', 'We keep it flexible: until the guarantee is fulfilled or the agreed campaign period ends.'),
('Mennyi idő, mire jönnek az első válaszok?', 'How soon do the first replies come in?'),
('A setup két hét, ezalatt bemelegítem a küldő fiókokat, és jóváhagyjátok a szövegeket. Az első levelek a 3. héten mennek ki, az első válaszok általában néhány napon belül jönnek.', 'Setup takes two weeks, during which I warm up the sending accounts and you approve the copy. The first emails go out in week 3, and the first replies usually arrive within a few days.'),
('Kinek a nevében mennek ki a levelek?', 'Whose name do the emails go out under?'),
('A ti nevetekben, de nem a fő domainetekről, hanem külön, erre a célra létrehozott, a tiétekhez hasonló domainekről és postafiókokból. A domaint és a küldő nevet közösen választjuk ki.', 'Yours, but not from your main domain. They go from separate domains and mailboxes created for this purpose, similar to yours. We choose the domain and sender name together.'),
('Ez nem veszélyezteti a domainünket?', 'Doesn\'t this put our domain at risk?'),
('Nem küldök a fő domainetekről. A külön domaineket SPF, DKIM és DMARC hitelesítéssel állítom be, küldés előtt bemelegítem a fiókokat, utána pedig folyamatosan figyelem a kézbesítést. Így a mindennapi céges levelezésetek hírneve nincs kockán.', 'I don\'t send from your main domain. I set up the separate domains with SPF, DKIM and DMARC authentication, warm up the accounts before sending, and keep monitoring deliverability. Your everyday company email is never at stake.'),
('Ki építi a céllistát?', 'Who builds the target list?'),
('Én. A célcsoportot közösen véglegesítjük, utána én állítom össze a listát a releváns döntéshozókkal, és küldés előtt minden email-címet ellenőrzök.', 'I do. We finalise the target group together, then I build the list of relevant decision-makers and verify every email address before sending.'),
('Használsz mesterséges intelligenciát a folyamatban?', 'Do you use AI in the process?'),
('Használok mesterséges intelligenciát ott, ahol az a gyorsítást szolgálja, így cégkutatásra, adattisztításra és a válaszok rendezésére. A megkereséseket viszont én írom magam. Egy döntéshozó két mondat után azonnal érzi, ha egy gép írta a szöveget, és onnantól nem olvassa tovább.', 'I use AI where it speeds things up: company research, data cleaning and sorting replies. But I write the outreach myself. A decision-maker can tell within two sentences that a machine wrote it, and stops reading.'),
('Szabad cégeket közvetlenül megkeresni?', 'Is it legal to contact companies directly?'),
('A megkeresések minden esetben a hatályos adatvédelmi és jogi előírások szigorú betartásával történnek. Kizárólag cégek döntéshozóit keressük meg releváns, üzleti és szakmai témákban. Aki jelzi, hogy nem kér több megkeresést, annak minden adatát azonnal töröljük.', 'All outreach strictly follows the applicable data protection and legal rules. We only contact company decision-makers about relevant business topics. If someone asks not to be contacted again, we delete their data immediately.'),
# footer
('alt="Léna portréja"', 'alt="Portrait of Léna"'),
('Lépjünk kapcsolatba', 'Let\'s get in touch'),
('Ha szeretnéd megtudni, hány új érdeklődőt tudnék hozni a cégednek, keress bizalommal.', 'If you\'d like to know how many new leads I could bring your company, just reach out.'),
('>Email írása</a>', '>Write an email</a>'), ('>Másolás</button>', '>Copy</button>'),
('>Impresszum</a>', '>Imprint</a>'), ('>Adatkezelés</a>', '>Privacy</a>'), ('>Tájékoztató az üzleti megkeresésekről</a>', '>About our business outreach</a>'),
("'Kimásolva'", "'Copied'"), ("'Másolás'", "'Copy'"), ("'Kijelölve'", "'Selected'"),
]
for hu, en in T:
    assert hu in src, 'nincs meg: ' + hu[:60]
    src = src.replace(hu, en)

src = src.replace('src="img/', 'src="../img/')
src = src.replace('https://sparkgen.hu/impresszum', 'imprint.html').replace('https://sparkgen.hu/adatkezeles#megkeresesek', 'privacy.html#megkeresesek').replace('https://sparkgen.hu/adatkezeles', 'privacy.html')
src = src.replace('href="#irj"', 'href="mailto:info@sparkgen.hu?subject=Lead%20generation%20enquiry"')

# legal oldalakhoz ugyanaz a stílus, mint az élő oldalon
b = open(os.path.join(root, 'build_deploy.py'), encoding='utf-8').read()
chunk = b[b.index("head = head.replace('</style>', 'html,body"):b.index("def meta(")]
css = ''.join(s.replace('\\n', '\n') for s in re.findall(r"'((?:[^'\\]|\\.)*)'", chunk)[1:]).replace('</style>', '')
src = src.replace('</style>', css + '</style>', 1)

top = '<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(top + src)

pre = src[:src.index('<main')].replace('href="#', 'href="index.html#')
post = src[src.index('</main>') + 7:].replace('class="logo" href="#top"', 'class="logo" href="index.html"')
for name, title in [('privacy', 'Privacy Policy'), ('imprint', 'Imprint')]:
    c = open(os.path.join(here, name + '.part.html'), encoding='utf-8').read()
    p = pre.replace('<title>SparkGen Studio</title>', f'<title>{title} · SparkGen Studio</title>')
    open(os.path.join(here, name + '.html'), 'w', encoding='utf-8').write(top + p + f'<main id="top" lang="en">\n<div class="wide legal">\n{c}</div>\n</main>' + post)
print('ok')

# élesíthető változat: docs/en/ (saját tárhelyű betűk, favicon, látogatottságmérő)
COUNTER = re.search(r"COUNTER = '(.*)'", b).group(1)
out = os.path.join(root, 'docs', 'en')
os.makedirs(out, exist_ok=True)
for name in ['index', 'privacy', 'imprint']:
    h = open(os.path.join(here, name + '.html'), encoding='utf-8').read()
    h = h.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
    h = re.sub(r'<link rel="preconnect"[^>]*>\n', '', h)
    h = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>\n', '<link rel="stylesheet" href="/fonts.css">\n', h)
    url = 'https://sparkgen.hu/en/' + ('' if name == 'index' else name + '.html')
    h = h.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n' + f'<link rel="canonical" href="{url}">\n', 1)
    h = h.replace('src="../img/', 'src="/img/') + '\n' + COUNTER + '\n'
    open(os.path.join(out, name + '.html'), 'w', encoding='utf-8').write(h)
print('docs/en ok')
