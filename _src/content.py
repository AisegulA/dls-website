# -*- coding: utf-8 -*-
"""Site content: every string in English and Turkish."""

SITE = 'https://www.digitallegalstudies.com'

T = {
'en': dict(
  learn='Learn', people='People', blog='Blog', research='Research', library='Library', subscribe='Subscribe', contact='Contact', legal='Legal',
  heroH='Where law meets data.',
  heroP='Digital Legal Studies is an open lab that turns international and Turkish law into data, code and teaching, guided by leading scholars of computational and empirical legal research.',
  heroB1='Start learning', heroB2='Get the weekly note', figA='A judgment’s paragraphs turning into rows of coded data', fig=['case', 'type', 'year'],
  wsH='Workshop Series', wsP='Computational legal studies for lawyers, one module a week. No computer science degree needed.', wsL='All modules →', mod='Module',
  abH='Advisory Board', abP='Leading scholars of computational and empirical approaches to international and comparative law.', abL='Meet the team →', tmH='Team',
  fbH='From the blog', fbL='All posts →', sbH='One case, one number, every week.', sbP='Short data notes on investment arbitration, read by academics and practitioners.',
  lrP='LexComputa is the DLS learning hub: from your first line of code to your first legal dataset.', lrWs='Five hands-on modules for lawyers and legal researchers, one a week.',
  blP='Short, data-minded notes on investment arbitration, regulation and law and technology.', blEn='', all='All', search='Search posts', noPosts='No posts match your search.', minRead='min read', back='← All posts', newer='Newer', older='Older', tags='Tags',
  rsP='The road ahead: what DLS is building, and what each project will give back to the people who use it. Our code is on <a href="https://github.com/AisegulA">GitHub</a>.', rsTo='Where it leads',
  lbP='The works and resources we rely on, curated for empirical and computational legal research.', lbR='Reading list', lbD='Databases, tools and labs',
  suP='Data notes on investment arbitration and Workshop Series updates, straight to your inbox. No more than one email a week.', suL='Email address', suB='Subscribe',
  ctH='Contact', ctP='Have an idea, a question, or just want to say hello? We would love to hear from you.',
  ft='© 2026 Digital Legal Studies · Content under CC BY-NC 4.0 unless stated otherwise', photo='Photo of', cover='Cover of',
  months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
  home='Home', notFound='Page not found', notFoundP='The page you are looking for has moved or does not exist.',
  desc='Digital Legal Studies is an open lab for empirical and computational legal research on international and Turkish law.'),
'tr': dict(
  learn='Öğren', people='Kadro', blog='Blog', research='Araştırma', library='Kütüphane', subscribe='Abone ol', contact='İletişim', legal='Yasal uyarı',
  heroH='Hukukun veriyle buluştuğu yer.',
  heroP='Digital Legal Studies, uluslararası hukuku ve Türk hukukunu veriye, koda ve eğitime dönüştüren açık bir laboratuvardır. Çalışmalarını hesaplamalı ve ampirik hukuk araştırmalarının önde gelen akademisyenlerinin rehberliğinde yürütür.',
  heroB1='Öğrenmeye başla', heroB2='Haftalık notu al', figA='Bir kararın paragraflarının kodlanmış veri satırlarına dönüşmesi', fig=['dava', 'tür', 'yıl'],
  wsH='Atölye Dizisi', wsP='Hukukçular için hesaplamalı hukuk, haftada bir modül. Bilgisayar bilimi eğitimi gerekmez.', wsL='Tüm modüller →', mod='Modül',
  abH='Danışma Kurulu', abP='Uluslararası ve karşılaştırmalı hukuka hesaplamalı ve ampirik yaklaşımların önde gelen akademisyenleri.', abL='Kadroyu tanıyın →', tmH='Ekip',
  fbH='Blogdan', fbL='Tüm yazılar →', sbH='Her hafta bir dava, bir sayı.', sbP='Yatırım tahkimi üzerine kısa veri notları; akademisyenler ve uygulayıcılar tarafından okunuyor.',
  lrP='LexComputa, DLS’nin öğrenme merkezi: ilk kod satırınızdan ilk hukuki veri setinize.', lrWs='Hukukçular ve hukuk araştırmacıları için beş uygulamalı modül, haftada bir. Atölyeler İngilizce yürütülür.',
  blP='Yatırım tahkimi, düzenleme ve hukuk ile teknoloji üzerine kısa, veri odaklı yazılar.', blEn='Yazılar İngilizce yayımlanmaktadır; özetler Türkçedir.', all='Tümü', search='Yazılarda ara', noPosts='Aramanızla eşleşen yazı yok.', minRead='dk okuma', back='← Tüm yazılar', newer='Daha yeni', older='Daha eski', tags='Etiketler',
  rsP='Önümüzdeki yol: DLS’nin neler inşa ettiği ve her projenin onu kullananlara ne kazandıracağı. Kodlarımız <a href="https://github.com/AisegulA">GitHub</a>’da.', rsTo='Nereye varıyor',
  lbP='Ampirik ve hesaplamalı hukuk araştırmaları için seçtiğimiz ve dayandığımız eserler ve kaynaklar.', lbR='Okuma listesi', lbD='Veri tabanları, araçlar ve laboratuvarlar',
  suP='Yatırım tahkimi üzerine veri notları ve Atölye Dizisi duyuruları doğrudan e-posta kutunuza. Haftada en fazla bir e-posta.', suL='E-posta adresi', suB='Abone ol',
  ctH='İletişim', ctP='Bir fikriniz, bir sorunuz mu var, ya da sadece merhaba mı demek istiyorsunuz? Sizden haber almaktan memnuniyet duyarız.',
  ft='© 2026 Digital Legal Studies · Aksi belirtilmedikçe içerik CC BY-NC 4.0 lisansı altındadır', photo='Fotoğraf:', cover='Kapak:',
  months=['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara'],
  home='Ana sayfa', notFound='Sayfa bulunamadı', notFoundP='Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir.',
  desc='Digital Legal Studies, uluslararası hukuk ve Türk hukuku üzerine ampirik ve hesaplamalı hukuk araştırmaları için açık bir laboratuvardır.'),
}

