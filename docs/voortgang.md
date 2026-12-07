# Voortgang Bonvrij

## Fase 1: Projectbasis ✅ afgerond (2026-10-19)

### Opgeleverd

- **Backend** (Spring Boot 4.1.1, Java 21, Maven):
  - `GET /api/v1/health`: 200 met `UP` als de database bereikbaar is, anders 503
  - Flyway-migratie V1
  - profielen `local` (leest `../.env`) en `prod` (alles uit omgevingsvariabelen)
  - Spring Security: alles geweigerd behalve health en documentatie
  - OpenAPI/Swagger UI, alleen lokaal
- **Docker Compose** met PostgreSQL 17, alleen bereikbaar via `127.0.0.1`.
- **Flutter-app**:
  - Riverpod en GoRouter
  - Material 3-design system: donkerblauw en blauwgroen, contrast gecontroleerd
  - onderste navigatie met Overzicht, Producten en Instellingen
  - lege toestanden en scherm "Aankoop toevoegen" met drie opties
  - privacy-informatie
  - alle teksten in het Nederlands
- **Docs**: README met startcommando's, architectuur, beslissingen en API-overzicht.

### Getest

| Controle | Resultaat | Waar |
|---|---|---|
| `mvn verify` | 11 tests geslaagd, 0 overgeslagen (4 tegen echte PostgreSQL via Testcontainers) | macOS |
| `mvn spring-boot:run` + `curl /api/v1/health` | `{"status":"UP","database":"UP",...}` | macOS |
| `flutter analyze` | No issues found | Flutter 3.47.7 / Dart 3.13.5 |
| `flutter test` | 10 tests geslaagd | Flutter 3.47.7 |
| App starten | Draait | iOS-simulator (iOS 27) en fysieke Samsung-telefoon (Android) |

### Bekende beperkingen

- Knoppen voor scannen, importeren en handmatig invoeren tonen nog "Deze functie is nog in ontwikkeling."
- Herinneringen, export en verwijderen in Instellingen zijn uitgeschakeld (fase 5).
- Er is nog geen Maven Wrapper (`mvn -N wrapper:wrapper` kan nu lokaal worden uitgevoerd).
- De bundel-ID `nl.garantiebewaker.garantiebewaker` is tijdelijk. Wijzig hem vóór publicatie naar een domein dat je zelf bezit.
- Docker Desktop moet draaien voordat je de backend start.
- Er is nog niet handmatig gecontroleerd hoe de app eruitziet met grote systeemletters (fase 6).

## Fase 2: Lokale productfunctionaliteit ✅ afgerond (2026-10-19)

### Opgeleverd

- **Lokale database** (SQLite via `sqflite`, zie beslissing B5):
  - tabellen `products`, `documents` en `reminders`
  - foreign keys met `ON DELETE CASCADE`
  - migratiesysteem
- **Domein**:
  - Product en ProductCategory
  - ProductInput met ProductValidator: Nederlandse foutmeldingen
  - ProductQuery: zoeken (zonder hoofdletter- en accentgevoeligheid), filteren op categorie, drie sorteringen
- **Nederlandse invoer en notatie**:
  - bedragen zoals `1.299,00` en `12,50`, opgeslagen in centen
  - datums zoals `19 oktober 2026`
- **Schermen**:
  - dashboard met aantal, naderende datums (30 dagen) en recent toegevoegd
  - productoverzicht met zoeken, filters en sorteren
  - productdetail met bewerken en met verwijderen na bevestiging
  - formulier voor toevoegen en bewerken met validatie, en een bevestiging bij niet-opgeslagen wijzigingen
- **Centrale foutafhandeling** met begrijpelijke Nederlandse meldingen.

### Getest

| Controle | Resultaat |
|---|---|
| `flutter analyze` | No issues found |
| `flutter test` | 94 tests geslaagd (unit, repository tegen echte SQLite, notifier, widgets) |
| Handmatig op toestel | Toevoegen, zoeken, filteren, bewerken, verwijderen: werkt |
| Terug met niet-opgeslagen wijzigingen | Vraagt bevestiging via AppBar-pijl, Android-terugknop/gebaar en iOS-veeggebaar |
| App herstarten | Producten blijven bewaard |

### Gevonden en opgelost tijdens het testen

