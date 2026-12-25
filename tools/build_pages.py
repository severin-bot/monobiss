#!/usr/bin/env python3
"""Erzeugt die Unterseiten von monobiss.at (DE + EN):
  /sorten/<id>/            Sortenseiten Deutsch
  /en/flavours/<id>/       Sortenseiten Englisch
  /sorten/, /en/flavours/  Übersicht
  /ratgeber/<slug>/, /en/guide/<slug>/  Ratgeber-Artikel
  sitemap.xml
Aufruf: python3 tools/build_pages.py   (aus dem Repo-Ordner)
Texte hier ändern, nicht in den erzeugten HTML-Dateien."""
import html, json, os, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://monobiss.at"
TODAY = datetime.date.today().isoformat()
PUBLISHED = "2026-12-19"  # Erstveröffentlichung der Ratgeber
PRICE = "8.90"

# ---------- Sorten ----------
F = [
 dict(id="kaninchen", name="MonoHase", color="#b98b6e", de=dict(p="Kaninchen", t="weich-zäh, gut teilbar"), en=dict(p="rabbit", t="chewy, easy to break"),
  dei="Kaninchen ist für viele Hunde eine Proteinquelle, die sie bisher selten gefressen haben. Genau deshalb wird es bei Futtermittel-Unverträglichkeiten gern zum Austesten eingesetzt. MonoHase besteht aus 100 % Kaninchen, schonend luftgetrocknet, ohne Getreide, Zucker oder Zusatzstoffe.",
  eni="Rabbit is a protein many dogs have rarely eaten before. That is exactly why it is often used to test for food intolerances. MonoHase is 100% rabbit, gently air-dried, with no grain, sugar or additives.",
  fit=["Ausschlussdiät (nach Absprache mit der Tierarztpraxis)","Hunde, die Huhn oder Rind nicht vertragen","kleine und große Hunde"],
  fiten=["elimination diets (agreed with your vet)","dogs that don't tolerate chicken or beef","small and large dogs"]),
 dict(id="hirsch", name="MonoHirsch", color="#7a4b2a", de=dict(p="Hirsch", t="kräftig, fest"), en=dict(p="deer", t="firm and hearty"),
  dei="Hirschfleisch ist mager und kräftig im Geschmack. MonoHirsch besteht aus 100 % Hirsch, luftgetrocknet, ohne Getreide und ohne Zucker. Ein Wild-Snack für Hunde, die etwas Besonderes mögen.",
  eni="Deer meat is lean with a strong flavour. MonoHirsch is 100% deer, air-dried, with no grain and no sugar. A game treat for dogs that like something special.",
  fit=["Hunde, die Huhn oder Rind meiden","Wild-Liebhaber","als Belohnung im Alltag"], fiten=["dogs avoiding chicken or beef","game lovers","everyday rewards"]),
 dict(id="wildschwein", name="MonoKeiler", color="#5a3b2b", de=dict(p="Wildschwein", t="kernig, aromatisch"), en=dict(p="wild boar", t="hearty and aromatic"),
  dei="Wildschwein ist für die meisten Hunde eine neue Proteinquelle. MonoKeiler besteht aus 100 % Wildschwein, luftgetrocknet, ohne Getreide, Zucker oder Zusätze.",
  eni="Wild boar is a new protein for most dogs. MonoKeiler is 100% wild boar, air-dried, with no grain, sugar or additives.",
  fit=["Austesten neuer Proteinquellen","Hunde mit empfindlichem Magen","Wild-Liebhaber"], fiten=["testing new proteins","dogs with sensitive stomachs","game lovers"]),
 dict(id="ente", name="MonoEnte", color="#3d7a6b", de=dict(p="Ente", t="aromatisch, mittelfest"), en=dict(p="duck", t="aromatic, medium firm"),
  dei="Ente schmeckt intensiv und ist bei vielen Hunden sehr beliebt. MonoEnte besteht aus 100 % Ente, luftgetrocknet, ohne Getreide und ohne Zucker.",
  eni="Duck has an intense flavour and is a favourite with many dogs. MonoEnte is 100% duck, air-dried, with no grain and no sugar.",
  fit=["Hunde, die Rind nicht vertragen","wählerische Hunde","Belohnung zwischendurch"], fiten=["dogs that don't tolerate beef","picky eaters","rewards in between"]),
 dict(id="lamm", name="MonoLamm", color="#7f786d", de=dict(p="Lamm", t="zart, mittelfest"), en=dict(p="lamb", t="tender, medium firm"),
  dei="Lamm ist ein Klassiker für Hunde mit empfindlichem Magen. MonoLamm besteht aus 100 % Lamm, luftgetrocknet, ohne Getreide, Zucker oder Zusätze.",
  eni="Lamb is a classic for dogs with sensitive stomachs. MonoLamm is 100% lamb, air-dried, with no grain, sugar or additives.",
  fit=["Hunde mit empfindlichem Magen","Hunde, die Huhn meiden","ältere Hunde (in kleinen Stücken)"], fiten=["dogs with sensitive stomachs","dogs avoiding chicken","senior dogs (in small pieces)"]),
 dict(id="lachs", name="MonoLachs", color="#e07a5f", de=dict(p="Lachs", t="knusprig, intensiv"), en=dict(p="salmon", t="crunchy, intense"),
  dei="Fisch statt Fleisch: MonoLachs besteht aus 100 % Lachs, luftgetrocknet, ohne Getreide und ohne Zucker. Eine gute Abwechslung für Hunde, die auf Fleisch empfindlich reagieren.",
  eni="Fish instead of meat: MonoLachs is 100% salmon, air-dried, with no grain and no sugar. A good change for dogs that react to meat.",
  fit=["Hunde, die kein Fleisch vertragen","Abwechslung im Snack-Plan","Training mit starkem Geruch"], fiten=["dogs that don't tolerate meat","variety in the treat plan","training with a strong smell"]),
 dict(id="pute", name="MonoPute", color="#c0703a", de=dict(p="Truthahn", t="mager, mittelfest"), en=dict(p="turkey", t="lean, medium firm"),
  dei="Pute ist mageres Geflügel und für viele Hunde gut bekömmlich. MonoPute besteht aus 100 % Truthahn, luftgetrocknet, ohne Getreide und ohne Zucker. Hinweis: Wenn dein Hund auf Huhn reagiert, sprich vorher mit deiner Tierarztpraxis, weil Geflügelsorten ähnlich sein können.",
  eni="Turkey is lean poultry that many dogs digest well. MonoPute is 100% turkey, air-dried, with no grain and no sugar. Note: if your dog reacts to chicken, talk to your vet first, as poultry types can be similar.",
  fit=["Hunde, die Rind nicht vertragen","schlanke Belohnung","Alltag und Training"], fiten=["dogs that don't tolerate beef","lean rewards","everyday and training"]),
 dict(id="rinderherz", name="MonoHerz", color="#9b2c2c", de=dict(p="Rinderherz", t="fest, kaubar"), en=dict(p="beef heart", t="firm, chewy"),
  dei="Herz ist ein Muskel und sehr eiweißreich. MonoHerz besteht aus 100 % Rinderherz, luftgetrocknet, ohne Getreide und ohne Zucker. Für Hunde, die Rind gut vertragen.",
  eni="Heart is a muscle and rich in protein. MonoHerz is 100% beef heart, air-dried, with no grain and no sugar. For dogs that tolerate beef well.",
  fit=["Hunde, die Rind gut vertragen","längeres Kauen","aktive Hunde"], fiten=["dogs that tolerate beef well","longer chewing","active dogs"]),
 dict(id="hirschlunge", name="MonoHirschlunge", color="#8a5a44", de=dict(p="Hirschlunge", t="leicht, knusprig"), en=dict(p="deer lung", t="light, crunchy"),
  dei="Lunge ist luftig, leicht und knusprig. Sie lässt sich mit der Hand in kleine Stücke brechen und ist darum ideal fürs Training. MonoHirschlunge besteht aus 100 % Hirschlunge, luftgetrocknet.",
  eni="Lung is airy, light and crunchy. You can break it into small pieces by hand, which makes it ideal for training. MonoHirschlunge is 100% deer lung, air-dried.",
  fit=["Training mit vielen Wiederholungen","kleine Hunde und Welpen ab 4 Monaten","Hunde, die Huhn oder Rind meiden"], fiten=["training with many repetitions","small dogs and puppies from 4 months","dogs avoiding chicken or beef"]),
 dict(id="lammlunge", name="MonoLammlunge", color="#8c8172", de=dict(p="Lammlunge", t="leicht, knusprig"), en=dict(p="lamb lung", t="light, crunchy"),
  dei="Leicht, knusprig und gut teilbar: MonoLammlunge besteht aus 100 % Lammlunge, luftgetrocknet, ohne Getreide und ohne Zucker. Ein Trainings-Snack mit wenig Gewicht pro Stück.",
  eni="Light, crunchy and easy to break: MonoLammlunge is 100% lamb lung, air-dried, with no grain and no sugar. A training treat with little weight per piece.",
  fit=["Training","Hunde mit empfindlichem Magen","kleine Rassen"], fiten=["training","dogs with sensitive stomachs","small breeds"]),
 dict(id="rinderlunge", name="MonoRinderlunge", color="#b0413e", de=dict(p="Rinderlunge", t="leicht, knusprig"), en=dict(p="beef lung", t="light, crunchy"),
  dei="Der knusprige Klassiker fürs Training: MonoRinderlunge besteht aus 100 % Rinderlunge, luftgetrocknet. Leicht, gut teilbar und bei Hunden sehr beliebt.",
  eni="The crunchy classic for training: MonoRinderlunge is 100% beef lung, air-dried. Light, easy to break and loved by dogs.",
  fit=["Training","Hunde, die Rind gut vertragen","Belohnung für kleine Hunde"], fiten=["training","dogs that tolerate beef well","rewards for small dogs"]),
]
EN_SLUG = {"kaninchen":"rabbit","hirsch":"deer","wildschwein":"wild-boar","ente":"duck","lamm":"lamb","lachs":"salmon","pute":"turkey",
           "rinderherz":"beef-heart","hirschlunge":"deer-lung","lammlunge":"lamb-lung","rinderlunge":"beef-lung"}