CATS = {
  'Investment Arbitration': {'en': 'Investment Arbitration', 'tr': 'Yatırım Tahkimi'},
  'Regulation & Policy': {'en': 'Regulation & Policy', 'tr': 'Düzenleme ve Politika'},
  'Law & Technology': {'en': 'Law & Technology', 'tr': 'Hukuk ve Teknoloji'},
  'Legal Data & Methods': {'en': 'Legal Data & Methods', 'tr': 'Hukuki Veri ve Yöntem'},
}
# Posts that carry no category in Wix
CAT_FIX = {
  'can-jurisdiction-depend-on-how-the-dispute-is-characterised': 'Investment Arbitration',
  'a-record-year-for-icsid-what-the-fy2026-numbers-reveal': 'Investment Arbitration',
  'an-arbitration-financed-in-instalments': 'Investment Arbitration',
  'eu-greenland-fdi-screening-critical-minerals': 'Regulation & Policy',
}

TAG_TR = {
 'ICSID': 'ICSID', 'Enforcement': 'Tenfiz', 'Arbitration Funding': 'Tahkim finansmanı', 'State Immunity': 'Devlet bağışıklığı', 'Argentina': 'Arjantin',
 'Parallel Proceedings': 'Paralel yargılamalar', 'Jurisdiction': 'Yargı yetkisi', 'ICC Arbitration': 'ICC tahkimi', 'Contract Interpretation': 'Sözleşme yorumu',
 'Third-Party Funding': 'Üçüncü taraf finansmanı', 'Ghana': 'Gana', 'Investment Arbitration': 'Yatırım tahkimi', 'Capital Markets': 'Sermaye piyasaları',
 'Empirical Legal Studies': 'Ampirik hukuk çalışmaları', 'Mining': 'Madencilik', 'Mexico': 'Meksika', 'UNCTAD': 'UNCTAD', 'Critical Minerals': 'Kritik mineraller',
 'Legal Data': 'Hukuki veri', 'Competition Law': 'Rekabet hukuku', 'AI and Law': 'Yapay zekâ ve hukuk', 'Digital Governance': 'Dijital yönetişim',
 'Legal Services Regulation': 'Hukuki hizmetlerin düzenlenmesi', 'BIT': 'İkili yatırım anlaşmaları', 'Ukraine': 'Ukrayna', 'Fair and Equitable Treatment': 'Adil ve hakkaniyete uygun muamele',
 'Lebanon': 'Lübnan', 'Geopolitics': 'Jeopolitik', 'Panama': 'Panama', 'Infrastructure': 'Altyapı', 'Concessions': 'İmtiyazlar', 'National Investment Laws': 'Ulusal yatırım kanunları',
 'FDI Screening': 'Yabancı yatırım taraması', 'Saudi Arabia': 'Suudi Arabistan', 'Investment Screening': 'Yatırım taraması', 'Greenland': 'Grönland', 'ISDS': 'ISDS',
 'Sanctions': 'Yaptırımlar', 'Copyright': 'Telif hakkı', 'Machine-Readable Law': 'Makinece okunabilir hukuk', 'Singapore': 'Singapur', 'SICC': 'SICC', 'Energy Transition': 'Enerji dönüşümü',
}