- Hero-conflict: twee zwevende knoppen hadden dezelfde tag in de tabbladen.
- De standaard terugknop omzeilde de bevestiging bij niet-opgeslagen wijzigingen. Het formulier heeft nu een eigen terugknop.

### Bekende beperkingen

- De herinneringsdatum wordt bewaard, maar er gaan nog geen meldingen af (fase 5).
- Er kunnen nog geen documenten aan een product worden gekoppeld (fase 3).
- Scannen en importeren tonen nog "nog in ontwikkeling" (fase 3 en 4).

## Fase 3a: Documentbeheer ✅ afgerond (2026-10-19)

### Opgeleverd

- **Kassabon scannen**: camera, daarna controleren met "Gebruiken" of "Opnieuw".
- **Importeren**: PDF of afbeelding uit Bestanden/Downloads of uit de fotobibliotheek.
- **Veilige opslag** in de app-private map (Application Support).
  - In de database staat alleen het relatieve pad.
  - Het type wordt herkend aan de inhoud; maximaal 25 MB.
  - Paden worden streng gecontroleerd (geen path traversal).
- **Tijdelijke bestanden** van camera en kiezer worden direct verwijderd. Losse bestanden worden bij het opstarten opgeruimd.
- **Documenten per product**:
  - toevoegen bij een nieuw product (in het formulier) of bij een bestaand product (op het detailscherm)
  - bekijken: PDF via pdfrx, afbeeldingen met zoom
  - soort wijzigen
  - verwijderen na bevestiging
- **Product verwijderen** verwijdert ook alle documentbestanden.
- **iOS**: Nederlandse toestemmingsteksten voor camera en fotobibliotheek; ontwikkeltaal `nl`. De appnaam is "Bonvrij".

### Getest

| Controle | Resultaat |
|---|---|
| `flutter analyze` | No issues found |
| `flutter test` | 145 tests geslaagd (o.a. bestandsopslag op echt bestandssysteem, repository tegen echte SQLite, volledige scan- en importstroom) |
| Kassabon scannen (Samsung) | Werkt, inclusief "Opnieuw" |
| PDF importeren | Werkt |
| Document openen (PDF en foto) | Werkt |
| Product met document verwijderen | Werkt |

### Opmerkingen

- **Cameratoestemming op Android**: de app vraagt geen cameratoestemming. `image_picker` gebruikt de camera-app van het systeem, dus er is niets in te stellen. Dat is zo bedoeld en goed voor de privacy.
- **Nog te testen op een echte iPhone**: de melding als cameratoegang is geweigerd. De simulator heeft geen camera.

### Bekende beperkingen

- Foto's kunnen nog niet worden bijgesneden of rechtgezet. Dat wordt in fase 4 beoordeeld, samen met OCR.
- Android kan de app afsluiten terwijl de camera open is (bij weinig geheugen). In dat geval gaat de foto verloren en moet de gebruiker opnieuw scannen.
- Delen vanuit andere apps: zie fase 3b.

## Fase 3b: Bestanden ontvangen uit andere apps ✅ afgerond (2026-10-19)

### Opgeleverd

- **iOS**: Bonvrij staat in het deelmenu bij "Openen met" voor PDF, JPEG, PNG en HEIC.
  - geen Share Extension nodig (beslissing B9)
  - nooit de standaard-app voor deze bestanden
- **Android**: Bonvrij verschijnt bij "Delen" en "Openen met", bijvoorbeeld vanuit Mijn bestanden, Galerij en Gmail.
- **Verwerking**: een binnenkomend bestand wordt gecontroleerd en veilig opgeslagen. Daarna opent "Product toevoegen" met het document erbij.
- **Opruimen**: tijdelijke kopieën worden verwijderd (cache en iOS `Documents/Inbox`).
- **Testbestanden**: fictieve factuur (PDF) en kassabon (JPG) in `docs/testbestanden/`.

### Getest

| Controle | Resultaat |
|---|---|
| `flutter analyze` / `flutter test` | Geslaagd volgens de gebruiker (uitvoer niet in het verslag opgenomen) |
| Samsung: delen vanuit Mijn bestanden, Galerij en Gmail | Werkt (bevestigd door de gebruiker) |
| Samsung: app open en app gesloten | Werkt (bevestigd door de gebruiker) |
| iPhone-simulator: delen vanuit Bestanden | Werkt (bevestigd door de gebruiker) |

