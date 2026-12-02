"""Per-language title and description for every page.

Written per language rather than translated. A Turkish user searching for
"glp1 iğne takibi" does not type the words a translation of the English title
would produce, and the title is the line they decide on in the results page.

Lengths are aimed at what a result actually shows: roughly 45–60 for a title
and 140–160 for a description. Longer is not more information, it is a
sentence cut off mid-word.
"""

# What each page is for, and the query it is written to answer. This is here
# rather than in a document because it is what keeps two pages from being
# written against the same query: "glp1 shot tracker" and "glp1 injection sites"
# look similar and are not, and the moment two pages chase one query they split
# their own signal. INTENT[slug][lang] = (intent, primary query).
INTENT: dict[str, dict[str, tuple[str, str]]] = {
    "":                             {"en": ("app search", "glp-1 tracker app"),
                                     "tr": ("uygulama arayışı", "glp1 takip uygulaması")},
    "glp1-shot-tracker":            {"en": ("app search", "glp-1 shot tracker"),
                                     "tr": ("uygulama arayışı", "glp1 iğne takip uygulaması")},
    "injection-site-tracker":       {"en": ("app search", "injection site tracker app"),
                                     "tr": ("uygulama arayışı", "enjeksiyon bölgesi takibi")},
    "glp1-weight-tracker":          {"en": ("app search", "glp-1 weight tracker"),
                                     "tr": ("uygulama arayışı", "glp1 kilo takibi")},
    "glp1-side-effect-journal":     {"en": ("app search", "glp-1 side effect tracker"),
                                     "tr": ("uygulama arayışı", "glp1 yan etki günlüğü")},
    "glp1-vial-tracker":            {"en": ("app search", "glp-1 vial tracker"),
                                     "tr": ("uygulama arayışı", "glp1 flakon takibi")},
    "private-glp1-tracker":         {"en": ("app search", "private glp-1 tracker no account"),
                                     "tr": ("uygulama arayışı", "gizli glp1 takip uygulaması")},
    "glp1-appointment-report":      {"en": ("app search", "glp-1 doctor report pdf"),
                                     "tr": ("uygulama arayışı", "glp1 doktor raporu pdf")},
    "switch-glp1-tracker-app":      {"en": ("switching", "shotsy alternative import data"),
                                     "tr": ("uygulama değiştirme", "shotsy yerine glp1 uygulaması")},
    "shotsy-alternative":           {"en": ("switching", "shotsy alternative"),
                                     "tr": ("uygulama değiştirme", "shotsy alternatifi")},
    "glapp-alternative":            {"en": ("switching", "glapp alternative"),
                                     "tr": ("uygulama değiştirme", "glapp alternatifi")},
    "glucopal-alternative":         {"en": ("switching", "glucopal alternative"),
                                     "tr": ("uygulama değiştirme", "glucopal alternatifi")},
    "meagain-alternative":          {"en": ("switching", "meagain alternative"),
                                     "tr": ("uygulama değiştirme", "meagain alternatifi")},
    "pep-alternative":              {"en": ("switching", "pep glp-1 alternative"),
                                     "tr": ("uygulama değiştirme", "pep alternatifi")},
    "best-glp1-tracker-apps":       {"en": ("evaluation", "best glp-1 tracker app"),
                                     "tr": ("değerlendirme", "glp1 takip uygulamaları karşılaştırma")},
    "articles/wegovy-pill":         {"en": ("information", "wegovy pill"),
                                     "tr": ("bilgi", "wegovy hap")},
    "articles/kwikpen-doses-left":  {"en": ("information", "mounjaro kwikpen how many doses left"),
                                     "tr": ("bilgi", "mounjaro kwikpen kaç doz kaldı")},
    "articles/glp1-vision-warning": {"en": ("information", "ozempic vision loss"),
                                     "tr": ("bilgi", "ozempic görme kaybı")},
    "articles/glp1-smell-and-taste": {"en": ("information", "ozempic smell and taste changes"),
                                     "tr": ("bilgi", "ozempic koku ve tat değişikliği")},
    "articles/saxenda-discontinued": {"en": ("information", "saxenda discontinued"),
                                     "tr": ("bilgi", "saxenda piyasadan çekiliyor")},
    "articles/rybelsus-now-ozempic-pill": {"en": ("information", "ozempic pill"),
                                     "tr": ("bilgi", "ozempic hap")},
    "articles/glp1-dose-schedule":  {"en": ("information", "semaglutide dosage chart"),
                                     "tr": ("bilgi", "glp1 doz takvimi")},
    "articles/food-noise":          {"en": ("information", "food noise glp-1"),
                                     "tr": ("bilgi", "yemek gürültüsü food noise")},
    "articles/protein-on-glp1":     {"en": ("information", "protein on glp-1"),
                                     "tr": ("bilgi", "glp1 kullanırken protein")},
    "ai-calorie-tracker":           {"en": ("app search", "ai calorie counter for glp-1"),
                                     "tr": ("uygulama arayışı", "glp1 kalori takibi")},
    "glp1-pill-tracker":            {"en": ("app search", "wegovy pill tracker"),
                                     "tr": ("uygulama arayışı", "wegovy hap takibi")},
    "glp1-protein-calculator":      {"en": ("calculator", "glp-1 protein calculator"),
                                     "tr": ("hesaplayıcı", "glp1 protein hesaplama")},
    "glp1-fiber-water-calculator":  {"en": ("calculator", "how much fiber and water on glp-1"),
                                     "tr": ("hesaplayıcı", "glp1 lif ve su ihtiyacı")},
    "glp1-injection-calendar":      {"en": ("tool", "glp-1 injection calendar"),
                                     "tr": ("araç", "haftalık iğne takvimi")},
    "glp1-medication-level":        {"en": ("information", "glp-1 medication level chart"),
                                     "tr": ("bilgi", "ilaç seviyesi eğrisi")},
    "why":                          {"en": ("evaluation", "why dozify"),
                                     "tr": ("değerlendirme", "neden dozify")},
    "editorial-policy":             {"en": ("trust", "who writes dozify health content"),
                                     "tr": ("güven", "dozify sağlık içeriklerini kim yazıyor")},
    "support":                      {"en": ("support", "dozify support"),
                                     "tr": ("destek", "dozify destek")},
    "privacy":                      {"en": ("legal", "dozify privacy policy"),
                                     "tr": ("hukuki", "dozify gizlilik politikası")},
    "terms":                        {"en": ("legal", "dozify terms of service"),
                                     "tr": ("hukuki", "dozify kullanım koşulları")},
    "kvkk":                         {"en": ("legal", "dozify kvkk notice"),
                                     "tr": ("hukuki", "dozify kvkk aydınlatma metni")},
    "articles":                     {"en": ("information hub", "glp-1 guides"),
                                     "tr": ("bilgi merkezi", "glp1 rehberleri")},
    "articles/what-is-glp1":        {"en": ("information", "what is glp-1"),
                                     "tr": ("bilgi", "glp1 nedir")},
    "articles/how-to-inject-glp1":  {"en": ("information", "how to inject glp-1"),
                                     "tr": ("bilgi", "glp1 iğnesi nasıl yapılır")},
    "articles/glp1-injection-sites": {"en": ("information", "glp-1 injection sites"),
                                     "tr": ("bilgi", "glp1 enjeksiyon bölgeleri")},
    "articles/glp1-side-effects":   {"en": ("information", "ozempic side effects"),
                                     "tr": ("bilgi", "ozempic yan etkileri")},
    "articles/glp1-patches":        {"en": ("information", "glp-1 patches"),
                                     "tr": ("bilgi", "glp1 bantları")},
    "articles/missed-glp1-dose":    {"en": ("information, urgent", "missed glp-1 dose what to do"),
                                     "tr": ("bilgi, acil", "glp1 dozunu kaçırdım ne yapmalıyım")},
    "articles/storing-glp1-pens":   {"en": ("information", "how to store ozempic pen fridge"),
                                     "tr": ("bilgi", "ozempic kalemi nasıl saklanır")},
    "articles/glp1-appointment-checklist": {"en": ("preparation", "what to ask doctor glp-1 follow up"),
                                     "tr": ("hazırlık", "glp1 kontrol randevusunda ne sorulur")},
    "articles/injection-site-lumps": {"en": ("information, concern", "lump at glp-1 injection site"),
                                     "tr": ("bilgi, endişe", "enjeksiyon yerinde sertlik")},
    "articles/glp1-reminders-that-work": {"en": ("troubleshooting", "change glp-1 injection day reminder"),
                                     "tr": ("sorun giderme", "glp1 iğne günü değiştirme hatırlatıcı")},
    "articles/reading-a-weight-trend": {"en": ("information", "glp-1 weight loss plateau trend"),
                                     "tr": ("bilgi", "glp1 kilo vermeme dönemi trend")},
    "articles/side-effect-diary-that-helps": {"en": ("information", "how to track glp-1 side effects for doctor"),
                                     "tr": ("bilgi", "yan etkileri doktora nasıl anlatmalı")},
    "articles/travelling-with-a-glp1-pen": {"en": ("information", "flying with ozempic pen"),
                                     "tr": ("bilgi", "uçakta glp1 kalemi taşıma")},
    "articles/hydration-on-a-glp1": {"en": ("information", "how much water on glp-1"),
                                     "tr": ("bilgi", "glp1 kullanırken su tüketimi")},
    "articles/health-app-privacy": {"en": ("evaluation", "are health tracking apps private"),
                                     "tr": ("değerlendirme", "sağlık uygulamaları veri güvenliği")},
    "articles/measurements-vs-scale": {"en": ("information", "body measurements vs scale weight loss"),
                                     "tr": ("bilgi", "vücut ölçüsü mü tartı mı")},
    "mounjaro-tracker-app":         {"en": ("app search", "mounjaro tracker app"),
                                     "tr": ("uygulama arayışı", "mounjaro takip uygulaması")},
    "ozempic-tracker-app":          {"en": ("app search", "ozempic tracker app"),
                                     "tr": ("uygulama arayışı", "ozempic takip uygulaması")},
    "zepbound-tracker-app":         {"en": ("app search", "zepbound tracker app")},
    "articles/units-vs-milligrams": {"en": ("information, safety", "compounded semaglutide units to mg"),
                                     "tr": ("bilgi, güvenlik", "semaglutid ünite mg dönüşümü")},
}