# Turkish summaries, in feed order (newest first)
DESC_TR = [
 'İngiltere Temyiz Mahkemesi, bir ICSID kararının borçlu devletin rızası olmadan devredilemeyeceğine hükmetti. Avustralya mahkemeleri ise tersini söylemişti.',
 'Singapur Temyiz Mahkemesi, İspanya’nın bir ICSID kararına karşı ileri sürdüğü bağışıklık savunmasını reddetti. Belirleyici olan, İspanya’nın tahkime değil 54. maddeye verdiği rızaydı.',
 'ABD İkinci Daire Temyiz Mahkemesi’nde kaybeden Petersen hissedarları ICSID’e başvurdu. Sözleşmeye dayalı talepler başarısız olduğunda anlaşmaya dayalı talepler sonuç verebilir mi?',
 'Bir İspanyol tersanesi ile Uruguay Deniz Kuvvetleri, iki devriye gemisinin neden hiç teslim edilmediği konusunda anlaşamıyor. Şimdi de uyuşmazlığın nerede görüleceği konusunda anlaşamıyorlar.',
 'ICSID’in yeni dava yükü raporu kayıtlardaki en yoğun yılı gösteriyor ve yatırımcı–devlet tahkiminin ne kadarının petrol, gaz ve madencilik davalarına dayandığını ortaya koyuyor; bu davaların bir kısmı dışarıdan yatırımcılarca sessizce finanse ediliyor.',
 'Cassius Investments, Gbane altın projesi nedeniyle Gana’ya karşı arkasında bir yatırım anlaşması olmadan tahkim yürütüyor ve davayı halka açık hisse satışlarıyla adım adım finanse ediyor.',
 'İptal edilen tek bir lityum projesi; üç ICSID yargılaması, bekleyen bir birleştirme talebi ve kamuya açıklanmış bir finansman sağlayıcı. Sonora neden alışılmadık ölçüde temiz bir vaka çalışması?',
 'Jupiter Lithium – Nijerya davası küçük ama hızla büyüyen bir grupta yer alıyor: UNCTAD, 1987’den bu yana enerji dönüşümü mineralleriyle ilgili yalnızca 51 ISDS davası kaydetmiş; bunların altısı yalnızca 2024’te açılmış.',
 'İngiltere rekabet otoritesi, sonunda bir birleşme olmadığına karar verdiği bir ortaklığı on beş ay boyunca inceledi.',
 'Yönetim hizmetleri şirketi (MSO) modeli, özel sermaye fonlarının hukuk bürolarına teknik olarak sahip olmadan girmesinin yolu.',
 'Ukrayna’nın yatırım anlaşmalarından doğan riskleri işgalle birlikte durmadı; daha da karmaşık hâle geldi.',
 'Al Habtoor Group’un Lübnan’a karşı açtığı 1,7 milyar dolarlık dava ve bir bankacılık krizinin tahkime nasıl taşındığına dair söyledikleri.',
 'Panama’nın CK Hutchison liman imtiyazlarını iptal etmesi 2 milyar dolarlık bir ICC tahkimini başlattı; etkileri ise bu davanın çok ötesine uzanıyor. Uyuşmazlıkların yayılma etkilerini ölçmek için bir gerekçe.',
 'Suudi Arabistan, Nitelikli Yabancı Yatırımcı statüsünü kaldırdı ama yüzde 49’luk yabancı payı sınırını korudu.',
 'Avrupa Birliği kendi yatırım tarama kurallarını sıkılaştırırken Grönland da aynı kritik mineraller için kendi yabancı yatırım tarama yasasını yürürlüğe koydu.',
 'Büyük hukuk bürolarının 2026 tahkim öngörülerinin üzerinde birleştiği noktalar ve asıl ilginç olanın neden bu uzlaşmanın kendisi olduğu.',
 'Yayıncılar, yapay zekâ eğitimi nedeniyle Google’a karşı açılmış bir grup davasına katılmak istiyor; bu usul adımı göründüğünden daha önemli.',
 'Yatırımcı–devlet uyuşmazlıkları üzerine araştırmaların çoğu anlaşmaları inceler. UNCTAD’ın yeni raporu ise ulusal yatırım kanunlarını inceliyor ve aynı risklerin daha açık bir yerde durduğunu gösteriyor.',
 'Singapur Uluslararası Ticaret Mahkemesi onuncu yılını dolduruyor ve tahkimin işine giderek daha çok benzeyen görevler üstleniyor.',
 'UNCTAD’ın Dünya Yatırım Raporu 2025, doğrudan yabancı yatırımların üst üste ikinci yıl düştüğünü gösteriyor: Avrupa’da sert bir düşüş, Kuzey Amerika’da artış. Bu ayrışma ne anlama geliyor?',
]