### Bekende beperkingen

- Er wordt één bestand tegelijk ontvangen. Bij delen van meerdere bestanden wordt alleen het eerste gebruikt.
- iOS Mail is alleen op een echte iPhone te testen.

## Fase 4: Herkenning van bonnen en facturen ✅ afgerond (2026-10-21)

### Opgeleverd

- **Tekst lezen op het toestel**, zonder internet of clouddienst:
  - foto's via OCR: Apple Vision op iOS, ML Kit op Android (pakket `text_sight`, beslissing B10)
  - digitale PDF's: de tekstlaag wordt direct gelezen (`pdfrx`)
  - gescande PDF-pagina's worden als afbeelding door OCR gehaald (maximaal 10 pagina's)
- **Parser** (`ReceiptParser`, pure Dart) zoekt winkel, aankoopdatum, totaalbedrag, productregels en btw, met een zekerheid per veld.
- **Controleformulier**:
  - een kaart "Gegevens overgenomen uit het document" met het totaalbedrag van het document
  - onder elk overgenomen veld een hint; onzekere velden in oranje met een waarschuwingsicoon
  - de hint verdwijnt zodra de gebruiker het veld aanpast
  - bij meerdere producten kiest de gebruiker zelf welk product hij bewaart; het totaalbedrag wordt niet aan één product gekoppeld
  - lukt herkennen niet of is het geen aankoopbewijs, dan een duidelijke melding en gewoon zelf invullen
- **Privacy**: de herkende tekst wordt niet opgeslagen (beslissing B11). Alleen wat de gebruiker met "Opslaan" bevestigt, komt in de database.
- **Platform**: iOS-minimumversie 16.0, Android minSdk 24; de cameratoestemming die ML Kit toevoegt is verwijderd.

### Verbeteringen na testen met een echte bon (Kruidvat)

- Productregels stoppen bij "Subtotaal" of "Aantal artikelen"; voordeel-, spaar- en pinterminalregels zijn geen product of totaal.
- "Kruidvat" werd als btw-regel gezien (het woord bevat "vat"); opgelost.
- Een logo dat als losse letter wordt gelezen ("OKRUIDVAT") wordt genegeerd.
- Naam op de ene regel en "2 x 8,49 per stuk" op de volgende regel worden samengevoegd; de stuksprijs wordt de productprijs.
- Een foto zonder bedrag of datum geeft "Geen gegevens herkend" in plaats van een gegokte winkelnaam.

### Getest

| Controle | Resultaat |
|---|---|
| `flutter analyze` | No issues found |
| `flutter test` | Alle tests geslaagd (parser met nagemaakte voorbeeldbonnen, tekstopbouw, PDF-/OCR-service, volledige stroom van scannen tot opslaan) |
| Testfactuur (PDF) en testbon (foto) op de Samsung | Juist herkend (bevestigd door de gebruiker) |
| Testbon (foto) op de iPhone-simulator | Juist herkend met Apple Vision (bevestigd door de gebruiker) |
| Echte Kruidvat-bon op de Samsung | Winkel, producten en stuksprijs juist na de verbeteringen (bevestigd door de gebruiker) |
| Foto zonder bon | Melding "geen gegevens herkend" |
| Herkend veld aanpassen | Hint verdwijnt (bevestigd door de gebruiker) |

### Bekende beperkingen

- Herkenning werkt met vaste regels. Bonnen met een ongewone opmaak kunnen deels verkeerd herkend worden; de gebruiker controleert altijd alles voor het opslaan.
- Op Android wordt het herkenningsmodel bij het eerste gebruik gedownload (eenmalig internet nodig).
- Foto's worden niet bijgesneden of rechtgezet. Een scheve of gekreukte bon wordt minder goed gelezen.
- De PDF-import met herkenning is niet op iOS getest: het lukte niet de testfactuur in de simulator te zetten. Het lezen van PDF's gebeurt op beide platformen met dezelfde code (pdfrx/PDFium) en werkt op Android.
- Testen op een echte iPhone lukte nog niet (ondertekening met een gratis Apple-account). Dit volgt bij de publicatievoorbereiding.

## Fase 5: Herinneringen en privacy ✅ afgerond (2026-10-21)

### Opgeleverd