# ---------- Ratgeber ----------
A = [
 dict(de="ausschlussdiaet-hund", en="elimination-diet-dog", img="kaninchen",
  tde="Ausschlussdiät beim Hund: Ablauf, Dauer und passende Leckerlis",
  ten="Elimination diet for dogs: steps, duration and suitable treats",
  dde="So läuft eine Ausschlussdiät beim Hund ab: wie lange sie dauert, welches Fleisch passt, welche Fehler häufig sind und welche Leckerlis erlaubt sind.",
  den="How an elimination diet for dogs works: how long it takes, which meat fits, common mistakes and which treats are allowed.",
  bde=[
   ("Was ist eine Ausschlussdiät?", ["Bei einer Ausschlussdiät bekommt dein Hund über mehrere Wochen nur Futter mit einer Proteinquelle und meist einer Kohlenhydratquelle, die er bisher (fast) nie gefressen hat. Bessern sich Juckreiz, Durchfall oder Ohrenentzündungen in dieser Zeit, ist eine Futtermittel-Unverträglichkeit wahrscheinlich.",
     "Die Ausschlussdiät gilt als das verlässlichste Mittel, um eine Futtermittelallergie zu erkennen. Bluttests sind dafür beim Hund nicht zuverlässig genug. Plane sie immer gemeinsam mit deiner Tierarztpraxis."]),
   ("Wie lange dauert eine Ausschlussdiät?", ["Rechne mit mindestens 8 Wochen. Magen-Darm-Beschwerden bessern sich oft schon nach 2 bis 4 Wochen, Hautprobleme und Juckreiz brauchen meist länger, weil sich die Haut erst erneuern muss. Wer zu früh abbricht, bekommt kein klares Ergebnis."]),
   ("Welches Fleisch eignet sich?", ["Entscheidend ist nicht ein bestimmtes Fleisch, sondern dass dein Hund es noch nicht kennt. Häufig gewählt werden Kaninchen, Pferd, Hirsch, Wildschwein, Känguru oder Ziege. Huhn und Rind sind ungeeignet, weil sie in den meisten Futtersorten stecken.",
     "Schreib dir alles auf, was dein Hund bisher bekommen hat, auch Leckerlis, Kauartikel und Tischreste. So findest du die Proteinquellen, die wirklich neu sind."]),
   ("Leckerlis während der Ausschlussdiät", ["Der häufigste Fehler: Die Diät stimmt, aber zwischendurch gibt es ein normales Leckerli mit Huhn oder Getreide. Schon kleine Mengen können das Ergebnis verfälschen.",
     "Erlaubt sind nur Leckerlis aus genau derselben Proteinquelle wie das Futter, ohne weitere Zutaten. Beispiel: Fütterst du Kaninchen, passt ein Snack aus 100 % Kaninchen wie unser MonoHase. Gib Leckerlis sparsam, maximal etwa 10 % der täglichen Futtermenge."]),
   ("Häufige Fehler", ["Zu kurze Dauer (unter 8 Wochen).", "Leckerlis, Kauartikel oder Zahnpflege-Snacks mit anderen Zutaten.", "Tabletten mit Geschmack (zum Beispiel Rindaroma) ohne Rücksprache.", "Mehrere Hunde im Haushalt, die sich gegenseitig das Futter klauen.", "Neue Sorte zu früh einführen, bevor das Ergebnis klar ist."]),
   ("Nach der Diät: Provokation", ["Ging es deinem Hund deutlich besser, wird das alte Futter oder eine einzelne Zutat wieder gegeben. Kommen die Beschwerden zurück, ist der Auslöser gefunden. Danach testest du einzelne Proteinquellen nacheinander, jeweils etwa 2 Wochen. Single-Ingredient-Snacks machen dieses Austesten einfacher, weil du genau weißt, was drin ist."]),
  ],
  ben=[
   ("What is an elimination diet?", ["During an elimination diet your dog eats, for several weeks, only food with one protein and usually one carbohydrate it has (almost) never eaten before. If itching, diarrhoea or ear infections improve in that time, a food intolerance is likely.",
     "The elimination diet is considered the most reliable way to detect a food allergy. Blood tests are not reliable enough for this in dogs. Always plan it together with your vet."]),
   ("How long does it take?", ["Plan for at least 8 weeks. Digestive problems often improve after 2 to 4 weeks, skin problems and itching usually take longer because the skin needs to renew. Stopping too early gives no clear result."]),
   ("Which meat is suitable?", ["What matters is not a specific meat but that your dog does not know it yet. Common choices are rabbit, horse, deer, wild boar, kangaroo or goat. Chicken and beef are unsuitable because they are in most dog foods.",
     "Write down everything your dog has eaten so far, including treats, chews and table scraps. This shows you which proteins are really new."]),
   ("Treats during the diet", ["The most common mistake: the diet is right, but a normal treat with chicken or grain slips in. Even small amounts can spoil the result.",
     "Only treats made from exactly the same protein as the food, with no other ingredients, are allowed. Example: if you feed rabbit, a 100% rabbit treat like our MonoHase fits. Give treats sparingly, at most about 10% of the daily ration."]),
   ("Common mistakes", ["Too short (under 8 weeks).", "Treats, chews or dental snacks with other ingredients.", "Flavoured tablets (for example beef flavour) without asking your vet.", "Several dogs in one home stealing each other's food.", "Introducing a new food before the result is clear."]),
   ("After the diet: challenge", ["If your dog improved clearly, the old food or a single ingredient is given again. If the symptoms return, the trigger is found. Then you test single proteins one after another, about 2 weeks each. Single-ingredient treats make this easier because you know exactly what is inside."]),
  ]),
 dict(de="monoprotein-leckerli-hund", en="single-protein-dog-treats", img="hirsch",
  tde="Monoprotein-Leckerli: welches Fleisch bei Futtermittelallergie?",
  ten="Single-protein treats: which meat for dogs with food allergies?",
  dde="Monoprotein-Leckerli enthalten nur eine tierische Proteinquelle. Welche Sorten bei Allergie und Unverträglichkeit passen und worauf du beim Etikett achten solltest.",
  den="Single-protein treats contain just one animal protein. Which ones suit allergies and intolerances, and what to check on the label.",
  bde=[
   ("Was heißt Monoprotein?", ["Monoprotein bedeutet: Im Produkt steckt nur eine tierische Eiweißquelle, zum Beispiel nur Kaninchen. Viele Leckerlis enthalten dagegen mehrere Fleischsorten, Getreide, Zucker oder Aromen. Für Hunde mit Unverträglichkeiten macht das die Suche nach dem Auslöser schwer."]),
   ("Die häufigsten Auslöser", ["Bei Hunden mit Futtermittelallergie werden am häufigsten Rind, Milchprodukte, Huhn und Weizen als Auslöser gefunden, seltener Lamm, Soja, Ei oder Schwein. Das liegt vor allem daran, dass diese Zutaten in vielen Futtersorten stecken. Ein Hund reagiert eher auf etwas, das er oft gefressen hat."]),
   ("Welche Sorte passt?", ["Die beste Sorte ist eine, die dein Hund noch nicht kennt. Diese Übersicht hilft bei der Auswahl:",
     "Kaninchen, Hirsch, Wildschwein: für die meisten Hunde neu, gut für Ausschlussdiät und Allergiker.",
     "Ente und Pute: Geflügel, oft gut verträglich; bei Huhn-Allergie vorher mit der Tierarztpraxis sprechen.",
     "Lachs: Fisch statt Fleisch, gute Abwechslung.",
     "Lamm: Klassiker bei empfindlichem Magen, aber in manchen Futtersorten schon enthalten.",
     "Rinderherz und Rinderlunge: nur für Hunde, die Rind gut vertragen."]),
   ("Worauf du beim Etikett achten solltest", ["Die Zusammensetzung sollte genau eine Zutat nennen, zum Beispiel \"100 % Kaninchen\". Begriffe wie \"Fleisch und tierische Nebenerzeugnisse\" oder \"mit Kaninchen\" bedeuten oft, dass noch anderes drin ist. Achte auch auf Getreide, Zucker, Glycerin und Aromen."]),
   ("Wie viele Leckerlis sind okay?", ["Leckerlis sollten höchstens etwa 10 % der täglichen Futtermenge ausmachen. Bei Ausschlussdiät gilt: nur dieselbe Proteinquelle wie im Futter. Bei Fragen zu Gesundheit oder Allergie entscheidet immer deine Tierarztpraxis."]),
  ],
  ben=[
   ("What does single protein mean?", ["Single protein means the product contains only one animal protein, for example only rabbit. Many treats contain several meats, grain, sugar or flavourings. For dogs with intolerances this makes finding the trigger difficult."]),
   ("The most common triggers", ["In dogs with food allergies, beef, dairy, chicken and wheat are found most often, less often lamb, soy, egg or pork. That is mainly because these ingredients are in many foods. A dog is more likely to react to something it has eaten often."]),
   ("Which flavour fits?", ["The best choice is one your dog does not know yet. This overview helps:",
     "Rabbit, deer, wild boar: new for most dogs, good for elimination diets and allergies.",
     "Duck and turkey: poultry, often well tolerated; with a chicken allergy, ask your vet first.",
     "Salmon: fish instead of meat, a good change.",
     "Lamb: a classic for sensitive stomachs, but already in some foods.",
     "Beef heart and beef lung: only for dogs that tolerate beef well."]),
   ("What to check on the label", ["The composition should name exactly one ingredient, for example \"100% rabbit\". Phrases like \"meat and animal derivatives\" or \"with rabbit\" often mean there is more inside. Also look out for grain, sugar, glycerine and flavourings."]),
   ("How many treats are okay?", ["Treats should make up at most about 10% of the daily ration. During an elimination diet: only the same protein as the food. For health or allergy questions, your vet always decides."]),
  ]),
 dict(de="trainingsleckerli-hund", en="training-treats-dog", img="hirschlunge",
  tde="Trainingsleckerli für Hunde: 100 % Fleisch, klein und getreidefrei",
  ten="Training treats for dogs: 100% meat, small and grain-free",
  dde="Was gute Trainingsleckerli ausmacht, wie groß ein Stück sein sollte und warum leichte Lunge-Snacks im Training so beliebt sind.",
  den="What makes good training treats, how big a piece should be and why light lung treats are so popular for training.",
  bde=[
   ("Was ein gutes Trainingsleckerli ausmacht", ["Im Training gibst du oft 30 bis 100 Belohnungen pro Einheit. Ein gutes Trainingsleckerli ist darum klein, schnell gefressen, riecht gut und lässt sich leicht teilen. Es sollte nicht krümeln und die Hand nicht verschmieren."]),
   ("Wie groß sollte ein Stück sein?", ["Etwa erbsengroß bei kleinen Hunden, etwa haselnussgroß bei großen Hunden. Dein Hund soll die Belohnung in einer Sekunde fressen und sofort weiterarbeiten können."]),
   ("Warum Lunge so beliebt ist", ["Luftgetrocknete Lunge ist leicht und luftig. Ein 80-g-Beutel ergibt sehr viele Stücke, weil die Snacks wenig wiegen. Lunge lässt sich mit der Hand brechen und braucht kein Messer. Unsere Lungen-Sorten gibt es von Hirsch, Lamm und Rind."]),
   ("100 % Fleisch und getreidefrei", ["Viele Trainingsleckerli sind weich, weil sie Getreide, Glycerin oder Zucker enthalten. Snacks aus einer einzigen Zutat sind trockener, dafür weißt du genau, was dein Hund bekommt. Für Hunde mit empfindlichem Magen ist das ein großer Vorteil."]),
   ("Tipps fürs Training", ["Zieh die Leckerlis von der Tagesration ab, damit dein Hund nicht zunimmt.", "Wechsle zwischen einem normalen und einem besonderen Leckerli: das besondere gibt es nur für schwierige Übungen.", "Bewahre die Snacks in einer Leckerlitasche auf und verschließ den Beutel nach dem Öffnen gut.", "Immer frisches Wasser bereitstellen."]),
  ],
  ben=[
   ("What makes a good training treat", ["In training you often give 30 to 100 rewards per session. A good training treat is small, eaten quickly, smells good and is easy to break. It should not crumble or make your hand greasy."]),
   ("How big should a piece be?", ["About pea-sized for small dogs, about hazelnut-sized for large dogs. Your dog should eat the reward in one second and carry on working right away."]),
   ("Why lung is so popular", ["Air-dried lung is light and airy. An 80 g bag gives a lot of pieces because the treats weigh little. Lung can be broken by hand, no knife needed. Our lung flavours come from deer, lamb and beef."]),
   ("100% meat and grain-free", ["Many training treats are soft because they contain grain, glycerine or sugar. Single-ingredient treats are drier, but you know exactly what your dog gets. For dogs with sensitive stomachs that is a big advantage."]),
   ("Training tips", ["Subtract treats from the daily ration so your dog doesn't gain weight.", "Alternate between a normal and a special treat: the special one is only for difficult exercises.", "Keep treats in a treat pouch and close the bag well after opening.", "Always provide fresh water."]),
  ]),
]