U = {'o': {'en': 'University of Ottawa', 'tr': 'Ottawa Üniversitesi'}, 'z': {'en': 'University of Zurich', 'tr': 'Zürih Üniversitesi'},
     'k': {'en': 'Koç University', 'tr': 'Koç Üniversitesi'}, 'h': {'en': 'Hamad Bin Khalifa University', 'tr': 'Hamad Bin Khalifa Üniversitesi'},
     'y': {'en': 'Özyeğin University', 'tr': 'Özyeğin Üniversitesi'}, 'hv': {'en': 'Harvard University', 'tr': 'Harvard Üniversitesi'},
     'm': {'en': 'Istanbul Medeniyet University', 'tr': 'İstanbul Medeniyet Üniversitesi'}, 't': {'en': 'University of Tübingen', 'tr': 'Tübingen Üniversitesi'}}
R = {'sjd': {'en': 'S.J.D. Candidate', 'tr': 'S.J.D. Adayı'}, 'phd': {'en': 'PhD Candidate', 'tr': 'Doktora Adayı'},
     'ap': {'en': 'Assistant Professor', 'tr': 'Dr. Öğr. Üyesi'}, 'fc': {'en': 'Founder & Coordinator', 'tr': 'Kurucu ve Koordinatör'}}
BOARD = [('Wolfgang Alschner', 'o', 'https://ca.linkedin.com/in/wolfgang-alschner-64499343'), ('Tilmann Altwicker', 'z', 'https://ch.linkedin.com/in/tilmann-altwicker-69b145123'),
         ('Merih Angın', 'k', 'https://tr.linkedin.com/in/merih-angin-86090553'), ('Georgios Dimitropoulos', 'h', 'https://lu.linkedin.com/in/georgios-dimitropoulos-a9014831'),
         ('H. Akın Ünver', 'y', 'https://tr.linkedin.com/in/akinunver')]
TEAM = [('Aişe Gül Akkoyun', ['fc', 'phd'], 'z', 'https://www.linkedin.com/in/ai%C5%9Fe-g%C3%BCl-akkoyun-758016150/'),
        ('Tiran Bajgiran', ['sjd'], 'hv', 'https://ca.linkedin.com/in/tiranbajgiran'), ('Abdurrahman Erol', ['ap'], 'm', 'https://nl.linkedin.com/in/abdurrahman-erol'),
        ('Amna Zaman', ['sjd'], 'h', 'https://qa.linkedin.com/in/amna-zaman-98b37b89'), ('Bilge Kaan Güner', ['phd'], 't', 'https://de.linkedin.com/in/bilgekaanguner')]

CLS = {'en': ['What Is Computational Legal Studies?', 'Law as Data', 'Getting Started with Python', 'Reading and Cleaning Legal Texts in Python', 'Making Your First Legal Dataset'],
       'tr': ['Hesaplamalı Hukuk Nedir?', 'Veri Olarak Hukuk', 'Python’a İlk Adım', 'Python ile Hukuki Metinleri Okumak ve Temizlemek', 'İlk Hukuki Veri Setinizi Oluşturmak']}
TR_COURSE = ['Veri nedir, hukuki veri nedir?', 'Bir tabloyu okumak', 'Saymak ve oranlamak', 'İlk grafik', 'İki grubu karşılaştırmak', 'Sonucun sınırları']