- **5a – Herinneringen** (beslissing B12):
  - lokale meldingen rond 9:00 op de herinneringsdatum; tikken opent het product
  - alles opnieuw inplannen na opslaan of verwijderen en bij elke start; maximaal 50 ingepland
  - toestemming pas bij het aanzetten van een herinnering; zonder toestemming blijft de herinnering bewaard
  - Instellingen: standaardherinnering (1 week tot 3 maanden), status van meldingen, testmelding
  - productnaam verborgen op het Android-vergrendelscherm
  - nieuwe tabel `settings` (databaseversie 2), met migratietest vanaf versie 1
- **5b – Privacy** (beslissing B13):
  - export als ZIP: `producten.csv` (beveiligd tegen CSV-injectie), alle aankoopbewijzen en een uitleg
  - alle lokale gegevens verwijderen, pas na een bevestigingsvinkje
  - cache van de bestandskiezer wordt bij elke start opgeruimd
  - test die afdwingt dat logregels alleen het fouttype bevatten
  - app-versie bij "Over Bonvrij"

### Getest

| Controle | Resultaat |
|---|---|
| `flutter analyze` / `flutter test` | Geslaagd (op de Mac van de gebruiker en in GitHub Actions) |
| Meldingen toestaan, testmelding, standaardherinnering, voorstel in formulier | Werkt op Samsung en iPhone-simulator (bevestigd door de gebruiker) |
| Export maken en ZIP openen | Werkt op beide toestellen (bevestigd door de gebruiker) |
| Versienummer | Werkt op beide toestellen (bevestigd door de gebruiker) |
| Melding op de herinneringsdatum zelf, product openen via de melding | Werkt (bevestigd door de gebruiker) |
| Alle lokale gegevens verwijderen | Werkt op beide toestellen (bevestigd door de gebruiker) |

### Bekende beperkingen

- Android mag een melding iets later tonen (niet-exact inplannen, om geen extra toestemming nodig te hebben).
- Bij meer dan 50 toekomstige herinneringen worden de latere pas ingepland bij een volgende start van de app.
- De export wordt in het geheugen opgebouwd. Bij honderden grote foto's kan dat traag zijn of te veel geheugen vragen.
- De app heeft geen eigen back-up. Een export moet de gebruiker zelf bewaren.

## Fase 6: Kwaliteitscontrole ✅ afgerond (2026-10-21)

### Opgeleverd

- **Automatische controle (GitHub Actions)** bij elke push: `dart format`-controle, `flutter analyze`, `flutter test` en `mvn verify` (met PostgreSQL via Testcontainers). Fouten verschijnen als annotaties bij de commit. Een commit met `[format]` in de boodschap laat de code automatisch opmaken.
- **Opmaak:** alle Dart-code opgemaakt met `dart format`.
- **Toegankelijkheid:**
  - automatische tests op tikgrootte (48×48 / 44×44), labels voor schermlezers en tekstcontrast voor alle hoofdschermen
  - productkaarten, de overzichtskaart en datumvelden worden als één knop voorgelezen
  - beschrijvingen bij foto's en PDF's
- **Schermformaten:** alle hoofdschermen getest op een klein (320×568) en groot (412×915) scherm, met normale tekst en tekst op 200%. Gevonden en opgelost:
  - productkaart: een lange prijs duwde de rest uit beeld
  - formulier: "Aankoopprijs" en "Valuta" passen niet naast elkaar bij grote tekst; nu onder elkaar
  - keuzelijsten (categorie, valuta) kapten tekst niet netjes af
  - vensters konden bij grote tekst niet helemaal getoond worden; ze scrollen nu
  - de knop "Aankoop toevoegen" viel bij de grootste iOS-tekst (310%) deels buiten beeld (gevonden door de gebruiker op de iPhone-simulator). Het label groeit nu tot maximaal 150%; past het dan nog niet, dan wordt het een ronde plusknop met tooltip
- **Documentatie:** README herschreven, [handmatige acceptatietests](acceptatietests.md) toegevoegd.

### Getest

| Controle | Resultaat |
|---|---|
| GitHub Actions: Flutter (analyse en tests) | Geslaagd |
| GitHub Actions: Spring Boot (`mvn verify`) | Geslaagd |
| Handmatige acceptatietests op de toestellen | Zie [acceptatietests.md](acceptatietests.md) |

### Bekende beperkingen