e = html.escape
UI = {
 "de": dict(home="/", shop="Shop", flav="Sorten", guide="Ratgeber", add="In den Warenkorb", price="8,90 €", per="80 g · 111,25 €/kg",
   comp="Zusammensetzung", feed="Fütterung", feedt="Als Belohnung, höchstens etwa 10 % der täglichen Futtermenge. Immer frisches Wasser bereitstellen. Kühl und trocken lagern, nach dem Öffnen gut verschließen.",
   ana="Analytische Bestandteile", anat="Rohprotein, Rohfett, Rohasche, Rohfaser und Feuchtigkeit ergänzen wir mit der ersten Produktionscharge.",
   fits="Passt gut für", texture="Konsistenz", origin="Herstellung", originT="Hergestellt in Schweden, luftgetrocknet", one="1 Zutat",
   vet="Hinweis: Bei Verdacht auf Allergie oder Unverträglichkeit sprich bitte mit deiner Tierarztpraxis. Unsere Snacks ersetzen keine tierärztliche Beratung.",
   more="Weitere Sorten", read="Weiterlesen", allf="Alle 11 Sorten", allg="Ratgeber: Hunde mit empfindlichem Magen", shopnow="Zum Shop",
   legal=[("impressum","Impressum"),("agb","AGB"),("widerruf","Widerruf"),("datenschutz","Datenschutz"),("versand","Versand & Zahlung")],
   by="Eine Marke der DKS Enterprise GmbH (in Gründung), Schwendergasse 33, 1150 Wien", ship="Gratis Versand ab 49 € in Österreich",
   flavT="Alle Sorten: Hundesnacks mit nur einer Zutat", flavD="11 luftgetrocknete Hundesnacks aus je einer Proteinquelle: Kaninchen, Hirsch, Wildschwein, Ente, Lamm, Lachs, Pute, Rinderherz und Lunge.",
   guideT="Ratgeber für Hunde mit empfindlichem Magen", guideD="Ausschlussdiät, Monoprotein-Leckerli und Training: verständlich erklärt, mit Tipps für den Alltag.", lang="EN", pre="Vorbestellung: wir starten bald", wait="Auf die Warteliste"),
 "en": dict(home="/?lang=en", shop="Shop", flav="Flavours", guide="Guide", add="Add to cart", price="€8.90", per="80 g · €111.25/kg",
   comp="Composition", feed="Feeding", feedt="As a reward, at most about 10% of the daily ration. Always provide fresh water. Store cool and dry, close well after opening.",
   ana="Analytical constituents", anat="Crude protein, fat, ash, fibre and moisture will be added with the first production batch.",
   fits="Good for", texture="Texture", origin="Made in", originT="Made in Sweden, air-dried", one="1 ingredient",
   vet="Note: if you suspect an allergy or intolerance, please talk to your vet. Our treats do not replace veterinary advice.",
   more="More flavours", read="Read more", allf="All 11 flavours", allg="Guide: dogs with sensitive stomachs", shopnow="Go to shop",
   legal=[("impressum","Imprint"),("agb","Terms"),("widerruf","Withdrawal"),("datenschutz","Privacy"),("versand","Shipping & payment")],
   by="A brand of DKS Enterprise GmbH (in formation), Schwendergasse 33, 1150 Vienna, Austria", ship="Free shipping from €49 in Austria",
   flavT="All flavours: single-ingredient dog treats", flavD="11 air-dried dog treats, each from one protein: rabbit, deer, wild boar, duck, lamb, salmon, turkey, beef heart and lung.",
   guideT="Guide for dogs with sensitive stomachs", guideD="Elimination diet, single-protein treats and training, explained simply, with everyday tips.", lang="DE", pre="Pre-order: launching soon", wait="Join the waitlist"),
}