PROJECTS = [
 ({'en': 'ISDS by Numbers', 'tr': 'ISDS by Numbers'},
  {'en': 'Weekly notes that read one investment case as data: who brought the claim, against which State, under which instrument and with what outcome.', 'tr': 'Her hafta bir yatırım davasını veri olarak okuyan notlar: davayı kim, hangi devlete karşı, hangi belgeye dayanarak açtı ve sonuç ne oldu.'},
  {'en': 'ISDS Enforcement Watch, a public, searchable map of where investment awards are enforced and with what result, built for practitioners, journalists and students as well as researchers.', 'tr': 'ISDS Enforcement Watch: yatırım tahkimi kararlarının nerede ve hangi sonuçla tenfiz edildiğini gösteren, herkese açık ve aranabilir bir harita. Araştırmacıların yanı sıra uygulayıcılar, gazeteciler ve öğrenciler için.'}),
 ({'en': 'Turkish Court Text Preprocessing', 'tr': 'Türk Mahkeme Kararları Ön İşleme Projesi'},
  {'en': 'A standard pipeline to clean, segment and label Turkish civil and administrative court decisions by paragraph type: request, reasoning and conclusion.', 'tr': 'Hukuk ve idari yargı kararlarını temizlemek, bölümlere ayırmak ve paragraf türüne (talep, gerekçe, hüküm) göre etiketlemek için standart bir iş akışı.'},
  {'en': 'A Decision Reader, where anyone can paste a judgment and see its structure highlighted, together with the open-source code behind it.', 'tr': 'Herkesin bir kararı yapıştırıp yapısını renkli olarak görebileceği bir Karar Okuyucu ve onun arkasındaki açık kaynak kod.'}),
 ({'en': 'Judicial Divergence in EU Sanctions Enforcement', 'tr': 'AB Yaptırımlarının Uygulanmasında Yargısal Farklılaşma'},
  {'en': 'How national courts and the Court of Justice of the EU differ on rights-based reasoning and proportionality, studied through doctrinal classification and NLP-assisted tagging.', 'tr': 'Ulusal mahkemeler ile Avrupa Birliği Adalet Divanı’nın hak temelli gerekçelendirme ve ölçülülük konusunda nasıl ayrıştığı; doktriner sınıflandırma ve NLP destekli etiketleme ile.'},
  {'en': 'A comparative briefing for practitioners, with the code published on GitHub.', 'tr': 'Uygulayıcılar için karşılaştırmalı bir bilgi notu; kod GitHub’da.'}),
 ({'en': 'Mapping Investment Treaty Commitments', 'tr': 'Yatırım Anlaşması Taahhütlerinin Haritalanması'},
  {'en': 'Extracting investor–State dispute settlement, expropriation and most-favoured-nation clauses from bilateral investment treaties, building on UNCTAD’s IIA Mapping Project.', 'tr': 'UNCTAD’ın IIA Haritalama Projesi’nden yararlanarak ikili yatırım anlaşmalarındaki yatırımcı–devlet uyuşmazlık çözümü, kamulaştırma ve en çok kayırılan ulus hükümlerinin çıkarılması.'},
  {'en': 'Clause-by-clause tables that negotiators and students can browse.', 'tr': 'Müzakerecilerin ve öğrencilerin inceleyebileceği, hüküm hüküm tablolar.'}),
 ({'en': 'KVKK–GDPR Comparative Tracker', 'tr': 'KVKK–GDPR Karşılaştırmalı İzleyici'},
  {'en': 'An article-by-article comparison of Turkey’s Personal Data Protection Law (KVKK) and the EU General Data Protection Regulation, showing where the two converge and where they diverge.', 'tr': '6698 sayılı Kişisel Verilerin Korunması Kanunu ile AB Genel Veri Koruma Tüzüğü’nün madde madde karşılaştırması: ikisinin nerede yakınlaştığı ve nerede ayrıştığı.'},
  {'en': 'Comparison tables and research notes.', 'tr': 'Karşılaştırma tabloları ve araştırma notları.'}),
]

BOOKS = [('01', 'Hans Zeisel', 'Say It with Figures (6th ed.)', 1985), ('02', 'John Henry Schlegel', 'American Legal Realism and Empirical Social Science', 1995),
 ('03', 'Peter Cane & Mark Tushnet (eds.)', 'The Oxford Handbook of Legal Studies', 2003), ('04', 'Mike McConville & Wing Hong Chui (eds.)', 'Research Methods for Law', 2007),
 ('05', 'Robert M. Lawless, Jennifer K. Robbennolt & Thomas S. Ulen', 'Empirical Methods in Law', 2009), ('06', 'Peter Cane & Herbert M. Kritzer (eds.)', 'The Oxford Handbook of Empirical Legal Research', 2010),
 ('08', 'Dawn Watkins & Mandy Burton (eds.)', 'Research Methods in Law', 2013), ('07', 'Yun-chien Chang (ed.)', 'Empirical Legal Analysis', 2014),
 ('09', 'Lee Epstein & Andrew D. Martin', 'An Introduction to Empirical Legal Research', 2014), ('10', 'Frans L. Leeuw with Hans Schmeets', 'Empirical Legal Research: A Guidance Book for Lawyers, Legislators and Regulators', 2016),
 ('11', 'Robert M. Lawless, Jennifer K. Robbennolt & Thomas S. Ulen', 'Empirical Methods in Law (2nd ed.)', 2016), ('12', 'Dawn Watkins & Mandy Burton (eds.)', 'Research Methods in Law (2nd ed.)', 2017),
 ('13', 'Ed Walters (ed.)', 'Data-Driven Law', 2018), ('14', 'Willem H. van Boom, Pieter Desmet & Peter Mascini (eds.)', 'Empirical Legal Research in Action', 2018),
 ('15', 'Michael A. Livermore & Daniel N. Rockmore (eds.)', 'Law as Data', 2019), ('16', 'Kees van den Bos', 'Empirical Legal Research: A Primer', 2020),
 ('17', 'Ryan Whalen (ed.)', 'Computational Legal Studies', 2020), ('18', 'Woodrow Barfield (ed.)', 'The Cambridge Handbook of the Law of Algorithms', 2020),
 ('19', 'Herbert M. Kritzer', 'Advanced Introduction to Empirical Legal Research', 2021), ('20', 'Catrien Bijleveld', 'Research Methods for Empirical Legal Studies: An Introduction', 2023)]