# slug (english) -> {lang: (title, description)}
META: dict[str, dict[str, tuple[str, str]]] = {
    "": {
        "en": ("GLP-1 Tracker for Shots, Pills, Weight & AI Calories",
               "Log GLP-1 shots and daily pills, rotate sites, track weight, side effects and food noise, and snap meals for AI calorie and protein estimates. iPhone."),
        "tr": ("GLP-1 Takip — İğne, Hap, Kilo ve AI Kalori",
               "GLP-1 iğne ve hapını kaydet, bölge değiştir; kiloyu, yan etkileri ve yemek gürültüsünü izle, öğün fotoğrafından AI ile kalori ve protein tahmini al."),
    },
    "glp1-shot-tracker": {
        "en": ("GLP-1 Shot Tracker — Never Miss Injection Day",
               "A weekly shot needs a weekly reminder. Dozify shows the next dose on the first screen, logs each one, and keeps the history you can look back at."),
        "tr": ("GLP-1 İğne Takibi — Doz Gününü Bir Daha Kaçırma",
               "Haftalık ilaç, haftalık hatırlatma ister. Dozify sıradaki dozu ilk ekranda gösterir, her iğneyi kaydeder ve geriye dönüp bakabileceğin bir geçmiş tutar."),
    },
    "injection-site-tracker": {
        "en": ("GLP-1 Injection Site Tracker & Rotation Map",
               "Log where each Ozempic, Mounjaro, Zepbound or Wegovy shot went. The body map shows which site is next, so you rotate without keeping notes."),
        "tr": ("Enjeksiyon Bölgesi Takibi — Not Tutmadan Rotasyon",
               "Sıradaki bölgeyi vücut haritası hatırlar, sen not tutmazsın. Her GLP-1 enjeksiyonunun nereye yapıldığını kaydet, rotasyonu tek bakışta gör."),
    },
    "glp1-weight-tracker": {
        "en": ("GLP-1 Weight Tracker — Weight and Dose Together",
               "Your weight trend next to the doses that produced it, on one timeline. Log weight in seconds and see the shape of months, not single numbers."),
        "tr": ("GLP-1 Kilo Takibi — Kilo ve Doz Aynı Çizgide",
               "Kilo trendin, onu oluşturan dozların yanında, tek bir zaman çizelgesinde. Kiloyu saniyeler içinde gir, tek sayıları değil ayların şeklini gör."),
    },
    "glp1-side-effect-journal": {
        "en": ("GLP-1 Side-Effect Journal — See When They Happen",
               "Telling your doctor \"I had nausea\" is not the same as \"15 hours after the dose\". Log symptoms with severity and see them against your injections."),
        "tr": ("GLP-1 Yan Etki Günlüğü — Ne Zaman Olduğunu Gör",
               "Doktora \"bulantı vardı\" demekle \"dozdan 15 saat sonra\" demek aynı şey değil. Belirtileri şiddetiyle kaydet, enjeksiyonlarınla birlikte gör."),
    },
    "glp1-vial-tracker": {
        "en": ("GLP-1 Vial Tracker — Know Before It Runs Out",
               "Doses left, days since opening and the expiry date on one card. Both ways a vial ends are predictable weeks ahead; Dozify counts them for you."),
        "tr": ("GLP-1 Flakon Takibi — Bitmeden Haberin Olsun",
               "Kalan doz, açılıştan bu yana geçen gün ve son kullanma tarihi tek kartta. Flakonun bitişi haftalar öncesinden bellidir; Dozify senin yerine sayar."),
    },
    "private-glp1-tracker": {
        "en": ("Private GLP-1 Tracker — No Account, No Cloud",
               "Your doses, weight and symptoms stay on your phone. No sign-up, no sync, no in-app ads. Delete the app and the records on this phone go with it."),
        "tr": ("Gizli GLP-1 Takibi — Hesap Yok, Bulut Yok",
               "Dozların, kilon ve belirtilerin telefonunda kalır. Kayıt yok, senkron yok, uygulama içinde reklam yok. Uygulamayı silersen bu telefondaki kayıtlar da gider."),
    },
    "glp1-appointment-report": {
        "en": ("GLP-1 Doctor Report — Walk In With a Summary",
               "Ten minutes to explain three months. Pick a date range and what to include, and Dozify builds a clean PDF of doses, weight and side effects."),
        "tr": ("GLP-1 Doktor Raporu — Randevuya Özetle Git",
               "Üç ayı anlatmak için on dakika. Tarih aralığını ve içeriği seç; Dozify dozları, kiloyu ve yan etkileri temiz bir PDF hâline getirsin."),
    },
    "switch-glp1-tracker-app": {
        "en": ("Switch to Dozify — Import Your GLP-1 History",
               "Import from a Shotsy, GLPzy or GlucoPal export or a plain CSV. See how many records were found before anything is written, and it costs nothing."),
        "tr": ("Dozify'a Geç — GLP-1 Geçmişini Yanında Getir",
               "Shotsy, GLPzy ya da GlucoPal dışa aktarımından veya düz bir CSV'den aktar. Yazılmadan önce kaç kayıt bulunduğunu görürsün, üstelik ücretsiz."),
    },
    "why": {
        "en": ("Why Dozify — What It Does and What It Refuses To",
               "Built for people already prescribed a GLP-1. It records what you and your doctor decide; it does not suggest doses or interpret results."),
        "tr": ("Neden Dozify — Ne Yapar, Neyi Yapmayı Reddeder",
               "GLP-1 reçete edilmiş kişiler için yazıldı. Senin ve doktorunun kararını kaydeder; doz önermez, sonuç yorumlamaz, yerine geçmez. Ne yaptığı burada."),
    },
    "editorial-policy": {
        "en": ("Editorial Policy — Who Writes These Guides",
               "Who writes the guides on this site, which sources are allowed, what each date on an article means, and how to report something that is wrong."),
        "tr": ("Yayın İlkeleri — Bu Rehberleri Kim Yazıyor",
               "Bu sitedeki rehberleri kim yazıyor, hangi kaynaklara izin var, makaledeki her tarih ne anlama geliyor ve yanlış bir şeyi nasıl bildirirsiniz."),
    },
    "support": {
        "en": ("Dozify Support — Help, Contact and Subscriptions",
               "Answers about reminders, imports, backups, premium and cancelling a subscription — plus how to reach a person when the answer is not here."),
        "tr": ("Dozify Destek — Yardım, İletişim ve Abonelik",
               "Hatırlatıcılar, içe aktarma, yedekleme, premium ve abonelik iptali hakkında cevaplar — ve cevap burada yoksa bir insana nasıl ulaşacağın."),
    },
    "privacy": {
        "en": ("Dozify Privacy Policy — What Stays on Your Phone",
               "What Dozify stores on your device, the usage statistics it collects, what it never collects, and how to delete everything at once."),
        "tr": ("Dozify Gizlilik Politikası — Telefonunda Ne Kalır",
               "Dozify'ın cihazında ne sakladığı, topladığı kullanım istatistikleri, asla toplamadıkları ve tüm kayıtlarını tek seferde nasıl sileceğin."),
    },
    "terms": {
        "en": ("Dozify Terms of Service — Subscription and Use",
               "The terms for using Dozify, including the auto-renewable Premium subscription, cancellation, and the limits of what a tracking tool is."),
        "tr": ("Dozify Kullanım Koşulları — Abonelik ve Kullanım",
               "Dozify'ı kullanma koşulları: otomatik yenilenen Premium aboneliği, ücretlendirme, iptal ve bir takip aracının sınırlarının ne olduğu."),
    },
    "kvkk": {
        "en": ("Dozify KVKK Notice — Your Data Rights in Turkey",
               "The Turkish personal data protection notice for Dozify: what is processed, on what legal basis, and the rights you hold under KVKK."),
        "tr": ("Dozify KVKK Aydınlatma Metni — Haklarınız",
               "Dozify için kişisel verilerin korunması aydınlatma metni: hangi verinin işlendiği, hangi hukuki sebeple ve KVKK kapsamında haklarınızın neler olduğu."),
    },
    "articles": {
        "en": ("GLP-1 Guides — Sourced Articles for People on GLP-1s",
               "Plain guides to injection technique, side effects, storage and what the medications do, each one citing where the information came from."),
        "tr": ("GLP-1 Rehberleri — Kaynak Gösterilmiş Yazılar",
               "Enjeksiyon tekniği, yan etkiler, saklama ve ilaçların ne yaptığı üzerine sade rehberler; her biri bilginin nereden geldiğini yazıyor."),
    },
    "articles/what-is-glp1": {
        "en": ("What Is GLP-1? The Hormone and How It Works",
               "GLP-1 is a hormone your gut releases after eating. What it does, what the medications copy, and why appetite changes — with sources."),
        "tr": ("GLP-1 Nedir? Hormonun Görevi ve Nasıl Çalıştığı",
               "GLP-1, bağırsağın yemekten sonra saldığı bir hormondur. Ne yaptığı, ilaçların neyi taklit ettiği ve iştahın neden değiştiği — kaynaklarıyla."),
    },
    "articles/how-to-inject-glp1": {
        "en": ("How to Inject a GLP-1 Pen: A Step-by-Step Guide",
               "Preparing the pen, choosing a site, the injection itself and what to do afterwards — following the manufacturer instructions, with sources."),
        "tr": ("GLP-1 Kalemi Nasıl Yapılır? Adım Adım Anlatım",
               "Kalemi hazırlamak, bölge seçmek, enjeksiyonun kendisi ve sonrasında ne yapılacağı — üretici talimatlarına dayanarak, kaynaklarıyla."),
    },
    "articles/glp1-injection-sites": {
        "en": ("Where to Inject Mounjaro & Ozempic: Sites and Rotation",
               "Where to inject Mounjaro, Zepbound, Ozempic or Wegovy: abdomen, thigh or upper arm, per the labels. Why the exact spot changes each time, and what to avoid."),
        "tr": ("Mounjaro Nereye Yapılır? Enjeksiyon Bölgeleri ve Rotasyon",
               "Mounjaro, Ozempic ve Wegovy nereye yapılır: prospektüslere göre karın, uyluk ya da üst kol. Tam nokta neden her seferinde değişir, nelerden kaçınılır."),
    },
    "articles/glp1-side-effects": {
        "en": ("Ozempic & Wegovy Side Effects: What Helps, What to Watch",
               "Nausea, constipation and fatigue are the common side effects of Ozempic, Wegovy and Mounjaro. What tends to help, how long they last, and red flags."),
        "tr": ("Ozempic ve Wegovy Yan Etkileri: Ne İşe Yarar, Neye Dikkat",
               "Ozempic, Wegovy ve Mounjaro'nun yaygın yan etkileri bulantı, kabızlık ve yorgunluk. Neyin yardımcı olduğu, ne kadar sürdüğü ve doktor gerektiren belirtiler."),
    },
    "articles/glp1-patches": {
        "en": ("GLP-1 Patches: Do They Exist and Do They Work?",
               "No GLP-1 patch is approved by the FDA or EMA. What is sold under that name, what the evidence says, and why the question comes up."),
        "tr": ("GLP-1 Bantları: Var mı, İşe Yarıyor mu? Kanıtlar",
               "FDA veya EMA onaylı bir GLP-1 bandı yok. Bu adla satılanlar neler, kanıtlar ne diyor, bu soru neden sık soruluyor — kaynaklarıyla anlatılıyor."),
    },
    "articles/missed-glp1-dose": {
        "en": ("Missed a Mounjaro or Ozempic Dose? What Each Leaflet Says",
               "Forgot your Mounjaro, Zepbound, Ozempic or Wegovy shot? The late-dose window is 4, 5 or 2 days depending on the product. Each leaflet quoted, with sources."),
        "tr": ("Mounjaro Dozunu Unuttum: Prospektüs Ne Diyor?",
               "Mounjaro, Ozempic ya da Wegovy dozunu mu unuttun? Geciken doz için süre ürüne göre 4, 5 ya da 2 gün. Her prospektüsün ne dediği, alıntı ve kaynağıyla."),
    },
    "articles/storing-glp1-pens": {
        "en": ("Storing a GLP-1 Pen: Fridge, Counter and Days",
               "Fifty-six days for one pen and twenty-eight for another of the same medicine, and one that must never go back in the fridge. Each label, quoted."),
        "tr": ("GLP-1 Kalemi Nasıl Saklanır: Dolap ve Gün",
               "Aynı ilacın bir kaleminde 56 gün, ötekinde 28; birinde ise buzdolabına geri dönüş yok. Her etiket, alıntısıyla ve kaynağıyla."),
    },
    "articles/glp1-appointment-checklist": {
        "en": ("GLP-1 Follow-Up Appointment: A Checklist",
               "Ten minutes to cover three months. What to have ready, the questions the NIH's own patient pages suggest asking, and what a checklist cannot decide."),
        "tr": ("GLP-1 Kontrol Randevusu İçin Kontrol Listesi",
               "Üç ayı anlatmak için on dakika. Neler hazır olmalı, NIH'in hasta sayfalarının önerdiği sorular ve bir listenin karar veremeyeceği şeyler."),
    },
    "articles/injection-site-lumps": {
        "en": ("A Lump at the Injection Site: What Labels Report",
               "Injection site reactions are listed for these medicines, and 1% of the placebo group reported them too. What the labels say, and when to show someone."),
        "tr": ("Enjeksiyon Yerinde Sertlik: Etiketler Ne Diyor",
               "Bölge reaksiyonları bu ilaçların etiketinde yazılı; plasebo grubunun %1'i de bildirmiş. Etiketler ne diyor ve ne zaman birine gösterilmeli."),
    },
    "articles/glp1-reminders-that-work": {
        "en": ("Moving Your Shot Day, and Reminders That Arrive",
               "The labels answer \"can I change the day?\" in one conditional line. And a reminder that never appeared is almost always a phone setting, not the app."),
        "tr": ("İğne Gününü Kaydırmak ve Gelen Hatırlatıcılar",
               "\"Günü değiştirebilir miyim?\" sorusunu etiketler tek koşullu cümleyle cevaplıyor. Gelmeyen hatırlatıcı ise neredeyse hep telefon ayarıdır."),
    },
    "articles/reading-a-weight-trend": {
        "en": ("Reading a Weight Trend When the Scale Stalls",
               "Weight peaks early in the week and bottoms out around Friday — that is published, not anecdote. What a trend line answers, and what it deliberately cannot."),
        "tr": ("Tartı Durduğunda Kilo Trendini Okumak",
               "Kilo hafta başında en yüksek, cuma civarında en düşük — bu yayımlanmış bir bulgu. Trend çizgisi neyi cevaplar, neyi bilerek cevaplamaz."),
    },
    "articles/side-effect-diary-that-helps": {
        "en": ("A Side-Effect Diary Your Doctor Can Actually Use",
               "The NIH lists six things a doctor asks about a symptom. Most diaries record one. What to write instead, plus the field that only matters on a weekly injection."),
        "tr": ("Doktorun Kullanabileceği Bir Yan Etki Günlüğü",
               "NIH, doktorun belirti hakkında sorduğu altı şeyi sayıyor. Çoğu günlük birini kaydeder. Onun yerine ne yazılmalı ve haftalık iğneye özel alan."),
    },
    "articles/travelling-with-a-glp1-pen": {
        "en": ("Flying With a GLP-1 Pen: What the Rules Say",
               "Medication is exempt from the 100 ml limit and gel ice packs pass even when melted — quoted from TSA. Plus the storage rule a trip can quietly break."),
        "tr": ("GLP-1 Kalemiyle Uçmak: Kurallar Ne Diyor",
               "İlaç 100 ml sınırından muaf, jel buz paketleri erimişken bile geçiyor — TSA'dan alıntı. Bir de yolculuğun sessizce bozabildiği saklama kuralı."),
    },
    "articles/hydration-on-a-glp1": {
        "en": ("Fluids on a GLP-1: What the Label Warns About",
               "No litre target — the label does not give one. It warns that vomiting and diarrhoea can cause dehydration and kidney problems, and says to report them."),
        "tr": ("GLP-1 ve Sıvı: Etiket Asıl Neyi Uyarıyor",
               "Litre hedefi yok — etiket vermiyor. Kusma ve ishalin sıvı kaybına ve böbrek sorununa yol açabileceğini uyarıyor ve bildirilmesini istiyor."),
    },
    "articles/health-app-privacy": {
        "en": ("Health App Privacy: What the Label Leaves Out",
               "Most health apps are not covered by HIPAA, and \"no tracking\" means something narrower than it reads. What Apple's words mean, and five questions to ask."),
        "tr": ("Sağlık Uygulaması Gizliliği: Etiketin Yazmadığı",
               "Çoğu sağlık uygulaması HIPAA kapsamında değil ve \"takip yok\" göründüğünden dar bir söz. Apple'ın kelimeleri ne diyor ve sorulacak beş soru."),
    },
    "articles/measurements-vs-scale": {
        "en": ("When the Tape Moves and the Scale Does Not",
               "They measure different things, and the same waist measured two ways gives two numbers. What makes a measurement comparable to your own last one."),
        "tr": ("Mezura Kımıldarken Tartı Kımıldamadığında",
               "Farklı şeyler ölçüyorlar ve aynı bel, iki yöntemle iki sayı veriyor. Bir ölçümü kendi bir öncekiyle karşılaştırılabilir kılan nedir."),
    },
    "articles/units-vs-milligrams": {
        "en": ("Units or Milligrams? There Is No One Conversion",
               "FDA logged patients taking five to twenty times the dose they meant to. A unit is a volume, not an amount — which is why no universal conversion exists."),
        "tr": ("Birim mi Miligram mı? Tek Bir Dönüşüm Yok",
               "FDA, majistral semaglutidde amaçlanan dozun beş ilâ yirmi katını yapan hastaları kayda geçti. Ünite bir hacimdir, miktar değil — neden evrensel bir dönüşüm yok."),
    },
    "shotsy-alternative": {
        "en": ("Shotsy Alternative — Bring Your GLP-1 History",
               "Moving off Shotsy? Dozify is built to read the export, shows the counts before anything is written, and names any column it did not recognise. Free, on your device."),
        "tr": ("Shotsy Alternatifi — GLP-1 Geçmişini Getir",
               "Shotsy'den mi çıkıyorsun? Dozify dışa aktarımı okumak için yapıldı, yazmadan önce sayıları gösterir, tanımadığı sütunu adıyla söyler. Ücretsiz, cihazında."),
    },
    "glapp-alternative": {
        "en": ("Glapp Alternative — Bring Your GLP-1 History",
               "Leaving Glapp? If you can get a CSV of your data, Dozify can read it, shows the counts before writing and names columns it could not place. Free, no upload."),
        "tr": ("Glapp Alternatifi — GLP-1 Geçmişini Getir",
               "Glapp'ten mi ayrılıyorsun? Verilerinin bir CSV'sini alabilirsen Dozify okuyabilir, yazmadan önce sayıları gösterir, yerleştiremediği sütunu söyler. Ücretsiz."),
    },
    "best-glp1-tracker-apps": {
        "en": ("Best GLP-1 Tracker Apps 2026: 7 Compared, With Sources",
               "MeAgain, Shotsy, Glowise, Pep AI, GlucoPal, DreamMe and Dozify compared from their own App Store listings: ratings, prices, Android, languages and features."),
        "tr": ("GLP-1 Takip Uygulamaları 2026: 7 Uygulama, Kaynaklı Karşılaştırma",
               "MeAgain, Shotsy, Glowise, Pep AI, GlucoPal, DreamMe ve Dozify kendi App Store sayfalarından karşılaştırıldı: puan, fiyat, Android, dil ve özellikler."),
    },
    "meagain-alternative": {
        "en": ("MeAgain Alternative: How Dozify Differs, With Sources",
               "MeAgain and Dozify compared from their own App Store listings: price, what is free, account, Android, languages and features, and when MeAgain is the better pick."),
        "tr": ("MeAgain Alternatifi: Dozify'ın Farkı, Kaynaklarıyla",
               "MeAgain ve Dozify kendi App Store sayfalarından karşılaştırıldı: fiyat, ücretsiz olan, hesap, Android, dil ve özellikler; MeAgain ne zaman daha iyi seçim."),
    },
    "pep-alternative": {
        "en": ("Pep Alternative: Pep, Pep AI and Dozify Compared",
               "Two GLP-1 apps are called Pep. Both compared with Dozify from their own App Store listings: price, what is free, account, Android and features."),
        "tr": ("Pep Alternatifi: Pep, Pep AI ve Dozify Karşılaştırması",
               "Pep adında iki GLP-1 uygulaması var. İkisi de kendi App Store sayfalarından Dozify ile karşılaştırıldı: fiyat, ücretsiz olan, hesap, Android ve özellikler."),
    },
    "glucopal-alternative": {
        "en": ("GlucoPal Alternative — Bring Your GLP-1 History",
               "Switching from GlucoPal? Dozify is built to read the export, shows the counts before anything is written, and lists the columns it ignored. Free, on your device."),
        "tr": ("GlucoPal Alternatifi — GLP-1 Geçmişini Getir",
               "GlucoPal'dan mı geçiyorsun? Dozify dışa aktarımı okumak için yapıldı, yazılmadan önce sayıları gösterir, okumadığı sütunları listeler. Ücretsiz, cihazında."),
    },
    "articles/wegovy-pill": {
        "en": ("Wegovy Pill: How the Daily Tablet Is Taken, Per the Label",
               "How the Wegovy pill (oral semaglutide 25 mg) is taken per its label: empty stomach, a little water, 30-minute wait. Missed doses, storage and pen switching."),
        "tr": ("Wegovy Hap: Günlük Tablet Nasıl Alınır, Prospektüs Ne Der",
               "Wegovy hap (ağızdan semaglutid) prospektüse göre nasıl alınır: aç karnına, az suyla, 30 dakika bekleyerek. Kaçırılan doz, saklama ve kalemden geçiş."),
    },
    "articles/glp1-vision-warning": {
        "en": ("Ozempic and Vision Loss: The FDA's New NAION Warning",
               "In November 2026 the FDA required a NAION warning on every GLP-1 label. What NAION is, the symptoms it lists, how rare it is and what to do if vision changes."),
        "tr": ("Ozempic ve Görme Kaybı: FDA'nın Yeni NAION Uyarısı",
               "FDA, Kasım 2026'da tüm GLP-1 prospektüslerine NAION uyarısını zorunlu tuttu. NAION nedir, belirtileri neler, ne kadar nadir, görme değişirse ne yapılır."),
    },
    "articles/glp1-smell-and-taste": {
        "en": ("Ozempic, Smell and Taste Changes: What Studies Show",
               "A 2026 study linked GLP-1s to more smell and taste complaints, still under 4 in 1,000 people. What the labels say, and why the perfume trend is not research."),
        "tr": ("Ozempic ve Koku, Tat Değişikliği: Araştırmalar Ne Diyor",
               "2026 çalışması GLP-1 ile koku ve tat şikâyetlerini daha sık buldu, yine de 1.000 kişide 4'ten az. Prospektüs ne diyor, parfüm akımı neden araştırma değil."),
    },
    "articles/saxenda-discontinued": {
        "en": ("Saxenda Discontinued in the US: What Novo Nordisk Says",
               "Novo Nordisk is discontinuing Saxenda in the US, last shipments late January 2027, for business reasons, not safety. What the notice says and what else exists."),
        "tr": ("Saxenda Piyasadan Çekiliyor: Novo Nordisk ABD'de Ne Dedi",
               "Novo Nordisk, Saxenda'yı ABD'de piyasadan çekiyor; son sevkiyat Ocak 2027 sonunda. Sebep güvenlik değil, ticari. Duyuru ne diyor, onaylı başka neler var."),
    },
    "articles/rybelsus-now-ozempic-pill": {
        "en": ("Ozempic Pill: Rybelsus Is Now Ozempic Tablets in the US",
               "Rybelsus 3, 7 and 14 mg became Ozempic tablets 1.5, 4 and 9 mg in the US in May 2026. What the label says about switching, and how it differs from Wegovy pill."),
        "tr": ("Ozempic Hap: Rybelsus ABD'de Artık Ozempic Tablet Oldu",
               "ABD'de Rybelsus 3, 7 ve 14 mg, Mayıs 2026'da Ozempic tablet 1,5, 4 ve 9 mg oldu. Prospektüs geçiş hakkında ne diyor, Wegovy haptan farkı ne?"),
    },
    "articles/kwikpen-doses-left": {
        "en": ("Mounjaro KwikPen: How to Count the Doses Left",
               "A Mounjaro KwikPen holds 4 weekly doses and has no counter. How to keep count, when the pen ends, and why the medicine left inside is not a fifth dose."),
        "tr": ("Mounjaro KwikPen'de Kalan Doz Nasıl Sayılır",
               "Mounjaro KwikPen 4 haftalık doz içerir ve sayacı yoktur. Sayım nasıl tutulur, kalem ne zaman biter ve içinde kalan ilaç neden beşinci doz değildir."),
    },
    "articles/glp1-dose-schedule": {
        "en": ("GLP-1 Dosage Chart: Semaglutide & Tirzepatide Steps by Label",
               "Semaglutide and tirzepatide dosage chart from each US label: start, weeks per step, maintenance, maximum and mL for Wegovy, Ozempic, Mounjaro and Zepbound."),
        "tr": ("GLP-1 Doz Takvimi ve Tablosu: Prospektüslerin Adımları",
               "Her ABD prospektüsünden semaglutid ve tirzepatid doz tablosu: başlangıç, adım süresi, idame, en yüksek güç ve mL. Wegovy, Ozempic, Mounjaro, Zepbound, Foundayo."),
    },
    "articles/food-noise": {
        "en": ("Food Noise on a GLP-1: What It Means and How to Track It",
               "What food noise means, as patients and researchers define it, why it may shift across your week, and how to log it next to your GLP-1 doses."),
        "tr": ("Yemek Gürültüsü (Food Noise): Nedir, Nasıl Takip Edilir",
               "Yemek gürültüsü (food noise) nedir, araştırmacılar nasıl tanımlıyor, hafta içinde neden değişebilir ve GLP-1 dozlarınızın yanında nasıl kaydedilir."),
    },
    "articles/protein-on-glp1": {
        "en": ("How Much Protein on Mounjaro or Wegovy? 1.2–1.6 g/kg",
               "How much protein on Mounjaro, Zepbound, Ozempic or Wegovy? Guidance says 1.2–1.6 g per kg a day. Which weight to use, and foods that help when appetite is low."),
        "tr": ("Mounjaro Kullanırken Ne Kadar Protein? 1,2–1,6 g/kg",
               "Mounjaro, Ozempic ya da Wegovy kullanırken günde ne kadar protein gerekir? Rehberler kilo başına 1,2–1,6 g diyor. Hangi kilo esas alınır, iştah azken ne yenir?"),
    },
    "ai-calorie-tracker": {
        "en": ("AI Calorie Counter for GLP-1 — Calories and Protein",
               "Snap a meal and Dozify drafts calories and protein per item, in your language. You edit and save it next to your GLP-1 doses and weight. Premium."),
        "tr": ("GLP-1 Kalori Takibi — Fotoğraftan Kalori ve Protein",
               "Öğününü fotoğrafla; Dozify kalori ve proteini kalem kalem, kendi dilinde taslak olarak çıkarsın. Düzenle, kaydet; GLP-1 dozlarının ve kilonun yanında dursun."),
    },
    "glp1-pill-tracker": {
        "en": ("Wegovy Pill Tracker — Daily GLP-1 Tablet Log",
               "Log Wegovy, Ozempic tablet, Rybelsus or Foundayo daily, with a free morning reminder and the label's empty-stomach note. One history with your pens."),
        "tr": ("Wegovy Hap Takibi — Günlük GLP-1 Tablet Kaydı",
               "Wegovy, Ozempic tablet, Rybelsus ya da Foundayo'yu her gün kaydet; ücretsiz sabah hatırlatıcısı ve prospektüsteki aç karnına notu yanında. Kalemle tek geçmiş."),
    },
    "mounjaro-tracker-app": {
        "en": ("Mounjaro Tracker App: Dose Day, Sites, Side Effects",
               "Track Mounjaro on iPhone: days to your next weekly dose, a dose-day reminder, injection-site rotation, weight and side effects. Free core features."),
        "tr": ("Mounjaro Takip Uygulaması: Doz Günü, Bölge, Yan Etki",
               "Mounjaro'yu iPhone'da takip et: sıradaki doza kalan gün, doz günü hatırlatıcısı, bölge rotasyonu, kilo ve yan etkiler. Temel özellikler ücretsiz."),
    },
    "ozempic-tracker-app": {
        "en": ("Ozempic Tracker App: Weekly Shot, Sites, Side Effects",
               "Track Ozempic on iPhone: days to your next weekly shot, a reminder on the day, site rotation, weight and side effects, and a PDF for your doctor."),
        "tr": ("Ozempic Takip Uygulaması: Haftalık İğne, Bölge, Yan Etki",
               "Ozempic'i iPhone'da takip et: sıradaki iğneye kalan gün, doz günü hatırlatıcısı, bölge rotasyonu, kilo, yan etkiler ve doktor için PDF."),
    },
    # English only: Zepbound is a US brand (see build-languages.PAGES).
    "zepbound-tracker-app": {
        "en": ("Zepbound Tracker App: Weekly Dose, Sites, Vials",
               "Track Zepbound on iPhone: days to your next weekly dose, a reminder on the day, site rotation, vial and KwikPen counts, weight and side effects."),
    },
    "glp1-protein-calculator": {
        "en": ("GLP-1 Protein Calculator: Grams a Day From Body Weight",
               "Work out a daily protein range on semaglutide or tirzepatide from your weight: 1.2–1.6 g/kg from the 2025 GLP-1 nutrition advisory, formula and sources shown."),
        "tr": ("GLP-1 Protein Hesaplama: Kilona Göre Günlük Gram",
               "Semaglutid ya da tirzepatid kullanırken günlük protein aralığını kilondan hesapla: 2025 GLP-1 beslenme bildirisindeki 1,2–1,6 g/kg, formül ve kaynaklarıyla."),
    },
    "glp1-fiber-water-calculator": {
        "en": ("Fiber and Water Calculator on a GLP-1 — Reference Values",
               "Daily fiber and water reference values for your age and sex from the US National Academies and EFSA, side by side, and what changes on a GLP-1."),
        "tr": ("GLP-1 Kullanırken Lif ve Su Hesaplama — Referans Değerler",
               "Yaşına ve cinsiyetine göre ABD Ulusal Akademileri ve EFSA'nın günlük lif ve su referans değerleri yan yana; GLP-1 kullanırken neyin değiştiği."),
    },
    "glp1-injection-calendar": {
        "en": ("Weekly GLP-1 Injection Calendar — Free .ics Download",
               "Pick your weekly injection day and get the next eight dates as an .ics file for Apple, Google or Outlook Calendar. Dates only: no dose, made in your browser."),
        "tr": ("Haftalık GLP-1 İğne Takvimi — Ücretsiz .ics İndir",
               "Haftalık iğne gününü seç, sonraki sekiz tarihi Apple, Google ya da Outlook takvimi için .ics dosyası olarak al. Yalnızca tarihler: doz yok, tarayıcında oluşur."),
    },
    "glp1-medication-level": {
        "en": ("GLP-1 Medication Level Chart — Estimated From Your Doses",
               "An estimated curve of how your GLP-1 builds up and fades between injections, drawn from your logged doses, beside your weight. An estimate, not a test."),
        "tr": ("İlaç Seviyesi Eğrisi — GLP-1 Vücutta Ne Kadar Kalır",
               "GLP-1 ilacının iğneler arasında nasıl birikip azaldığının, kaydettiğin dozlardan çizilen tahmini eğrisi; kilonun yanında. Ölçüm değil, tahmin."),
    },
}


