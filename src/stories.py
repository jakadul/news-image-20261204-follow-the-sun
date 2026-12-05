"""Friday 4 December 2026, east to west as the day moved round the world.

Every item happened, or was first reported, on Fri 4 Dec. Badges: OFFICIAL = the authority's own data or
ruling; CONFIRMED = two or more outlets; REPORTED = one outlet so far, a claim until others confirm it.
"""

DATE = "Friday 4 December 2026"
KICKER = "THE WORLD IN ONE DAY · EAST TO WEST, FOLLOWING THE SUN"
DEK = "US sheds 6,000 jobs · India hikes to 6% · Yoon's term cut to 23 years · Bolton gets 6 months · Papua riot toll hits 62"

NUMBERS = [
    ("−6,000", "US payrolls in November"),
    ("6.00%", "India repo rate, up 0.5 pt"),
    ("23 yrs", "Yoon's term, cut from 30"),
    ("6 mo", "Bolton's prison sentence"),
    ("62", "dead in Papua riots"),
    ("13", "mourned in Kyiv"),
]

# Lead panels, east to west.
LEAD = [
    dict(scene="court_kr", tag="30 → 23 YEARS", region="SOUTH KOREA · JUSTICE", lon=127.0, lat=37.6,
         head="Court trims ex-president Yoon's treason term",
         line="Seoul High Court upholds his conviction for sending drones over Pyongyang before his 2024 martial law.",
         why="His lawyers say they will go to the Supreme Court.",
         src="AFP · AL JAZEERA · SBS", badge="OFFICIAL"),
    dict(scene="bank_in", tag="REPO 6.00%", region="INDIA · ECONOMY", lon=72.9, lat=19.1,
         head="India's central bank raises rates by half a point",
         line="The RBI lifts its repo rate from 5.50% to 6.00% as inflation breaks its 6% ceiling.",
         why="Governor Malhotra rules out rate cuts for now.",
         src="RBI · BUSINESS STANDARD", badge="OFFICIAL"),
    dict(scene="payrolls", tag="−6,000 JOBS", region="UNITED STATES · ECONOMY", lon=-77.0, lat=38.9,
         head="US employers cut 6,000 jobs in November",
         line="Friday's 8:30 am report missed forecasts of a gain; the jobless rate dips to 4.0%.",
         why="The Fed sets interest rates on 9 December.",
         src="BLS · CNBC", badge="OFFICIAL"),
]

PANELS = [
    dict(scene="heat", tag="40°C+", region="AUSTRALIA · WEATHER", lon=151.2, lat=-33.9,
         head="Heatwave grips Sydney",
         line="Western suburbs pass 40°C; total fire bans.",
         src="BOM · AFP", badge="CONFIRMED"),
    dict(scene="riot", tag="62 DEAD", region="INDONESIA · UNREST", lon=140.7, lat=-2.5,
         head="Papua riot toll rises to 62",
         line="Police count 69 hurt in Jayapura and Paniai.",
         src="AL JAZEERA · POLICE", badge="CONFIRMED"),
    dict(scene="witness", tag="ON THE STAND", region="PHILIPPINES · POLITICS", lon=121.0, lat=14.6,
         head="VP Sara Duterte testifies at her trial",
         line="Defends her assets in the Senate court; 2,000 police outside.",
         src="REUTERS · GMA", badge="CONFIRMED"),
    dict(scene="rally", tag="DAY OF RAGE", region="LEBANON · PROTEST", lon=35.5, lat=33.9,
         head="Hezbollah backers declare a 'day of rage'",
         line="After 3 days of Beirut clashes over 13 charged over explosives.",
         src="AL JAZEERA · DN", badge="CONFIRMED"),
    dict(scene="storm", tag="DISASTER ZONES", region="GAZA · HUMANITARIAN", lon=34.4, lat=31.4,
         head="Storms flood Gaza tent camps",
         line="UN chief urges Israel and Hamas to clear aid routes.",
         src="AL JAZEERA · UN", badge="CONFIRMED"),
    dict(scene="hunger", tag="19M HUNGRY", region="SUDAN · HUNGER", lon=32.5, lat=15.6,
         head="UN chief pleads for Sudan aid",
         line="Acute hunger hits 19m; a $2.8bn gap in funding.",
         src="UN · ALLAFRICA", badge="OFFICIAL"),
    dict(scene="mourn", tag="DAY OF MOURNING", region="UKRAINE · WAR", lon=30.5, lat=50.4,
         head="Kyiv mourns 13 killed in strikes",
         line="Flags lowered, events banned after Russian attacks on 2–3 Dec.",
         src="KYIV CITY · LB.UA", badge="CONFIRMED"),
    dict(scene="empty_chair", tag="NO CHAIR", region="EUROPE · DIPLOMACY", lon=8.95, lat=46.0,
         head="OSCE ends with no leader for 2027",
         line="Lugano talks split over Ukraine; Swiss warn of paralysis.",
         src="KYIV POST · OSCE", badge="CONFIRMED"),
    dict(scene="rift", tag="MILEI vs LULA", region="SOUTH AMERICA · TRADE", lon=-56.2, lat=-34.9,
         head="Mercosur summit ends in a rift",
         line="Milei takes the chair; Lula says Brazil will deal alone.",
         src="BA TIMES · INFOBAE", badge="CONFIRMED"),
    dict(scene="sentence", tag="6 MONTHS", region="UNITED STATES · JUSTICE", lon=-76.9, lat=39.6,
         head="Bolton jailed over classified notes",
         line="Ex-security adviser also fined $2.25m; US sought 5 years.",
         src="NPR · CNBC", badge="OFFICIAL"),
]

