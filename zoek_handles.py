# ============================================================
# Misdaad Monitor - configuratie
# Dit is het enige bestand dat je hoeft aan te passen.
# Na een wijziging: committen en pushen, de volgende run pakt het op.
# ============================================================

# ------------------------------------------------------------
# RSS-BRONNEN
# weight: hoe zwaar een bron meetelt in de score (0 = neutraal).
# Geverifieerd = URL gecontroleerd op 5 juli 2026.
# Feeds die niet werken verschijnen in de digest onder "Bronstatus",
# zodat je meteen ziet als er iets stuk is.
# ------------------------------------------------------------
rss_feeds:
  - name: "NOS Binnenland"
    url: "https://feeds.nos.nl/nosnieuwsbinnenland"   # geverifieerd via nos.nl/feeds
    weight: 1

  - name: "NOS Algemeen"
    url: "https://feeds.nos.nl/nosnieuwsalgemeen"     # geverifieerd via nos.nl/feeds
    weight: 0

  - name: "Crimesite"
    url: "https://www.crimesite.nl/feed/"             # standaard WordPress-feed; crimesite.nl/rss-2/ bevestigt dat feeds bestaan
    weight: 3
    altijd_relevant: true   # alles van deze bron gaat door, ongeacht trefwoorden

  - name: "Rijksoverheid Rechtspraak"
    url: "https://feeds.rijksoverheid.nl/onderwerpen/rechtspraak-en-geschiloplossing/nieuws.rss"  # geverifieerd
    weight: 1

  # --- Media uit je journalistenlijst ---
  # Deze URL's volgen het gangbare patroon per uitgever, maar ik heb ze
  # NIET stuk voor stuk kunnen verifiëren. De Bronstatus onderaan de
  # digest toont na de eerste run direct welke werken. Werkt een feed
  # niet: zoek op de site zelf naar "RSS" en vervang de URL.
  # NB: NRC, Volkskrant, Telegraaf, AD en Parool hebben een betaalmuur;
  # de kop en samenvatting komen wel gewoon binnen via de feed.
  - name: "Het Parool"
    url: "https://www.parool.nl/rss.xml"
    weight: 2
  - name: "AD"
    url: "https://www.ad.nl/rss.xml"
    weight: 1
  - name: "De Telegraaf"
    url: "https://www.telegraaf.nl/rss"
    weight: 1
  - name: "de Volkskrant"
    url: "https://www.volkskrant.nl/voorpagina/rss.xml"
    weight: 1
  - name: "NRC"
    url: "https://www.nrc.nl/rss/"
    weight: 1
  - name: "NU.nl Binnenland"
    url: "https://www.nu.nl/rss/Binnenland"
    weight: 1
  - name: "Follow the Money"
    url: "https://www.ftm.nl/feed"
    weight: 2
  # Regionale titels met rechtbankverslaggeving (DPG-patroon):
  - name: "De Gelderlander"
    url: "https://www.gelderlander.nl/rss.xml"
    weight: 1
  - name: "Brabants Dagblad"
    url: "https://www.bd.nl/rss.xml"
    weight: 1
  - name: "Tubantia"
    url: "https://www.tubantia.nl/rss.xml"
    weight: 1
  - name: "Eindhovens Dagblad"
    url: "https://www.ed.nl/rss.xml"
    weight: 1
  - name: "BN DeStem"
    url: "https://www.bndestem.nl/rss.xml"
    weight: 1
  # De Limburger en Dagblad van het Noorden (Mediahuis): feedadres kon ik
  # niet met zekerheid vaststellen, zoek op de site naar "RSS" en vul in:
  # - name: "De Limburger"
  #   url: "PLAK-HIER-DE-FEED-URL"
  #   weight: 1
  # - name: "Dagblad van het Noorden"
  #   url: "PLAK-HIER-DE-FEED-URL"
  #   weight: 1
  # Vlinderscrime (Martin Kok werd in 2016 vermoord) en misdaadjournalist.nl:
  # ik kan niet bevestigen dat deze sites nog actief onderhouden worden.
  # Controleer eerst de site zelf voordat je hier een feed toevoegt.

  # --- Nog te verifiëren: vul de exacte feed-URL in ---
  # Rechtspraak.nl heeft nieuwsfeeds per rechtsgebied (strafrecht) en
  # configureerbare uitspraken-feeds. De pagina's zijn deels JavaScript,
  # dus de exacte URL kon ik niet automatisch uitlezen. Kopieer hem van:
  #   https://www.rechtspraak.nl (zoek op "RSS")
  #   https://uitspraken.rechtspraak.nl/rssinformatie
  # - name: "Rechtspraak strafrecht"
  #   url: "PLAK-HIER-DE-FEED-URL"
  #   weight: 2
  #
  # OM.nl: RSS-feed niet geverifieerd. Controleer op om.nl of er een
  # feed bestaat (vaak /rss bij rijksoverheid-sites) en vul in:
  # - name: "Openbaar Ministerie"
  #   url: "PLAK-HIER-DE-FEED-URL"
  #   weight: 2