# ---------------------------------------------------------------------------
# Legacy <meta name="keywords">.
#
# Google announced in 2009 that it does not use this tag for ranking and that
# has not changed; Bing treats it at best as noise. Nothing here moves a
# position. It is emitted because it costs nothing, carries no penalty, and
# smaller crawlers and site-search tools still read it.
#
# Derived from INTENT rather than written by hand, so a page's keywords can
# never claim a different target query than the page itself is written for —
# the same rule that keeps two pages from chasing one query.
# ---------------------------------------------------------------------------

CORE_KEYWORDS: dict[str, tuple[str, ...]] = {
    "en": ("glp-1", "glp1", "tracker", "ozempic", "wegovy", "mounjaro", "zepbound",
           "semaglutide", "tirzepatide", "injection", "dose", "weight", "side effects",
           "vial", "titration", "reminder"),
    "tr": ("glp-1", "glp1", "takip", "ozempic", "wegovy", "mounjaro", "zepbound",
           "semaglutid", "tirzepatid", "iğne", "doz", "kilo", "yan etki",
           "flakon", "titrasyon", "hatırlatıcı"),
}


def keywords(slug: str, lang: str) -> str:
    """Comma-separated keywords for one page: its own target query first."""
    terms: list[str] = []
    entry = INTENT.get(slug, {}).get(lang)
    if entry:
        terms.append(entry[1])
    terms.extend(CORE_KEYWORDS.get(lang, ()))
    seen: set[str] = set()
    out: list[str] = []
    for term in terms:
        key = term.casefold()
        if key not in seen:
            seen.add(key)
            out.append(term)
    return ", ".join(out)