def fpath(L, fid): return f"/sorten/{fid}/" if L == "de" else f"/en/flavours/{EN_SLUG[fid]}/"
def gpath(L, a): return f"/ratgeber/{a['de']}/" if L == "de" else f"/en/guide/{a['en']}/"
def home(L): return "/" if L == "de" else "/?lang=en"

CSS = """
:root{color-scheme:light;--main:#ffd23f;--accent:#2346d8;--ink:#1d1a16;--soft:#fff6d6;--line:#ece6d4;--mute:#5d574c;--h:"Fredoka",system-ui,sans-serif;--b:"Nunito Sans",system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--ink);font:17px/1.65 var(--b)}
a{color:inherit}h1,h2,h3{font-family:var(--h);font-weight:600;line-height:1.1;margin:0 0 .45em}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}.narrow{max-width:760px}
nav{position:sticky;top:0;z-index:5;background:var(--main);border-bottom:2px solid var(--ink)}
nav .wrap{display:flex;align-items:center;gap:18px;min-height:64px}
.logo{font:700 24px var(--h);text-decoration:none;display:flex;align-items:center;gap:8px;margin-right:auto}.logo img{width:34px;height:34px}
nav a.l{font-weight:800;text-decoration:none}nav a.l:hover{text-decoration:underline}
.pill{border:2px solid var(--ink);border-radius:999px;padding:6px 14px;font-weight:800;text-decoration:none}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:999px;border:2px solid var(--ink);background:var(--ink);color:var(--main);font-weight:800;text-decoration:none}
.btn.alt{background:var(--accent);border-color:var(--accent);color:#fff}.btn.ghost{background:transparent;color:var(--ink)}
.hero{background:var(--main);border-bottom:2px solid var(--ink);padding:36px 0 44px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.pouch{display:block;width:100%;max-width:420px;margin:0 auto;filter:drop-shadow(0 18px 24px rgba(0,0,0,.18))}
.crumb{font-size:14px;margin-bottom:10px}.crumb a{text-decoration:none;font-weight:700}
.kicker{display:inline-block;background:var(--ink);color:var(--main);border-radius:999px;padding:4px 12px;font-weight:800;font-size:14px;margin-bottom:12px}
h1{font-size:clamp(38px,6vw,64px)}.sub{font-size:20px;font-weight:700;margin:-4px 0 14px}
.price{font:600 32px var(--h);margin:16px 0 2px}.per{color:var(--mute);font-size:14px;margin-bottom:18px}
.row{display:flex;gap:12px;flex-wrap:wrap}
section{padding:48px 0}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.box{border:2px solid var(--line);border-radius:22px;padding:22px;background:#fff}.box h2{font-size:22px}
.box ul{margin:0;padding-left:20px}.note{background:var(--soft);border-radius:18px;padding:16px 20px;font-size:15px}
.more{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:14px}
.more a{display:block;text-align:center;text-decoration:none;border:2px solid var(--line);border-radius:20px;padding:12px 10px 14px;font-weight:800;background:#fff;transition:transform .15s}
.more a:hover{transform:translateY(-3px);border-color:var(--ink)}.more img{width:100%;height:150px;object-fit:contain}
.more small{display:block;font-weight:600;color:var(--mute)}
article h2{font-size:28px;margin-top:1.4em}article p,article li{max-width:68ch}
.toc{background:var(--soft);border-radius:18px;padding:16px 22px;margin:22px 0}.toc ol{margin:6px 0 0;padding-left:20px}
.cta{background:var(--main);border:2px solid var(--ink);border-radius:24px;padding:24px;display:flex;gap:20px;align-items:center;margin:36px 0}
.cta img{width:120px}.cta h3{font-size:24px}
.posts{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.posts a{text-decoration:none}.posts .box:hover{border-color:var(--ink)}
footer{background:var(--ink);color:#f6f1e7;padding:36px 0;font-size:15px}footer a{color:#f6f1e7;margin-right:16px;display:inline-block}
.wl{background:var(--soft);border:2px solid var(--ink);border-radius:24px;padding:24px;margin:36px 0;scroll-margin-top:84px}.wl h3{font-size:26px}
.wl .row input[type=email]{flex:1 1 220px;min-width:0;min-height:50px;border-radius:999px;border:2px solid var(--ink);padding:0 20px;font:16px var(--b);background:#fff;color:var(--ink)}
.wl button{font:800 17px var(--b);cursor:pointer}.wl label{display:flex;gap:8px;align-items:flex-start;font-size:14px;margin-top:12px}.wl label input{flex:none;width:20px;height:20px;margin:2px 0 0}.wl [role=status]{font-weight:800;margin:10px 0 0}.wl [role=status]:empty{display:none}
@media (max-width:820px){.grid2,.cards,.posts{grid-template-columns:1fr}nav a.l{display:none}.pouch{max-width:300px}.cta{flex-direction:column;text-align:center}}
"""