KT = {'d': {'en': 'Data', 'tr': 'Veri'}, 't': {'en': 'Tool', 'tr': 'Araç'}, 'l': {'en': 'Lab', 'tr': 'Laboratuvar'}}
DBS = [
 ('d', 'HUDOC (ECtHR)', 'https://hudoc.echr.coe.int', {'en': 'Decisions of the European Court of Human Rights, with structured search filters.', 'tr': 'Avrupa İnsan Hakları Mahkemesi kararları; yapılandırılmış arama filtreleriyle.'}),
 ('d', 'UNCTAD Investment Dispute Settlement Navigator', 'https://investmentpolicy.unctad.org/investment-dispute-settlement', {'en': 'Case-level data on investor–State disputes, filterable by issue, sector and outcome.', 'tr': 'Yatırımcı–devlet uyuşmazlıklarına ilişkin dava düzeyinde veri; konuya, sektöre ve sonuca göre süzülebilir.'}),
 ('d', 'UNCTAD IIA Mapping Project', 'https://investmentpolicy.unctad.org/international-investment-agreements/iia-mapping', {'en': 'The mapped content of more than 2,500 international investment agreements.', 'tr': '2.500’den fazla uluslararası yatırım anlaşmasının haritalanmış içeriği.'}),
 ('d', 'ICSID Caseload Statistics', 'https://icsid.worldbank.org/resources/publications/icsid-caseload-statistics', {'en': 'ICSID’s regular statistical reports on its caseload, for trend analysis.', 'tr': 'ICSID’in dava yüküne ilişkin düzenli istatistik raporları; eğilim analizi için.'}),
 ('d', 'Caselaw Access Project (Harvard)', 'https://case.law/about/', {'en': 'Full-text US case law from 1658 to 2018.', 'tr': '1658–2018 arası ABD içtihadının tam metinleri.'}),
 ('d', 'CourtListener', 'https://www.courtlistener.com/', {'en': 'US federal and state court opinions, with an API.', 'tr': 'ABD federal ve eyalet mahkemesi kararları; API erişimiyle.'}),
 ('d', 'Mapping Investment Treaties', 'http://mappinginvestmenttreaties.com/', {'en': 'Visualisations of bilateral investment treaty networks and content.', 'tr': 'İkili yatırım anlaşması ağlarının ve içeriklerinin görselleştirmeleri.'}),
 ('t', 'LexNLP', 'https://opensource.legal/projects/LexNLP', {'en': 'An NLP toolkit for extracting structure from contracts, pleadings and decisions.', 'tr': 'Sözleşmelerden, dilekçelerden ve kararlardan yapı çıkarmak için bir doğal dil işleme araç seti.'}),
 ('t', 'Data Science for Lawyers', 'http://DataScienceForLawyers.org', {'en': 'A practical guide to Python, data science and machine learning for lawyers.', 'tr': 'Hukukçular için Python, veri bilimi ve makine öğrenmesine pratik bir rehber.'}),
 ('l', 'Center for Legal Data Science (UZH)', 'https://www.clds.uzh.ch/en.html', {'en': 'Empirical legal data analysis at the University of Zurich.', 'tr': 'Zürih Üniversitesi’nde ampirik hukuki veri analizi.'}),
 ('l', 'AI Law Tübingen', 'https://www.ailaw-tuebingen.eu/', {'en': 'Empirical legal technology research combining NLP and structured data.', 'tr': 'Doğal dil işlemeyi yapılandırılmış veriyle birleştiren ampirik hukuk teknolojisi araştırmaları.'}),
 ('l', 'Computational Law Lab', 'https://complawlab.com/', {'en': 'Research at the intersection of law, data and computational design.', 'tr': 'Hukuk, veri ve hesaplamalı tasarımın kesişiminde araştırmalar.'}),
 ('l', 'TradeLab', 'https://tradelab.org/', {'en': 'Practitioner-facing legal research projects, often drawing on empirical evidence.', 'tr': 'Uygulamaya yönelik, çoğunlukla ampirik verilere dayanan hukuk araştırması projeleri.'}),
]