- Een echte iPhone is nog niet getest (camera, meldingen, "Openen met" vanuit Mail). Dit staat op de publicatiechecklist.
- De PDF-import is op iOS alleen via dezelfde code als op Android gedekt, niet handmatig op de simulator.
- Offline gebruik is alleen op de Samsung handmatig getest; de app bevat geen netwerkcode.
- Gescande en meerpagina-PDF's zijn alleen automatisch getest, niet met een echt bestand op een toestel.

## Fase 7: Voorbereiding op uitbreiding ✅ afgerond (2026-10-21)

### Opgeleverd

- [uitbreidingen.md](uitbreidingen.md): hoe accounts, cloudback-up en synchronisatie, serveropslag van documenten, Plus via in-app-aankopen en AI-herkenning later veilig kunnen worden toegevoegd. Niets daarvan is gebouwd.
- [publicatie-checklist.md](publicatie-checklist.md): accounts en kosten, technische stappen (app-ID, icoon, ondertekening, target-SDK, privacymanifest), privacyverklaring en store-labels, winkelpagina, TestFlight en de verplichte gesloten test van Google Play (12 testers, 14 dagen).

### Open beslissingen (vóór publicatie)

1. Eigen app-ID (bundel-ID), na publicatie niet meer te wijzigen.
2. Alleen iPhone of ook iPad.
3. Back-ups van iCloud en Google aan laten (advies) en vermelden in de privacyverklaring.
4. Beschikbaarheid van de naam "Bonvrij" in beide stores.

## Na de MVP: naam en nieuw ontwerp ✅ afgerond (2026-10-21)

### Opgeleverd

- **Naam Bonvrij** (B14): alle teksten, appnaam, meldingen en export. Interne namen
  (pakket, database, tijdelijk app-ID) bewust ongewijzigd.
- **Nieuw ontwerp** (B15), volgens de mockup van de product-eigenaar:
  - onderbalk met Home, Producten, ronde plusknop, Documenten en Instellingen
  - welkomstscherm (één keer) en Home met begroeting, tegels en "Recent toegevoegd"
  - productkaarten met categorie-icoon en "Over N dagen"
  - productdetails met labels, uitklapbare gegevens en knoppen onderaan
  - herkenningsscherm met voortgangsbalk en stappen; controlescherm met "Herkenning: goed/controleren"
  - nieuw: tabblad **Documenten** en scherm **Herinneringen** met hoofdschakelaar
  - **camera in de app**, met kader, flitser en "Kiezen uit foto's"; zonder microfoon
  - app-icoon, opstartscherm, meldingsicoon (Android) en lettertype Poppins (SIL OFL)
- **CI uitgebreid:** foutdetails en gemiste tikken als annotaties, automatisch opmaken met `[format]`.

### Getest

| Controle | Resultaat |
|---|---|
| GitHub Actions: analyse, alle tests, backend | Geslaagd |
| Nieuwe tests: welkom, Home, Documenten, Herinneringen, hoofdschakelaar, scanner zonder camera, 310% tekst | Geslaagd |
| Ontwerp, icoon en camera op Samsung en iPhone-simulator | Werkt (bevestigd door de gebruiker) |

### Bekende beperkingen

- De camera is niet automatisch te testen; handmatig getest op de Samsung. Op een echte iPhone nog niet.
- Geweigerde cameratoestemming is nog niet handmatig getest op de Samsung.
- iOS-camera: Apple kan bij de beoordeling een microfoontekst (`NSMicrophoneUsageDescription`) vragen, ook al gebruikt de app de microfoon niet. Zie de publicatiechecklist.

## Publicatievoorbereiding: deel 1 ✅ afgerond (2026-10-21)

- App-ID `nl.bonvrij.app` (iOS en Android), domein bonvrij.nl geregistreerd (B16).
- Alleen iPhone; versie 1.0.0+1; `ITSAppUsesNonExemptEncryption = false`.
- Android-ondertekening voorbereid via `android/key.properties` (nooit in Git).
- Privacyverklaring geschreven ([privacyverklaring.md](privacyverklaring.md)); back-ups van
  iCloud en Google blijven aan en worden vermeld. Supportadres: bonvrij.app@gmail.com.
- Getest door de gebruiker op Samsung en iPhone-simulator na herinstallatie: welkomstscherm,
  icoon, product toevoegen, camera, testmelding, versie 1.0.0.