# (place, item, source, field). The field is not printed; it is counted for the masthead.
ALSO = [
    ("KAMCHATKA", "Volcano ash 10 km high", "TIMES NOW", "volcano"),
    ("MARKETS", "Kospi −5%, Nikkei −2.7%", "WSJ", "markets"),
    ("HONG KONG", "Life terms in model murder", "AFP", "crime"),
    ("MYANMAR", "Monks march on ICJ ruling", "AJ", "religion"),
    ("UZBEKISTAN", "Leader's daughter heads party", "RFI", "politics"),
    ("IRAQ", "Thousands rally for Sadr reforms", "AJ", "protest"),
    ("ISRAEL", "Eisenkot eyes a coalition", "AJ", "elections"),
    ("GAZA", "US plans a 500-troop foreign force", "DN", "military"),
    ("GAZA", "Hospitals: 5–6 days of care left", "DN", "health"),
    ("ETHIOPIA", "MPs back Abiy presidency", "ALLAFRICA", "constitution"),
    ("SUDAN", "UAE quits peace Quad", "ALLAFRICA", "diplomacy"),
    ("DR CONGO", "Talks ease Uganda row", "ALLAFRICA", "diplomacy"),
    ("BOTSWANA", "41 elephants found dead", "ALLAFRICA", "wildlife"),
    ("CAPE TOWN", "Fire razes ~100 homes", "ALLAFRICA", "disaster"),
    ("GHANA", "Summit on aid self-reliance", "ALLAFRICA", "development"),
    ("GAMBIA", "Barrow eyes 3rd term in vote", "RIO TIMES", "elections"),
    ("UKRAINE", "Hourly power cuts", "UKRENERGO", "energy"),
    ("RUSSIA", "UK, French envoys summoned", "AA", "diplomacy"),
    ("AUSTRIA", "Draft to rise to 9 months", "REUTERS", "defence"),
    ("FRANCE", "Climate author Malm detained", "DN", "free speech"),
    ("CUBA", "Leaflet plane over Havana", "AP", "security"),
    ("EL SALVADOR", "564 gang suspects on trial", "AJ", "crime"),
    ("MEXICO", "Nayarit: 31 cars burned", "RIO TIMES", "unrest"),
    ("WALL ST", "Nasdaq 100 −2.6%", "BLOOMBERG", "markets"),
    ("US", "ICE held 800+ pregnant women", "GUARDIAN", "immigration"),
    ("US", "Judge: Kennedy Center can close", "AJ", "culture"),
    ("US", "Trump hedges on Epstein bill", "AJ", "politics"),
    ("US", "Trump addresses Reagan forum", "ABC7", "politics"),
    ("CHESS", "Sindarov leads Gukesh 5½–3½", "FIDE", "chess"),
    ("CRICKET", "Pretorius, 20: tons in all formats", "AFP", "cricket"),
    ("F1", "Abu Dhabi finale weekend opens", "F1", "motorsport"),
]

# Friday by the clock, in UTC. Only fixed, published release times.
TIMELINE = [
    ("04:30", "RBI hikes to 6.00% (10:00 IST)"),
    ("13:30", "US jobs: −6,000 (8:30 ET)"),
    ("21:00", "Wall St close: Nasdaq 100 −2.6%"),
]

NOT_TODAY = ("Buffett's death (Tue 1) · Huang's Congress grilling (Thu 3) · Sarov lab blast (Thu 3) · Keystone XL revived (Thu 3) · "
             "Hormuz tanker mine (Thu 3)")