def page(L, path, alt_path, title, desc, body, ld, img="/og-image.jpg"):
    u = UI[L]
    other = "en" if L == "de" else "de"
    hreflang = {L: path, other: alt_path}
    links = "".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{v}">' for k, v in hreflang.items())
    links += f'<link rel="alternate" hreflang="x-default" href="{SITE}{hreflang["de"]}">'
    legal = "".join(f'<a href="/#{k}">{e(n)}</a>' for k, n in u["legal"])
    return f"""<!doctype html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Monobiss</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">{links}
<meta property="og:type" content="website"><meta property="og:site_name" content="Monobiss"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}{img}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#ffd23f">
<link rel="stylesheet" href="/assets/fonts/fonts.css"><style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script defer src="/_vercel/insights/script.js"></script>
</head><body>
<nav><div class="wrap"><a class="logo" href="{home(L)}"><img src="/assets/logo-mark.svg" alt="">Monobiss</a>
<a class="l" href="{home(L)}#shop">{u['shop']}</a><a class="l" href="{'/sorten/' if L=='de' else '/en/flavours/'}">{u['flav']}</a><a class="l" href="{'/ratgeber/' if L=='de' else '/en/guide/'}">{u['guide']}</a>
<a class="pill" href="{alt_path}" hreflang="{other}" lang="{other}">{u['lang']}</a></div></nav>
{body}
<footer><div class="wrap"><p><b>Monobiss</b> · {e(u['by'])}</p><p>{legal}</p></div></footer>
</body></html>"""