Daarna (21-10-2026, avond):
- Website online op **https://bonvrij.nl** met privacyverklaring op https://bonvrij.nl/privacy/
  (GitHub Pages, DNS bij TransIP). Naam van de verantwoordelijke ingevuld.
- Winkelteksten voor App Store en Google Play: [winkelteksten.md](winkelteksten.md).

22-10-2026: winkelafbeeldingen klaar ([docs/winkel/](winkel/README.md)):
- 6 schermafbeeldingen voor iPhone (1320×2868) en 6 voor Android (1080×1920), met koppen in de
  huisstijl; feature-afbeelding (1024×500) en icoon (512×512) voor Google Play.
- Gemaakt door de workflow "Schermafbeeldingen" met fictieve voorbeeldgegevens, en daarna
  `scripts/store_images.py`.
- In de testversie: Instellingen → Testversie → "Voorbeeldgegevens laden" (niet in de
  winkelversie). Knoppen gebruiken nu ook Poppins; "Toon alles" staat rechts.

Nog open: upload-sleutel voor Android, ontwikkelaarsaccounts,
privacymanifest iOS, test op een echte iPhone, 12 testers voor Google Play.
Zie de [publicatiechecklist](publicatie-checklist.md).

## Na publicatievoorbereiding: serienummer of IMEI ✅ (2026-11-03)

- Optioneel veld per product, met kopieerknop, zoeken, export en herkenning op facturen (B19).
- Labels van invoervelden altijd boven het vak.
- Gecontroleerd met automatische tests (opslag en migratie, invoer, zoeken, export, herkenning,
  schermen) en schermafbeeldingen; door de gebruiker goedgekeurd op basis van de schermafbeeldingen.
- Buildnummer verhoogd naar `1.0.0+2` voor de volgende upload.

## iOS ingediend bij Apple (2026-11-03)

- iPhone via kabel gekoppeld aan Xcode (team Shakeel Bechan), `flutter build ipa`, upload met
  Transporter: build 1.0.0 (2).
- Getest op een echte iPhone met `flutter run --release`: camera, herkenning, PDF vanuit Mail,
  testmelding, serienummer.
- App Store Connect volledig ingevuld; ingediend voor beoordeling. Android volgt na de gesloten
  test (B18).

## 🎉 Bonvrij goedgekeurd voor de App Store (2026-11-05)

- Apple heeft versie 1.0.0 (2) goedgekeurd; de app komt binnen 24 uur live in Nederland en België.
- Android: gesloten test in beoordeling bij Google; daarna 12 testers × 14 dagen.

## Engelse versie, 1.1.0 (3) (2026-11-05)

- De app volgt de taal van de telefoon: Nederlands bij `nl`, anders Engels (Brits als standaard).
  Alle schermen, meldingen, datums, bedragen en iOS-toestemmingsteksten zijn vertaald.
- De herkenning leest nu ook Engelse bonnen en facturen: £, $, CHF; maand-eerst-datums bij dollars;
  Engelse maandnamen; trefwoorden voor totaal, betaling en btw.
- Engelse winkelteksten ([winkelteksten.md](winkelteksten.md)), privacyverklaring op
  https://bonvrij.nl/en/privacy/ en schermafbeeldingen in `docs/winkel/*-en`.
- Getest: automatische tests (CI groen) en schermafbeeldingen in beide talen, door de gebruiker
  goedgekeurd. Nog niet getest met een echte Engelse bon.
- 1.1.0 (3) ingediend bij Apple (met Engels (VK)) en als gesloten-testrelease bij Google Play,
  plus Engelse winkelpagina's (en-GB en en-US).
- Apple: Nederland en België stonden op "Cannot Sell – Trader Status Not Provided"; de
  DSA-status is op 5-11 ingevuld (Active). Op 6-11 stonden beide op "Available": Bonvrij is te downloaden.
- 7-11: Apple heeft 1.1.0 goedgekeurd (Ready for Distribution); de app staat in 174 landen
  (alle behalve China). "Automatisch in toekomstige landen" staat uit.

## Modelnummer, 1.2.0 (4) (2026-11-07)

- Nieuw optioneel veld **Modelnummer** (na Categorie), met herkenning op facturen ("Model:",
  "Modelnummer", "Typenr.", "Type:", "MPN"), kopieerknop, zoeken en exportkolom. Databaseversie 4.