LEGAL = {
'en': [('h2', 'Disclaimer'),
 ('p', 'Digital Legal Studies (DLS) is an independent academic platform that curates and analyses publicly available legal data and research. While we strive to ensure the accuracy and relevance of the materials shared, DLS does not guarantee the completeness, timeliness, or legal validity of the content.'),
 ('p', 'The tools, databases, and analyses referenced on this site—such as treaty corpora, machine-readable texts, and computational legal methods—are intended for academic and informational purposes only. They do not constitute legal advice or official documentation.'),
 ('p', 'DLS is not affiliated with any public institution, court, or intergovernmental body unless explicitly stated. Users are encouraged to cross-check primary sources and consult legal professionals where necessary.'),
 ('p', 'By using this site, you accept that DLS and its contributors bear no liability for any reliance placed on the information provided herein.'),
 ('h2', 'Conditions of Use'),
 ('p', 'You may use the Digital Legal Studies (DLS) platform free of charge for non-commercial academic, research, or educational purposes. All other rights are reserved.'),
 ('p', 'You are not permitted to:'),
 ('ul', ['Redistribute or reproduce the content of this site for commercial purposes;', 'Download, replicate, or mirror the entire website, in whole or in part, for digital or offline distribution, without prior written consent.']),
 ('p', 'DLS is not an official repository of legal instruments. For official texts, we recommend consulting primary sources such as national legal gazettes, international organizations (e.g., UNCTAD, UNCITRAL), or government websites.'),
 ('p', 'This website may contain links to external sites. DLS has no control over the content or privacy policies of third-party sites and does not endorse their materials or operators.'),
 ('p', 'Unless otherwise specified, content published on this site is available under the Creative Commons Attribution–NonCommercial 4.0 International License (CC BY-NC 4.0).'),
 ('h2', 'Data Protection Policy'),
 ('p', 'DLS respects and protects the privacy of all its users. Our data protection policy is as follows:'),
 ('ul', ['Any personal data (e.g., name, email) submitted via contact forms is provided voluntarily.', 'This information is used solely to respond to user queries or share relevant project updates, if requested.', 'Personal data is stored securely, treated confidentially, and is never shared with third parties without your consent.', 'DLS does not sell, lease, or use any data for commercial purposes.', 'We do not use advertising cookies or third-party tracking services.', 'We collect limited, anonymous information (e.g., page visits, country of access) strictly for analytics and site improvement.', 'Users may request the deletion of their contact information at any time by contacting us directly.'])],
'tr': [('h2', 'Yasal Uyarı'),
 ('p', 'Digital Legal Studies (DLS), kamuya açık hukuki verileri ve araştırmaları derleyen ve analiz eden bağımsız bir akademik platformdur. Paylaşılan materyallerin doğruluğunu ve güncelliğini sağlamaya özen göstersek de DLS, içeriğin eksiksizliğini, güncelliğini veya hukuki geçerliliğini garanti etmez.'),
 ('p', 'Bu sitede atıf yapılan araçlar, veri tabanları ve analizler (anlaşma derlemleri, makinece okunabilir metinler ve hesaplamalı hukuk yöntemleri gibi) yalnızca akademik ve bilgilendirme amaçlıdır. Hukuki danışmanlık veya resmî belge niteliği taşımazlar.'),
 ('p', 'Açıkça belirtilmedikçe DLS herhangi bir kamu kurumu, mahkeme veya hükümetlerarası kuruluşla bağlantılı değildir. Kullanıcıların birincil kaynakları kontrol etmeleri ve gerektiğinde bir hukuk profesyoneline danışmaları önerilir.'),
 ('p', 'Bu siteyi kullanarak, burada sunulan bilgilere dayanılmasından DLS’nin ve katkıda bulunanların sorumlu tutulamayacağını kabul etmiş olursunuz.'),
 ('h2', 'Kullanım Koşulları'),
 ('p', 'Digital Legal Studies (DLS) platformunu ticari olmayan akademik, araştırma veya eğitim amaçlarıyla ücretsiz olarak kullanabilirsiniz. Diğer tüm hakları saklıdır.'),
 ('p', 'Aşağıdakileri yapmanız yasaktır:'),
 ('ul', ['Bu sitenin içeriğini ticari amaçlarla yeniden dağıtmak veya çoğaltmak;', 'Önceden yazılı izin almadan sitenin tamamını veya bir kısmını dijital ya da çevrimdışı dağıtım amacıyla indirmek, kopyalamak veya yansılamak.']),
 ('p', 'DLS resmî bir hukuki belge deposu değildir. Resmî metinler için resmî gazeteler, uluslararası kuruluşlar (örneğin UNCTAD, UNCITRAL) veya devlet internet siteleri gibi birincil kaynaklara başvurmanızı öneririz.'),
 ('p', 'Bu site dış bağlantılar içerebilir. DLS’nin üçüncü taraf sitelerin içeriği veya gizlilik politikaları üzerinde bir denetimi yoktur ve bu sitelerin materyallerini ya da işletmecilerini onaylamaz.'),
 ('p', 'Aksi belirtilmedikçe bu sitede yayımlanan içerik, Creative Commons Atıf–GayriTicari 4.0 Uluslararası Lisansı (CC BY-NC 4.0) altında kullanılabilir.'),
 ('h2', 'Kişisel Verilerin Korunması'),
 ('p', 'DLS, tüm kullanıcılarının mahremiyetine saygı gösterir ve onu korur. Kişisel verilerin korunmasına ilişkin politikamız şöyledir:'),
 ('ul', ['İletişim formları aracılığıyla iletilen kişisel veriler (örneğin ad, e-posta) gönüllü olarak sağlanır.', 'Bu bilgiler yalnızca kullanıcı sorularını yanıtlamak veya talep edilmesi hâlinde ilgili proje güncellemelerini paylaşmak için kullanılır.', 'Kişisel veriler güvenli biçimde saklanır, gizli tutulur ve rızanız olmadan üçüncü taraflarla asla paylaşılmaz.', 'DLS hiçbir veriyi satmaz, kiralamaz veya ticari amaçla kullanmaz.', 'Reklam çerezleri veya üçüncü taraf izleme hizmetleri kullanmayız.', 'Yalnızca analiz ve siteyi iyileştirme amacıyla sınırlı, anonim bilgiler (örneğin sayfa ziyaretleri, erişilen ülke) toplarız.', 'Kullanıcılar, bizimle doğrudan iletişime geçerek iletişim bilgilerinin silinmesini her zaman talep edebilir.'])],
}

