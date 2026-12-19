// Rechtstexte Monobiss (DE + EN). ENTWURF – Platzhalter in <mark>[…]</mark> vor dem Verkaufsstart ausfüllen
// und die Texte von einer Rechtsberatung (z. B. WKO) prüfen lassen.
(() => {
const CO = "DKS Enterprise GmbH";
const ADR = "Schwendergasse 33, 1150 Wien, Österreich";
const ADR_EN = "Schwendergasse 33, 1150 Vienna, Austria";
const MAIL = "<mark>[hallo@monobiss.at]</mark>";
const draft = { de: `<p class="lnote">Der Shop nimmt derzeit noch keine Bestellungen an. Start voraussichtlich Jänner 2027.</p>`,
                en: `<p class="lnote">The shop is not taking orders yet. Expected launch: January 2027. The German version of these texts is legally binding.</p>` };

window.LEGAL = {
impressum: {
 de: { t: "Impressum", h: `
<p>Informationen nach § 5 E-Commerce-Gesetz, § 14 Unternehmensgesetzbuch und § 25 Mediengesetz.</p>
<h3>Medieninhaber und Betreiber</h3>
<p><b>${CO} (in Gründung)</b><br>${ADR}<br>E-Mail: ${MAIL}<br>Telefon: <mark>[+43 …]</mark></p>
<p>Unternehmensgegenstand: Online-Handel mit Heimtierbedarf<br>
Geschäftsführung: <mark>[Name]</mark><br>
Firmenbuchnummer: <mark>[FN …]</mark>, Firmenbuchgericht: Handelsgericht Wien<br>
UID-Nummer: <mark>[ATU…]</mark><br>
Mitglied der Wirtschaftskammer Wien, Gewerbe: Handelsgewerbe<br>
Gewerbebehörde: <mark>[Magistratisches Bezirksamt …]</mark><br>
Anwendbare Rechtsvorschriften: Gewerbeordnung, abrufbar unter <a href="https://www.ris.bka.gv.at" rel="noopener">www.ris.bka.gv.at</a></p>
<h3>Blattlinie</h3><p>Information über die Produkte der Marke Monobiss und Online-Verkauf.</p>
<h3>Streitbeilegung</h3><p>Wir sind nicht verpflichtet und nicht bereit, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen. Bei Fragen oder Beschwerden schreib uns einfach an ${MAIL}.</p>
<h3>Haftung für Inhalte und Links</h3><p>Wir erstellen die Inhalte dieser Seite mit Sorgfalt, übernehmen aber keine Gewähr für Vollständigkeit und Aktualität. Für Inhalte verlinkter fremder Seiten sind ausschließlich deren Betreiber verantwortlich.</p>` },
 en: { t: "Legal notice", h: `
<p>Information according to § 5 Austrian E-Commerce Act, § 14 Commercial Code and § 25 Media Act.</p>
<h3>Owner and operator</h3>
<p><b>${CO} (in formation)</b><br>${ADR_EN}<br>Email: ${MAIL}<br>Phone: <mark>[+43 …]</mark></p>
<p>Business: online retail of pet supplies<br>Managing director: <mark>[name]</mark><br>
Company register no.: <mark>[FN …]</mark>, Commercial Court Vienna<br>VAT ID: <mark>[ATU…]</mark><br>
Member of the Vienna Chamber of Commerce, trade: retail<br>Trade authority: <mark>[district office …]</mark><br>
Applicable rules: Austrian Trade Act, see <a href="https://www.ris.bka.gv.at" rel="noopener">www.ris.bka.gv.at</a></p>
<h3>Dispute resolution</h3><p>We are not obliged and not willing to take part in dispute resolution before a consumer arbitration body. If you have a question or complaint, just write to ${MAIL}.</p>` }
},
agb: {
 de: { t: "Allgemeine Geschäftsbedingungen", h: draft.de + `
<h3>1. Geltung</h3><p>Diese AGB gelten für alle Bestellungen über monobiss.at zwischen der ${CO}, ${ADR} („wir“) und dir als Kundin oder Kunde. Wir verkaufen nur an Verbraucherinnen und Verbraucher sowie Unternehmen mit Lieferadresse in Österreich oder Deutschland.</p>
<h3>2. Vertragsschluss</h3><p>Die Darstellung der Produkte im Shop ist kein verbindliches Angebot. Mit dem Klick auf „Zahlungspflichtig bestellen“ gibst du ein verbindliches Angebot ab. Du erhältst sofort eine Eingangsbestätigung per E-Mail; der Vertrag kommt mit unserer Versandbestätigung oder der Lieferung zustande. Vertragssprache ist Deutsch. Den Vertragstext speichern wir und senden ihn dir mit der Bestellbestätigung.</p>
<h3>3. Preise und Versand</h3><p>Alle Preise sind Endpreise in Euro inklusive Umsatzsteuer. Dazu kommen gegebenenfalls Versandkosten, die wir vor der Bestellung anzeigen (siehe „Versand und Zahlung“).</p>
<h3>4. Zahlung</h3><p>Du kannst mit den im Bestellvorgang angezeigten Zahlarten bezahlen. Die Zahlung wird über unseren Zahlungsdienstleister abgewickelt.</p>
<h3>5. Lieferung</h3><p>Wir liefern nach Österreich und Deutschland. Die Lieferzeit steht beim Produkt und unter „Versand und Zahlung“. Ist ein Produkt nicht verfügbar, informieren wir dich sofort und erstatten bereits geleistete Zahlungen.</p>
<h3>6. Abo</h3><p>Beim Abo liefern wir die gewählten Produkte im gewählten Rhythmus und buchen den Betrag jeweils vor dem Versand ab. Abos gibt es für unsere Sets, der Abo-Rabatt beträgt 10 %. Du kannst das Abo jederzeit ohne Frist bis zum Versand der nächsten Lieferung pausieren, ändern oder kündigen.</p>
<h3>7. Eigentumsvorbehalt</h3><p>Die Ware bleibt bis zur vollständigen Bezahlung unser Eigentum.</p>
<h3>8. Rücktrittsrecht und freiwillige Rückgabe</h3><p>Als Verbraucherin oder Verbraucher hast du ein gesetzliches Rücktrittsrecht von 14 Tagen, siehe Widerrufsbelehrung. Zusätzlich nehmen wir ungeöffnete Ware freiwillig innerhalb von 30 Tagen ab Erhalt zurück. Dein gesetzliches Rücktrittsrecht bleibt davon unberührt.</p>
<h3>9. Gewährleistung</h3><p>Es gilt die gesetzliche Gewährleistung. Bitte prüf die Lieferung nach Erhalt und melde Mängel an ${MAIL}.</p>
<h3>10. Haftung</h3><p>Wir haften unbeschränkt bei Vorsatz und grober Fahrlässigkeit sowie für Personenschäden. Bei leichter Fahrlässigkeit haften wir nur für die Verletzung wesentlicher Vertragspflichten. Bitte beachte die Fütterungsempfehlung auf der Verpackung und gib deinem Hund immer frisches Wasser.</p>
<h3>11. Recht und Gerichtsstand</h3><p>Es gilt österreichisches Recht unter Ausschluss des UN-Kaufrechts. Als Verbraucherin oder Verbraucher behältst du den Schutz der zwingenden Bestimmungen des Landes, in dem du lebst. Für Unternehmer ist Gerichtsstand Wien.</p>` },
 en: { t: "Terms and conditions", h: draft.en + `
<h3>1. Scope</h3><p>These terms apply to all orders on monobiss.at between ${CO}, ${ADR_EN} ("we") and you. We deliver to Austria and Germany only.</p>
<h3>2. Contract</h3><p>Products shown in the shop are not a binding offer. By clicking "Order with obligation to pay" you make a binding offer. You get an order receipt by email right away; the contract is concluded with our shipping confirmation or the delivery. The contract language is German.</p>
<h3>3. Prices and shipping</h3><p>All prices are final prices in euros including VAT, plus shipping costs where applicable, shown before you order.</p>
<h3>4. Payment</h3><p>You can pay with the methods shown at checkout, processed by our payment provider.</p>
<h3>5. Delivery</h3><p>We deliver to Austria and Germany. If a product is unavailable, we tell you right away and refund any payment.</p>
<h3>6. Subscription</h3><p>With a subscription we ship your products at the chosen interval and charge before each shipment, with a 10% discount (available for sets). You can pause, change or cancel at any time until the next shipment.</p>
<h3>7. Retention of title</h3><p>Goods remain our property until paid in full.</p>
<h3>8. Withdrawal and voluntary returns</h3><p>Consumers have a statutory 14-day right of withdrawal (see withdrawal policy). In addition, we voluntarily accept unopened goods within 30 days of receipt.</p>
<h3>9. Warranty</h3><p>Statutory warranty rights apply. Please report defects to ${MAIL}.</p>
<h3>10. Liability</h3><p>We are fully liable for intent, gross negligence and personal injury. For slight negligence we are liable only for breach of essential contractual duties.</p>
<h3>11. Law</h3><p>Austrian law applies, excluding the UN Sales Convention. Consumers keep the protection of mandatory law of their country of residence. Place of jurisdiction for businesses is Vienna.</p>` }
},
widerruf: {
 de: { t: "Widerrufsbelehrung", h: `
<h3>Rücktrittsrecht</h3><p>Du hast das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen. Die Widerrufsfrist beträgt vierzehn Tage ab dem Tag, an dem du oder ein von dir benannter Dritter, der nicht der Beförderer ist, die Waren in Besitz genommen hast bzw. hat. Bei mehreren Waren in getrennten Lieferungen beginnt die Frist mit Erhalt der letzten Ware.</p>
<p>Um dein Rücktrittsrecht auszuüben, musst du uns (${CO}, ${ADR}, E-Mail: ${MAIL}) mittels einer eindeutigen Erklärung (z. B. ein mit der Post versandter Brief oder eine E-Mail) über deinen Entschluss, diesen Vertrag zu widerrufen, informieren. Du kannst dafür das unten stehende Muster-Widerrufsformular verwenden, das jedoch nicht vorgeschrieben ist. Zur Wahrung der Frist reicht es aus, dass du die Mitteilung vor Ablauf der Frist absendest.</p>
<h3>Folgen des Widerrufs</h3><p>Wenn du diesen Vertrag widerrufst, haben wir dir alle Zahlungen, die wir von dir erhalten haben, einschließlich der Lieferkosten (mit Ausnahme der zusätzlichen Kosten, die sich daraus ergeben, dass du eine andere Art der Lieferung als die von uns angebotene, günstigste Standardlieferung gewählt hast), unverzüglich und spätestens binnen vierzehn Tagen ab dem Tag zurückzuzahlen, an dem die Mitteilung über deinen Widerruf bei uns eingegangen ist. Für diese Rückzahlung verwenden wir dasselbe Zahlungsmittel, das du bei der ursprünglichen Transaktion eingesetzt hast, es sei denn, mit dir wurde ausdrücklich etwas anderes vereinbart; in keinem Fall werden dir wegen dieser Rückzahlung Entgelte berechnet. Wir können die Rückzahlung verweigern, bis wir die Waren wieder zurückerhalten haben oder bis du den Nachweis erbracht hast, dass du die Waren zurückgesandt hast, je nachdem, welches der frühere Zeitpunkt ist.</p>
<p>Du hast die Waren unverzüglich und in jedem Fall spätestens binnen vierzehn Tagen ab dem Tag, an dem du uns über den Widerruf unterrichtest, an uns zurückzusenden oder zu übergeben. Die Frist ist gewahrt, wenn du die Waren vor Ablauf der Frist absendest. Du trägst die unmittelbaren Kosten der Rücksendung der Waren. Du musst für einen etwaigen Wertverlust der Waren nur aufkommen, wenn dieser Wertverlust auf einen zur Prüfung der Beschaffenheit, Eigenschaften und Funktionsweise der Waren nicht notwendigen Umgang mit ihnen zurückzuführen ist.</p>
<h3>Ausnahme</h3><p>Das Rücktrittsrecht besteht nicht bei versiegelten Waren, die aus Gründen des Gesundheitsschutzes oder aus Hygienegründen nicht zur Rückgabe geeignet sind, wenn ihre Versiegelung nach der Lieferung entfernt wurde (§ 18 Abs. 1 Z 5 FAGG). Das betrifft geöffnete Snack-Beutel.</p>
<h3>Muster-Widerrufsformular</h3><p class="form">An ${CO}, ${ADR}, ${MAIL}:<br>Hiermit widerrufe(n) ich/wir den von mir/uns abgeschlossenen Vertrag über den Kauf der folgenden Waren: ____<br>Bestellt am ____ / erhalten am ____<br>Name: ____<br>Anschrift: ____<br>Datum, Unterschrift (nur bei Mitteilung auf Papier): ____</p>` },
 en: { t: "Withdrawal policy", h: `
<h3>Right of withdrawal</h3><p>You have the right to withdraw from this contract within fourteen days without giving any reason. The withdrawal period expires fourteen days from the day on which you, or a third party other than the carrier named by you, take possession of the goods.</p>
<p>To exercise the right of withdrawal, you must inform us (${CO}, ${ADR_EN}, email: ${MAIL}) of your decision by a clear statement (e.g. a letter sent by post or an email). You may use the model form below, but it is not obligatory. It is enough to send your notice before the period has expired.</p>
<h3>Effects of withdrawal</h3><p>If you withdraw, we will reimburse all payments received from you, including standard delivery costs, without undue delay and no later than fourteen days from the day we receive your notice, using the same means of payment, at no cost to you. We may withhold reimbursement until we have received the goods back or you have supplied proof of having sent them back. You must send back the goods within fourteen days and bear the direct cost of returning them. You are only liable for any loss in value resulting from handling beyond what is needed to establish their nature and characteristics.</p>
<h3>Exception</h3><p>The right of withdrawal does not apply to sealed goods that are unsuitable for return for health protection or hygiene reasons once unsealed after delivery. This applies to opened treat pouches.</p>
<h3>Model withdrawal form</h3><p class="form">To ${CO}, ${ADR_EN}, ${MAIL}:<br>I/We hereby give notice that I/we withdraw from my/our contract for the purchase of the following goods: ____<br>Ordered on ____ / received on ____<br>Name: ____<br>Address: ____<br>Date, signature (only if on paper): ____</p>` }
},
datenschutz: {
 de: { t: "Datenschutzerklärung", h: `
<h3>Verantwortlich</h3><p>${CO}, ${ADR}, ${MAIL}</p>
<h3>Hosting</h3><p>Diese Website wird bei Vercel Inc., 440 N Barranca Ave #4133, Covina, CA 91723, USA, gehostet. Beim Aufruf verarbeitet Vercel technisch notwendige Daten (IP-Adresse, Zeitpunkt, aufgerufene Seite, Browser) in Server-Logs, um die Seite sicher auszuliefern. Rechtsgrundlage ist unser berechtigtes Interesse (Art. 6 Abs. 1 lit. f DSGVO). Vercel ist nach dem EU-US Data Privacy Framework zertifiziert; zusätzlich gelten Standardvertragsklauseln.</p>
<h3>Speicherung im Browser</h3><p>Wir setzen keine Tracking-Cookies ein. Für Besucherstatistiken nutzen wir Vercel Web Analytics ohne Cookies und ohne Speicherung von IP-Adressen; Besucher werden nicht seitenübergreifend wiedererkannt (Art. 6 Abs. 1 lit. f DSGVO). Damit der Shop funktioniert, speichern wir in deinem Browser (Local Storage) nur deine Sprache, deinen Warenkorb, deine Merkliste und deine Design-Einstellungen und dein Lieferland, außerdem für die aktuelle Sitzung, ob das Begrüßungs-Intro schon lief. Diese Daten verlassen dein Gerät nicht und sind für den von dir gewünschten Dienst unbedingt erforderlich (§ 165 Abs. 3 TKG 2021). Du kannst sie jederzeit in deinem Browser löschen.</p>
<h3>Schriften und 3D-Grafik</h3><p>Schriften und die 3D-Bibliothek liegen auf unserem eigenen Server. Es werden dafür keine Daten an Dritte (z. B. Google) übertragen.</p>
<h3>Bestellungen</h3><p>Sobald der Shop Bestellungen annimmt, verarbeiten wir Name, Anschrift, E-Mail, Telefon (optional), Bestell- und Zahlungsdaten, um den Vertrag zu erfüllen (Art. 6 Abs. 1 lit. b DSGVO). Bestellung und Kasse laufen über Shopify International Ltd., Victoria Buildings, 1–2 Haddington Road, Dublin 4, Irland; die Zahlung über den jeweils gewählten Zahlungsanbieter; die Zustellung über den Versanddienstleister, an den wir Name und Anschrift übermitteln. Rechnungsdaten bewahren wir wegen der gesetzlichen Aufbewahrungspflicht (§ 132 BAO) sieben Jahre auf.</p>
<h3>Warteliste</h3><p>Wenn du dich in die Warteliste einträgst, speichern wir deine E-Mail-Adresse, Sprache, Land und den Zeitpunkt deiner Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Außerdem bekommst du einen persönlichen Empfehlungs-Code. Meldet sich jemand über deinen Link an, speichern wir, dass die Anmeldung über deinen Code kam, damit wir deinen Rabatt berechnen können. Die Person, die du einlädst, erfährt deine E-Mail-Adresse nicht. Die Bestätigungs- und Start-Mails versenden wir über den Dienst Resend (Resend, Inc., USA, Versand über Server in der EU); die Übermittlung ist durch EU-Standardvertragsklauseln abgesichert. Wir nutzen die Daten nur, um dich zum Start zu informieren und dir deinen 10-%-Code zu schicken. Gespeichert wird bei Vercel (Speicherort Frankfurt). Du kannst deine Einwilligung jederzeit per E-Mail an uns widerrufen; dann löschen wir deine Daten. Spätestens sechs Monate nach dem Start löschen wir die Warteliste.</p>
<h3>E-Mail-Kontakt</h3><p>Wenn du uns schreibst, verarbeiten wir deine Angaben, um deine Anfrage zu beantworten (Art. 6 Abs. 1 lit. b bzw. f DSGVO), und löschen sie, wenn sie nicht mehr nötig sind.</p>
<h3>Deine Rechte</h3><p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht, eine Einwilligung jederzeit zu widerrufen. Schreib dafür an ${MAIL}. Du kannst dich auch bei der Österreichischen Datenschutzbehörde beschweren: Barichgasse 40–42, 1030 Wien, <a href="https://www.dsb.gv.at" rel="noopener">www.dsb.gv.at</a>.</p>` },
 en: { t: "Privacy policy", h: `
<h3>Controller</h3><p>${CO}, ${ADR_EN}, ${MAIL}</p>
<h3>Hosting</h3><p>This site is hosted by Vercel Inc., 440 N Barranca Ave #4133, Covina, CA 91723, USA. Vercel processes technically necessary data (IP address, time, page, browser) in server logs to deliver the site securely, based on our legitimate interest (Art. 6(1)(f) GDPR). Vercel is certified under the EU-US Data Privacy Framework; standard contractual clauses also apply.</p>
<h3>Browser storage</h3><p>We use no tracking cookies. For visitor statistics we use Vercel Web Analytics without cookies and without storing IP addresses. To make the shop work, we store only your language, cart, wishlist and design settings in your browser's local storage, plus whether the intro has played in this session. This data stays on your device and is strictly necessary for the service you request. You can delete it in your browser at any time.</p>
<h3>Fonts and 3D graphics</h3><p>Fonts and the 3D library are served from our own server; no data goes to third parties such as Google.</p>
<h3>Orders</h3><p>Once the shop takes orders, we process your name, address, email, phone (optional), order and payment data to perform the contract (Art. 6(1)(b) GDPR). Checkout runs on Shopify International Ltd., Dublin, Ireland; payment via the provider you choose; delivery via our carrier. Invoices are kept for seven years as required by Austrian tax law.</p>
<h3>Waitlist</h3><p>If you join the waitlist, we store your email address, language, country and the time of your consent (Art. 6(1)(a) GDPR), plus your personal referral code and, if you joined via a friend's link, which code referred you (to calculate discounts; your email is never shown to others), and we send confirmation and launch emails via Resend (Resend, Inc., USA, sending via EU servers, covered by EU standard contractual clauses), only to tell you about the launch and send your 10% code. Data is stored with Vercel (Frankfurt). You can withdraw consent at any time by email and we will delete your data; the list is deleted at the latest six months after launch.</p>
<h3>Your rights</h3><p>You have the right of access, rectification, erasure, restriction, data portability and objection, and may withdraw consent at any time. Write to ${MAIL}. You can also complain to the Austrian Data Protection Authority, Barichgasse 40–42, 1030 Vienna, <a href="https://www.dsb.gv.at" rel="noopener">www.dsb.gv.at</a>.</p>` }
},
versand: {
 de: { t: "Versand und Zahlung", h: draft.de + `
<h3>Lieferländer</h3><p>Österreich und Deutschland.</p>
<h3>Versandkosten</h3><p>Österreich: 4,90 €, ab 49 € Bestellwert kostenlos.<br>Deutschland: 6,90 €, ab 59 € Bestellwert kostenlos.<br>Für Abo-Lieferungen gilt dasselbe.</p>
<h3>Lieferzeit</h3><p>Wir verpacken deine Bestellung innerhalb von 1 bis 2 Werktagen. Die Zustellung dauert danach in Österreich meist 1 bis 3, nach Deutschland 2 bis 4 Werktage. Versand mit der Österreichischen Post bzw. einem Paketdienst (z. B. GLS oder DPD); du bekommst eine Sendungsnummer per E-Mail.</p>
<h3>Zahlarten</h3><p>Kreditkarte (Visa, Mastercard), PayPal, Klarna, Apple Pay und Google Pay. Die Zahlung wird sicher über unsere Kasse abgewickelt; wir sehen deine Kartendaten nie. Bei Kreditkarte, PayPal, Apple Pay und Google Pay wird der Betrag bei der Bestellung belastet, beim Abo jeweils vor dem Versand.</p>
<h3>Rückgabe</h3><p>Ungeöffnete Ware kannst du innerhalb von 30 Tagen zurückgeben. Details zum gesetzlichen Rücktrittsrecht stehen in der Widerrufsbelehrung.</p>` },
 en: { t: "Shipping and payment", h: draft.en + `
<h3>Delivery countries</h3><p>Austria and Germany.</p>
<h3>Shipping costs</h3><p>Austria: €4.90, free from €49.<br>Germany: €6.90, free from €59.<br>The same applies to subscriptions.</p>
<h3>Delivery time</h3><p>We pack your order within 1 to 2 working days. Delivery then usually takes 1 to 3 working days in Austria and 2 to 4 to Germany. You get a tracking number by email.</p>
<h3>Payment methods</h3><p>Credit card (Visa, Mastercard), PayPal, Klarna, Apple Pay and Google Pay, processed securely at checkout; we never see your card details.</p>
<h3>Returns</h3><p>You can return unopened goods within 30 days. See the withdrawal policy for your statutory rights.</p>` }
}
};
})();