- Model- en serienummer staan bij alle categorieën behalve Kleding en Meubels; is er al iets
  ingevuld of herkend, dan blijft het veld zichtbaar.
- Getest met automatische tests (CI groen) en schermafbeeldingen; door de gebruiker goedgekeurd.
  Niet getest met een echte factuur met modelnummer.
- Idee voor later: typeplaatje scannen (model- en serienummer met de camera, op het toestel).

## Reservekopie terugzetten, 1.3.0 (5) — samengevoegd 7-11

- Export bevat nu `bonvrij-backup.json`; **Gegevens herstellen** in Instellingen en **Ik heb een
  reservekopie** op het welkomstscherm zetten een export terug (eerst alles controleren, geen
  dubbelen, kapotte bestanden geweigerd, herinneringen opnieuw ingepland).
- Kaart "Maak een reservekopie" op Home (na een week, daarna maandelijks; "Later" = een maand).
- Privacyteksten eerlijker over de Android-back-up (max. 25 MB per app).
- CI groen, schermafbeeldingen goedgekeurd door de gebruiker (7-11). Na de goedkeuring van 1.2.0
  door Apple samengevoegd; website met de nieuwe privacyteksten gepubliceerd. Nog handmatig
  testen: export → app verwijderen → "Ik heb een reservekopie".
- Open idee: e-mailadressen verzamelen (keuze nog niet gemaakt; voorkeur via de website).

## Rustiger formulier, 1.3.0 (5) — samengevoegd 7-11

- Geen "(optioneel)" meer; voorbeelden in de velden (bijv. "bijv. Bosch", "bijv. SM-S921B").
- Model- en serienummer achter één regel "Model- en serienummer toevoegen" (open als er iets is
  ingevuld of herkend); IMEI-tip alleen bij Telefoon en tablet.
- Na scannen: goed herkende velden alleen ✨-icoon, tekst alleen bij onzekere velden.
- Snelkeuze garantie: 1 / 2 / 3 / 5 jaar vanaf de aankoopdatum (de gebruiker kiest), kortere uitleg.
- CI groen, schermafbeeldingen goedgekeurd door de gebruiker (7-11). Samen met `herstellen` in 1.3.0.
- Garantie-snelkeuze op verzoek boven het datumveld gezet. Getest door de gebruiker in de
  iOS-simulator (formulier, export, app verwijderen, terugzetten): werkt.
- 8-11: 1.3.0 (5) ingediend bij Apple, met nieuwe schermafbeeldingen (NL en EN).

## Google Play: productietoegang aangevraagd (2026-11-25)

- Gesloten test afgerond: ca. 26 testers (vooral familie en vrienden, aangevuld via een betaalde
  dienst), 14+ dagen, 0 crashes/ANR's. Feedback: simpel te gebruiken, goed en handig.
- Vragenlijst ingevuld (Nederlands, max. 300 tekens per antwoord; zie play-productietoegang.md)
  en ingediend. Wachten op het besluit van Google; daarna productierelease en landen kiezen.

## MVP: definitie van klaar

| Eis uit het projectplan | Status |
|---|---|
| Flutter-app werkt op iOS en Android | ✅ Samsung (Android 16) en iPhone-simulator (iOS 27) |
| Producten lokaal beheren | ✅ |
| Kassabonnen fotograferen en met OCR verwerken | ✅ |
| PDF-facturen importeren en verwerken | ✅ |
| Herkende gegevens corrigeren | ✅ |
| Originele documenten veilig lokaal bewaren | ✅ |
| Lokale herinneringen instellen | ✅ |
| Verwijderen en foutafhandeling betrouwbaar | ✅ |
| Zonder internet bruikbaar | ✅ (eerste ML Kit-download op Android uitgezonderd) |
| Spring Boot-backend start, healthcheck werkt | ✅ |
| Databaseconfiguratie en migraties gedocumenteerd en getest | ✅ Flyway + Testcontainers |
| Geautomatiseerde tests slagen | ✅ lokaal en in GitHub Actions |
| Bekende beperkingen vermeld | ✅ per fase hierboven |
| Instructies om te starten en te testen | ✅ README |

## 🎉 Bonvrij live in Google Play (2026-11-27)