# ---------------------------------------------------------------- home page (quiet, text-led)
HOME = {
    'en': {
        'h1': 'Where <em>Law</em> Meets <em>Data</em>',
        'b2': 'Our research',
        'fe': 'Foundations',
        'fp': [
            'Digital Legal Studies is an open-source academic platform for data-driven legal research. It brings the methods of empirical and computational social science to international and Turkish law.',
            'The work moves along three lines: turning legal texts such as arbitral awards, treaties and court decisions into structured data; teaching lawyers to read and analyse that data themselves; and publishing short, evidence-based notes on investment arbitration, regulation, and law and technology.',
            'Everything is built in the open. Code, data and course materials are shared so that others can check, reuse and extend them.',
        ],
        'facts': [('Open source', 'Code, data, teaching'), ('Bilingual', 'English and Turkish'), ('Empirical', 'Evidence before opinion')],
        'we': 'LexComputa', 'ae': 'Guidance', 'be': 'Latest', 'se': 'Newsletter',
    },
    'tr': {
        'h1': 'Hukuk ile <em>verinin</em> buluştuğu yer',
        'b2': 'Araştırmalarımız',
        'fe': 'Temeller',
        'fp': [
            'Digital Legal Studies, veriye dayalı hukuk araştırmaları için açık kaynaklı bir akademik platformdur. Ampirik ve hesaplamalı sosyal bilim yöntemlerini uluslararası hukuka ve Türk hukukuna taşır.',
            'Çalışmalar üç hatta ilerler: tahkim kararları, antlaşmalar ve mahkeme kararları gibi hukuki metinleri yapılandırılmış veriye dönüştürmek; hukukçulara bu veriyi kendileri okuyup çözümlemeyi öğretmek; yatırım tahkimi, düzenleme ve hukuk ile teknoloji üzerine kısa, kanıta dayalı notlar yayımlamak.',
            'Her şey açık biçimde üretilir. Kod, veri ve ders materyalleri, başkalarının denetleyebilmesi, yeniden kullanabilmesi ve geliştirebilmesi için paylaşılır.',
        ],
        'facts': [('Açık kaynak', 'Kod, veri, eğitim'), ('İki dilli', 'İngilizce ve Türkçe'), ('Ampirik', 'Önce kanıt, sonra görüş')],
        'we': 'LexComputa', 'ae': 'Rehberlik', 'be': 'Son yazılar', 'se': 'Bülten',
    },
}