def write(path, s):
    p = ROOT / path.strip("/") / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8")

def flavour_pages():
    for L in ("de", "en"):
        u = UI[L]
        for f in F:
            d = f[L]; intro = f["dei"] if L == "de" else f["eni"]; fit = f["fit"] if L == "de" else f["fiten"]
            path, alt = fpath(L, f["id"]), fpath("en" if L == "de" else "de", f["id"])
            sub = f"100 % {d['p']}" if L == "de" else f"100% {d['p']}"
            title = f"{f['name']}: {sub}, luftgetrocknet" if L == "de" else f"{f['name']}: {sub} dog treat, air-dried"
            desc = (f"{f['name']}: Hundesnack aus 100 % {d['p']}, luftgetrocknet, ohne Getreide und Zucker. Eine Proteinquelle, ideal für Allergiker. 80 g für 8,90 €."
                    if L == "de" else f"{f['name']}: dog treat made of 100% {d['p']}, air-dried, no grain or sugar. One protein, ideal for sensitive dogs. 80 g for €8.90.")
            others = [o for o in F if o["id"] != f["id"]]
            more = "".join(f'<a href="{fpath(L,o["id"])}"><img src="/assets/beutel/{o["id"]}.webp" alt="{e(o["name"])}" loading="lazy" width="160" height="150">{e(o["name"])}<small>{"100 %" if L=="de" else "100%"} {e(o[L]["p"])}</small></a>' for o in others)
            comp = f"100 % {d['p']}, luftgetrocknet." if L == "de" else f"100% {d['p']}, air-dried."
            body = f"""<header class="hero"><div class="wrap grid2">
<div><div class="crumb"><a href="{home(L)}">Monobiss</a> › <a href="{'/sorten/' if L=='de' else '/en/flavours/'}">{u['flav']}</a> › {e(f['name'])}</div>
<span class="kicker">{u['one']} · {e(d['t'])}</span><h1>{e(f['name'])}</h1><p class="sub">{e(sub)}</p><p>{e(intro)}</p>
<div class="price">{u['price']}</div><div class="per">{u['per']} · {e(u['ship'])}</div>
<div class="row"><a class="btn alt" href="{home(L)}{'&' if L=='en' else '?'}add={f['id']}#shop">{u['add']}</a><a class="btn ghost" href="{home(L)}#news">{u['wait']}</a></div></div>
<div><img class="pouch" src="/assets/beutel/{f['id']}.webp" alt="{e(f['name'])} {e(sub)}" width="440" height="553"></div></div></header>
<section><div class="wrap"><div class="cards">
<div class="box"><h2>{u['comp']}</h2><p>{e(comp)}</p><p><b>{u['texture']}:</b> {e(d['t'])}<br><b>{u['origin']}:</b> {u['originT']}</p></div>
<div class="box"><h2>{u['fits']}</h2><ul>{''.join(f'<li>{e(x)}</li>' for x in fit)}</ul></div>
<div class="box"><h2>{u['feed']}</h2><p>{u['feedt']}</p><p><b>{u['ana']}:</b> {u['anat']}</p></div>
</div><p class="note" style="margin-top:22px">{u['vet']} <a href="{gpath(L,A[0])}">{e(A[0]['tde' if L=='de' else 'ten'])}</a></p></div></section>
<section style="padding-top:0"><div class="wrap"><h2>{u['more']}</h2><div class="more">{more}</div></div></section>"""
            ld = {"@context": "https://schema.org", "@graph": [
                {"@type": "Product", "name": f["name"], "description": desc, "image": f"{SITE}/assets/beutel/{f['id']}.webp", "sku": f"MB-{f['id'].upper()}",
                 "brand": {"@type": "Brand", "name": "Monobiss"}, "material": sub,
                 "offers": {"@type": "Offer", "price": PRICE, "priceCurrency": "EUR", "availability": "https://schema.org/PreOrder", "url": SITE + path}},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Monobiss", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": u["flav"], "item": SITE + ("/sorten/" if L == "de" else "/en/flavours/")},
                    {"@type": "ListItem", "position": 3, "name": f["name"], "item": SITE + path}]}]}
            write(path, page(L, path, alt, title, desc, body, ld, f"/assets/beutel/{f['id']}.webp"))
        # Übersicht
        path = "/sorten/" if L == "de" else "/en/flavours/"; alt = "/en/flavours/" if L == "de" else "/sorten/"
        more = "".join(f'<a href="{fpath(L,o["id"])}"><img src="/assets/beutel/{o["id"]}.webp" alt="{e(o["name"])}" loading="lazy" width="160" height="150">{e(o["name"])}<small>{"100 %" if L=="de" else "100%"} {e(o[L]["p"])} · {u["price"]}</small></a>' for o in F)
        body = f"""<header class="hero"><div class="wrap narrow"><h1>{e(u['flavT'])}</h1><p>{e(u['flavD'])}</p><a class="btn" href="{home(L)}#shop">{u['shopnow']}</a></div></header>
<section><div class="wrap"><div class="more">{more}</div><p class="note" style="margin-top:22px">{u['vet']}</p></div></section>"""
        ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + fpath(L, o["id"]), "name": o["name"]} for i, o in enumerate(F)]}
        write(path, page(L, path, alt, u["flavT"], u["flavD"], body, ld))