- Google heeft de productierelease goedgekeurd. Play Store:
  https://play.google.com/store/apps/details?id=nl.bonvrij.app
- Website: knoppen naar App Store én Google Play.

## Na de lancering (2026-12-02 tot 2026-12-07)

- Website: QR-code (alleen op de computer zichtbaar) naar **bonvrij.nl/download/**. Die pagina stuurt
  iPhone naar de App Store en Android naar Google Play; op een computer toont hij beide knoppen.
  Getest door de gebruiker met iPhone en Samsung: werkt.
- Facebook-pagina **Bonvrij** aangemaakt (type Bedrijf, categorie App-pagina), met omslagfoto,
  bio en de knop "Meer informatie" naar bonvrij.nl/download. Berichten in Facebook-groepen gaan via
  het privé-account (groepen laten pagina's vaak niet toe).
- Bio-links op Instagram en Facebook naar bonvrij.nl/download.
- Reels-schema aangepast: Vervaagde bon (4-12), IMEI (8-12), Nieuwe telefoon (11-12), Privacy (15-12).

## 🚀 Lanceerdag (2026-11-27)

- Website: officiële App Store- en Google Play-knoppen, groter en naast elkaar (ook op de telefoon).
- Voice-overs gemaakt met ElevenLabs (Starter, commerciële licentie; eerste maand $1, daarna
  opzeggen). Alle zes video's hebben nu stem en ondertiteling in de Bonvrij-stijl (Poppins, wit
  blokje, "Bonvrij" in groen), gemaakt op de originele staande video's: `bonvrij-*-stem.mp4`.
  De gebruiker bewaart ze op de Mac.
- Zes omslagen (1080×1920, belangrijke inhoud in het midden voor het 3:4-profielraster).
- **Sam-video geplaatst op TikTok en Instagram** (27-11), met AI-label en "Je merk" op TikTok.
- Planning Reels (19:00–21:00): Black Friday (28/29-11), Vervaagde bon (1-12), IMEI (4-12),
  Nieuwe telefoon (8-12), Privacy (11-12).
- Nog te doen: WhatsApp-bericht, verhaal op privé-account, testers om een review vragen.

## Google Play: productie ingediend (2026-11-27)

- Productietoegang goedgekeurd door Google. Productierelease 5 (1.3.0), 100% uitrol, 177 landen
  plus "rest van de wereld", ingediend voor beoordeling. Daarna: Play Store-link op de website
  en lanceerdag.

## Marketing (2026-11-25)

- Zes promotievideo's (animatie, 1080×1920) in `marketing/video`, met voice-overteksten
  (stem nog toevoegen via CapCut of ElevenLabs; uploaden volgt).
- Instagram-account ingericht met profielfoto, hoogtepunten en de eerste zes berichten
  (`marketing/instagram`).
- De projectmap op de Mac heet nu `~/Projects/Bonvrij`.
- Sociale media: Instagram **@bonvrij** (bedrijfsaccount, App-pagina) en TikTok **@bonvrij.app**
  (persoonlijk account; zakelijk kan pas met KvK-verificatie). Grote promotie pas als de app
  ook in Google Play staat (lanceerdag).
- bonvrij.nl heeft een downloadknop naar de App Store
  (https://apps.apple.com/nl/app/bonvrij/id6826378795) en "Android: binnenkort in Google Play".

## Volgende stap (bijgewerkt 2026-11-25)

De punten van oktober (open beslissingen, publicatiechecklist, testen) zijn allemaal afgerond:
Bonvrij staat in de App Store (174 landen) en de gesloten test van Google Play is klaar.

Nu open:

1. **Google Play:** wachten op het besluit over productietoegang; daarna productierelease
   (1.3.0) en landen kiezen.
2. ~~Apple: goedkeuring van 1.3.0~~ ✅ goedgekeurd.
3. ~~Testen op een echte iPhone~~ ✅ gedaan door de gebruiker.
4. **Marketing:** eerst meer bekendheid en downloads, zie [marketingplan.md](marketingplan.md).
5. **Later, nog te beslissen:**
   - e-mailadressen verzamelen (voorkeur via de website)
   - Bonvrij Plus ([plus-plan.md](plus-plan.md)): komt er, ná de marketing
   - in de app om een beoordeling vragen
   - typeplaatje scannen