# ------------------------------------------------------------
# BLUESKY
# Publieke accounts, geen inlog nodig. Handle zonder @.
# Vul hier de journalisten in die je volgt.
# ------------------------------------------------------------
bluesky:
  enabled: true
  max_posts_per_account: 20
  accounts: []
    # - handle: "voorbeeld.bsky.social"
    #   name: "Naam Journalist"
    #   weight: 5

# ------------------------------------------------------------
# SCORING
# Een item krijgt punten per laag. Alles onder de drempel valt af.
# Match in de titel telt dubbel ten opzichte van de samenvatting.
# ------------------------------------------------------------
scoring:
  drempel: 3

  # Kerntermen: sterke indicatoren (+3 in titel, +1.5 in samenvatting)
  kerntermen:
    - moord
    - liquidatie
    - doodslag
    - strafzaak
    - strafeis
    - veroordeeld
    - vrijgesproken
    - hoger beroep
    - rechtbank
    - gerechtshof
    - openbaar ministerie
    - drugshandel
    - cocaïne
    - witwassen
    - ondermijning
    - afpersing
    - aanslag
    - schietpartij
    - steekpartij
    - ontvoering
    - mocro
    - motorbende
    - vergismoord
    - kroongetuige
    - tbs

  # Contexttermen: zwakkere indicatoren (+2 in titel, +1 in samenvatting)
  contexttermen:
    - politie
    - justitie
    - verdachte
    - aangehouden
    - arrestatie
    - celstraf
    - onderzoek
    - recherche
    - officier van justitie
    - advocaat
    - vonnis
    - uitspraak
    - criminaliteit
    - detentie
    - gevangenis

  # Journalisten wier naam als auteur of in de tekst +5 oplevert.
  # Let op: de bonus telt ook als de naam in de artikeltekst staat.
  # Bij Peter R. de Vries en Martin Kok (beiden vermoord) betekent dat:
  # artikelen over hun zaken scoren mee. Meestal gewenst, wel goed om te weten.
  journalisten:
    - "Remco Andringa"
    - "Robbert Bas"        # controleer spelling: de NOS-journalist schrijft zich mogelijk "Robert Bas"
    - "Sander Dekker"      # naamgenoot van de oud-minister voor Rechtsbescherming, kan vals-positieven geven
    - "Bas Dingemanse"
    - "Camil Driessen"
    - "Jermain Ellenkamp"
    - "Gerda Frankenhuis"
    - "Henk van Gelder"
    - "Ewout Genemans"
    - "Martijn Haas"
    - "Marcel Haenen"
    - "John van den Heuvel"
    - "Bas van Hout"
    - "Marian Husken"
    - "Roel Janssen"
    - "Martin Kok"
    - "Cees Koring"
    - "Hendrik Jan Korterink"
    - "Wouter Laumans"
    - "René van der Lee"
    - "Gerlof Leistra"
    - "Harry Lensink"
    - "Jan Meeus"
    - "Bart Middelburg"
    - "Vico Olling"
    - "Joris Peters"
    - "Wim van de Pol"
    - "Hessel de Ree"
    - "Maarten Schoon"
    - "Kees van der Spek"
    - "Max Steenberghe"
    - "Alberto Stegeman"
    - "Henk Strootman"
    - "Wil Thijssen"
    - "Yelle Tieleman"
    - "Chiel Timmermans"
    - "Koen Voskuil"
    - "Peter R. de Vries"
    - "Paul Vugts"
    - "Joost van der Wegen"
    - "Mick van Wely"
    - "Thijs Zeeman"

  # Uitsluittermen: -10, effectief een blokkade
  uitsluittermen:
    - voetbal
    - eredivisie
    - filmrecensie
    - boekrecensie
    - televisieserie
    - netflix
    - horoscoop
    - true crime podcast

# ------------------------------------------------------------
# LLM-ZEEF (optioneel, laag 3)
# Vereist een ANTHROPIC_API_KEY als secret in de repo.
# Staat uit tot je hem aanzet. Zonder key draait alles gewoon
# door op basis van de trefwoordscore.
# ------------------------------------------------------------
llm:
  enabled: false
  model: "claude-haiku-4-5-20251001"
  criteria: >
    Relevant is: nieuws over concrete strafzaken, opsporingsonderzoeken,
    georganiseerde misdaad, rechtszittingen en vonnissen in strafzaken,
    ontwikkelingen bij politie/OM/rechtspraak die het strafrecht raken,
    en journalistiek over misdaadverslaggeving zelf (bronbescherming,
    bedreiging van journalisten). Niet relevant is: entertainment over
    misdaad (series, podcasts, boeken), buitenlands nieuws zonder
    Nederlandse link, herkauwde persberichten zonder nieuwe informatie,
    en civiele of bestuursrechtelijke zaken.

# ------------------------------------------------------------
# UITVOER
# ------------------------------------------------------------
output:
  titel: "Misdaad Monitor"
  max_items: 40
  archief_dagen: 30
  # Titels die voor meer dan dit deel overeenkomen gelden als dubbel
  dedup_gelijkenis: 0.85