WL = {
 "de": dict(cta="10 % zum Start sichern", h="Start im Jänner: 10 % für die Warteliste", p="Trag dich ein, dann erfährst du als Erstes, wenn Monobiss startet, und bekommst 10 % auf deine erste Bestellung.",
   mail="E-Mail-Adresse", btn="Anmelden", ok="Ich möchte zum Start und mit meinem 10-%-Code per E-Mail benachrichtigt werden. Abmeldung jederzeit möglich, siehe", priv="Datenschutz",
   done="Du stehst auf der Liste! Wir melden uns zum Start.", link="Dein Empfehlungs-Link:", err="Das hat nicht geklappt. Bitte E-Mail prüfen und Häkchen setzen."),
 "en": dict(cta="Get 10% at launch", h="Launching in January: 10% for the waitlist", p="Sign up to be the first to know when Monobiss launches and get 10% off your first order.",
   mail="Email address", btn="Join", ok="I'd like to be emailed at launch with my 10% code. Unsubscribe any time, see", priv="privacy policy",
   done="You're on the list! We'll email you at launch.", link="Your referral link:", err="That didn't work. Please check your email address and tick the box."),
}

def waitlist_box(L):
    w = WL[L]
    msgs = json.dumps({k: w[k] for k in ("done", "link", "err")}, ensure_ascii=False)
    return f"""<form class="wl" id="warteliste"><h3>{e(w['h'])}</h3><p>{e(w['p'])}</p>
<div class="row"><input type="email" name="email" required autocomplete="email" placeholder="{e(w['mail'])}" aria-label="{e(w['mail'])}"><input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px"><button class="btn alt" type="submit">{e(w['btn'])}</button></div>
<label><input type="checkbox" name="ok" required> <span>{e(w['ok'])} <a href="{home(L)}#datenschutz">{e(w['priv'])}</a>.</span></label><p role="status"></p></form>
<script>(()=>{{const M={msgs},F=document.getElementById("warteliste"),S=F.querySelector("[role=status]"),B=F.querySelector("button");
const get=(k,d)=>{{try{{return JSON.parse(localStorage.getItem(k))??d}}catch(_){{return d}}}};
F.onsubmit=async ev=>{{ev.preventDefault();const f=F.elements;B.disabled=true;
try{{const r=await fetch("/api/waitlist",{{method:"POST",headers:{{"Content-Type":"application/json"}},body:JSON.stringify({{email:f.email.value,consent:f.ok.checked,lang:"{L}",country:get("mb-country","AT"),website:f.website.value,ref:get("mb-ref","")}})}});
if(!r.ok)throw 0;const j=await r.json();S.textContent=M.done;F.reset();
if(j.code){{try{{localStorage.setItem("mb-mycode",JSON.stringify(j.code))}}catch(_){{}}const u=location.origin+"/?ref="+j.code,a=document.createElement("a");a.href=u;a.textContent=u;S.append(" "+M.link+" ",a)}}}}
catch(_){{S.textContent=M.err}}finally{{B.disabled=false}}}}}})()</script>"""

def guide_pages():
    for L in ("de", "en"):
        u = UI[L]
        for a in A:
            path, alt = gpath(L, a), gpath("en" if L == "de" else "de", a)
            title, desc, blocks = (a["tde"], a["dde"], a["bde"]) if L == "de" else (a["ten"], a["den"], a["ben"])
            toc = "".join(f'<li><a href="#s{i}">{e(h)}</a></li>' for i, (h, _) in enumerate(blocks))
            parts = []
            for i, (h, ps) in enumerate(blocks):
                if h.startswith(("Häufige Fehler", "Common mistakes", "Tipps fürs", "Training tips")):
                    inner = "<ul>" + "".join(f"<li>{e(p)}</li>" for p in ps) + "</ul>"
                elif h.startswith(("Welche Sorte", "Which flavour")):
                    inner = f"<p>{e(ps[0])}</p><ul>" + "".join(f"<li>{e(p)}</li>" for p in ps[1:]) + "</ul>"
                else:
                    inner = "".join(f"<p>{e(p)}</p>" for p in ps)
                parts.append(f'<h2 id="s{i}">{e(h)}</h2>{inner}')
            f = next(x for x in F if x["id"] == a["img"])
            cta = f"""<div class="cta"><img src="/assets/beutel/{f['id']}.webp" alt="{e(f['name'])}" loading="lazy" width="120" height="151"><div><h3>{e(f['name'])}: {'100 %' if L=='de' else '100%'} {e(f[L]['p'])}</h3>
<p>{'Eine Zutat, luftgetrocknet, ohne Getreide und Zucker. 80 g für 8,90 €.' if L=='de' else 'One ingredient, air-dried, no grain or sugar. 80 g for €8.90.'}</p><a class="btn" href="{fpath(L,f['id'])}">{u['read']}</a></div></div>"""
            others = "".join(f'<a href="{gpath(L,o)}"><div class="box"><h3>{e(o["tde" if L=="de" else "ten"])}</h3><p>{e(o["dde" if L=="de" else "den"])}</p></div></a>' for o in A if o is not a)
            body = f"""<header class="hero"><div class="wrap narrow"><div class="crumb"><a href="{home(L)}">Monobiss</a> › <a href="{'/ratgeber/' if L=='de' else '/en/guide/'}">{u['guide']}</a></div><h1 style="font-size:clamp(34px,5vw,54px)">{e(title)}</h1><p>{e(desc)}</p><a class="btn" href="#warteliste">{e(WL[L]['cta'])}</a></div></header>
<section><div class="wrap narrow"><article><p class="note">{u['vet']}</p><nav class="toc" style="position:static;border:0;background:var(--soft)"><b>{'Inhalt' if L=='de' else 'Contents'}</b><ol>{toc}</ol></nav>
{''.join(parts[:3])}{cta}{''.join(parts[3:])}</article>
{waitlist_box(L)}
<p style="color:var(--mute);font-size:14px;margin-top:30px">{'Stand' if L=='de' else 'Updated'}: {TODAY} · Monobiss</p>
<h2 style="margin-top:40px">{u['more'] if False else ('Mehr aus dem Ratgeber' if L=='de' else 'More from the guide')}</h2><div class="posts">{others}</div></div></section>"""
            ld = {"@context": "https://schema.org", "@graph": [
                {"@type": "Article", "headline": title, "description": desc, "inLanguage": L, "datePublished": PUBLISHED, "dateModified": TODAY,
                 "image": f"{SITE}/assets/beutel/{f['id']}.webp", "author": {"@type": "Organization", "name": "Monobiss"},
                 "publisher": {"@type": "Organization", "name": "Monobiss", "logo": {"@type": "ImageObject", "url": f"{SITE}/apple-touch-icon.png"}},
                 "mainEntityOfPage": SITE + path},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Monobiss", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": u["guide"], "item": SITE + ("/ratgeber/" if L == "de" else "/en/guide/")},
                    {"@type": "ListItem", "position": 3, "name": title, "item": SITE + path}]}]}
            write(path, page(L, path, alt, title, desc, body, ld, f"/assets/beutel/{f['id']}.webp"))
        path = "/ratgeber/" if L == "de" else "/en/guide/"; alt = "/en/guide/" if L == "de" else "/ratgeber/"
        posts = "".join(f'<a href="{gpath(L,o)}"><div class="box"><h3>{e(o["tde" if L=="de" else "ten"])}</h3><p>{e(o["dde" if L=="de" else "den"])}</p></div></a>' for o in A)
        body = f"""<header class="hero"><div class="wrap narrow"><h1>{e(u['guideT'])}</h1><p>{e(u['guideD'])}</p></div></header>
<section><div class="wrap"><div class="posts">{posts}</div></div></section>"""
        ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": u["guideT"], "url": SITE + path}
        write(path, page(L, path, alt, u["guideT"], u["guideD"], body, ld))

def sitemap():
    urls = ["/", "/sorten/", "/en/flavours/", "/ratgeber/", "/en/guide/"]
    urls += [fpath(L, f["id"]) for L in ("de", "en") for f in F]
    urls += [gpath(L, a) for L in ("de", "en") for a in A]
    body = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')
    (ROOT / "tools" / "urls.txt").write_text("\n".join(SITE + u for u in urls) + "\n")

if __name__ == "__main__":
    flavour_pages(); guide_pages(); sitemap(); print("ok")
