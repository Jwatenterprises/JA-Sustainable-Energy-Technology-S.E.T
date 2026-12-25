"""Build setjamaica.com (design system v2, 2026-10-05).
Pages live in _build/pages/*.html as body fragments with a header comment:
  <!-- title: ... | description: ... | path: shop/index.html | nav: shop -->
Placeholders inside pages:
  {{up}}  {{email}}  {{wa:prefilled text}}  {{reserve_form}}  {{products:<line>}}  {{address}}
Catalog data: _build/products.json (prices/status/payment links). A product page
(shop/<slug>.html) is generated only for products that have real photos.
Run: python _build/build.py   (writes the .html files at the repo root)
Jekyll ignores _build/, so the sources are never published.
"""
import re, json, html, pathlib, datetime
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "_build" / "pages"
PRODUCTS = json.loads((ROOT / "_build" / "products.json").read_text(encoding="utf-8"))["products"]
SITE = "https://setjamaica.com"
WA_NUMBER = "18574459407"   # Wayne's WhatsApp, temporary (2026-10-05); swap for the JA business line later
EMAIL = "info@setjamaica.com"
ADDRESS = "11 Hill View Avenue, Kingston 10, Jamaica"
SOCIALS = [("Facebook", "https://www.facebook.com/setjamaica876"),   # Page created 2026-10-16 (id 61595609425070)
           ("YouTube", "https://www.youtube.com/@S.E.T.JAMAICA"),
           ("TikTok", "https://www.tiktok.com/@setjamaica876")]   # Business account, created 2026-10-17
FORM_ENDPOINT = "https://formsubmit.co/ajax/1aa6a339d1afc580d4f6abe8fc176a5c"   # FormSubmit alias for info@setjamaica.com (activated 2026-10-05)
YEAR = datetime.date.today().year
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800"
         "&family=Plus+Jakarta+Sans:wght@400;600;700&family=IBM+Plex+Mono:wght@500;600&display=swap")

from urllib.parse import quote_plus as _qp
def EBAY(q):
    return ("https://www.ebay.com/sch/i.html?_nkw=" + _qp(q) + "&mkcid=1&mkrid=711-53200-19255-0&siteid=0"
            "&campid=5339209381&customid=setja-shop&toolid=10001&mkevt=1")

NAV = [("shopship", "Shop & Ship", "shop-and-ship.html"), ("shop", "50Hz picks", "shop/"),
       ("sizing", "What size do I need?", "guides/sizing.html"), ("hurricane", "Hurricane ready", "guides/hurricane-prep.html"),
       ("ebikes", "E-bikes &amp; scooters", "shop/#ebikes"), ("diaspora", "Send power home", "diaspora.html"), ("guides", "Guides", "guides/")]
# Shop & Ship model (2026-10-15): S.E.T. recommends 50Hz-checked US models (no 'verified' badges since 2026-10-27, per Mooncool ticket 175302 lesson) and earns an affiliate commission;
# the buyer purchases from the US store and ships it home with Dennis Shipping as a personal import.
# Prices are what the brand store showed on PICKS_CHECKED; the button always opens today's price.
PICKS_CHECKED = "Oct 28, 2026"
AWIN = "https://www.awin1.com/cread.php?awinaffid=2881111&awinmid="
RENOGY = "https://renogy.sjv.io/c/6782322/1182656/14864?u=https%3A%2F%2Fwww.renogy.com%2Fproducts%2F"   # Impact, approved
VENTALLION = "https://ventallioncom.pxf.io/c/7998062/3869060/51724?partnerpropertyid=9036719&u=https%3A%2F%2Fventallion.com%2Fproducts%2F"   # Impact acct 7998062, approved 10/19
PICKS = [
    # 2026-12-14: DELTA 2 Max sold out on us.ecoflow.com -> replaced by DELTA 3 Max (Wayne OK). Old card kept for restore:
    # {"name": "EcoFlow DELTA 2 Max", "kicker": "Sold out on EcoFlow (Dec 14)",  # 2026-12-14: was "Best for a whole-home outage"; all variants sold out on us.ecoflow.com (Firefox .js check). Restore when back.
    # "img": "images/picks/ecoflow-delta-2-max.webp",
    # "specs": ["2,048 Wh", "2,400 W", "LiFePO4", "50/60Hz in & out"],
    # "runs": "Fridge, 2 fans, TV and Wi-Fi (about 300 W) for roughly 6 hours. Add up to 2 Extra Batteries for 6,144 Wh.", "price": "US$1,049", "checked": "Dec 14, 2026", "store": "EcoFlow US store",
    # "url": AWIN + "59181&ued=https%3A%2F%2Fus.ecoflow.com%2Fproducts%2Fdelta-2-max-portable-power-station&clickref=setja-picks"},
    {"name": "EcoFlow DELTA 3 Max", "kicker": "Best for a whole-home outage", "img": "images/picks/ecoflow-delta-3-max.webp",
     "specs": ["2,048 Wh", "2,400 W", "LiFePO4", "50/60Hz switchable"],
     "runs": "Fridge, 2 fans, TV and Wi-Fi (about 300 W) for roughly 6 hours. Set it to 50Hz once: with AC on, hold the AC button for 10 seconds.", "price": "US$899", "checked": "Dec 14, 2026", "store": "EcoFlow US store",
     "url": AWIN + "59181&ued=https%3A%2F%2Fus.ecoflow.com%2Fproducts%2Fecoflow-delta-3-max-portable-power-station-2048wh&clickref=setja-picks"},
    {"name": "BLUETTI AC180", "kicker": "Best value", "img": "images/picks/bluetti-ac180.webp",
     "specs": ["1,152 Wh", "1,800 W", "LiFePO4", "50/60Hz switchable"],
     "runs": "Fans, LED lights and Wi-Fi (about 150 W) for roughly 6 hours. Set it to 50Hz once (2-button switch).", "price": "US$499", "checked": "Dec 6, 2026", "store": "BLUETTI US store",
     "url": AWIN + "59271&ued=https%3A%2F%2Fwww.bluettipower.com%2Fproducts%2Fac180&clickref=setja-picks"},
    {"name": "BLUETTI Elite 200 V2", "kicker": "Most power for the price", "img": "images/picks/bluetti-elite-200-v2.webp", "checked": "Dec 6, 2026",
     "specs": ["2,073 Wh", "2,600 W", "LiFePO4", "50/60Hz in & out"],
     "runs": "Fridge, 2 fans, TV and Wi-Fi (about 300 W) for roughly 6 hours, with 2,600 W for a microwave or kettle. Not expandable. Set it to 50Hz once in the settings (P01).",
     "price": "US$949", "store": "BLUETTI US store",
     "url": AWIN + "59271&ued=https%3A%2F%2Fwww.bluettipower.com%2Fproducts%2Felite-200-v2-portable-power-station&clickref=setja-picks"},
    {"name": "EcoFlow DELTA 2", "kicker": "Mid-size backup", "img": "images/picks/ecoflow-delta-2.webp",
     "specs": ["1,024 Wh", "1,800 W", "LiFePO4", "50/60Hz in & out"],
     "runs": "Fridge and a fan (about 150 W) for roughly 5 hours. No longer on EcoFlow's US store, so compare sellers on eBay.", "price": "Varies", "store": "eBay",
     "url": EBAY("EcoFlow DELTA 2 portable power station")},
    {"name": "BLUETTI 200W Solar Panel", "kicker": "Recharge from the sun", "img": "images/picks/bluetti-200w-solar-panel.webp",
     "specs": ["200 W", "Folding", "DC: no 50Hz issue"],
     "runs": "Recharges a power station when the grid is down for days.", "price": "US$399", "checked": "Dec 14, 2026", "store": "BLUETTI US store",
     "url": AWIN + "59271&ued=https%3A%2F%2Fwww.bluettipower.com%2Fproducts%2F200w-portable-solar-panel&clickref=setja-picks"},
]
# Solar lifestyle picks (2026-10-16): DC/USB gear (or a universal 100-240V 50/60Hz adapter), so the 50Hz rule doesn't apply.
# Brand-store items only, official images from the brand's own store; Amazon items wait for an approved image source.
LIFESTYLE_CHECKED = "Oct 28, 2026"
LIFESTYLE = [
    {"name": "EcoFlow GLACIER Classic 35L", "group": "camp", "kicker": "Solar fridge-freezer", "img": "images/picks/ecoflow-glacier-classic-35l.webp",
     "specs": ["35 L", "12V / solar / AC", "Fridge or freezer"],
     "runs": "Keeps food cold through outages and beach days. Its AC adapter is rated 100–240V 50/60Hz; add the plug-in battery for about 43 hours off-grid.",
     "price": "US$499", "checked": "Dec 6, 2026", "store": "EcoFlow US store",
     "url": AWIN + "59181&ued=https%3A%2F%2Fus.ecoflow.com%2Fproducts%2Fecoflow-glacier-classic-portable-fridge-freezer%3Fvariant%3D42093688913993&clickref=setja-lifestyle"},
    {"name": "EcoFlow TRAIL 300 DC + 45W solar panel", "group": "camp", "kicker": "Fans, lights & phones", "img": "images/picks/ecoflow-trail-300-dc-45w-solar.webp",
     "specs": ["288 Wh", "USB-C / DC only", "45 W panel"],
     "runs": "A pure-DC kit for USB fans, LED lights, Wi-Fi and phones. No AC outlet, so no 50Hz question.",
     "price": "US$219", "checked": "Dec 6, 2026", "store": "EcoFlow US store",
     "url": AWIN + "59181&ued=https%3A%2F%2Fus.ecoflow.com%2Fproducts%2Ftrail-series%3Fvariant%3D54590654808137&clickref=setja-lifestyle"},
    # 2026-11-27: ALLPOWERS PB100 + SP001 kit card removed (sold out on iallpowers.com). Restore when back in stock.
#     {"name": "ALLPOWERS PB100 + 21W solar charger", "group": "home", "kicker": "Phone charging off the sun", "img": "images/picks/allpowers-pb100-sp001.webp",
#      "specs": ["24,000 mAh", "100 W USB-C", "21 W solar"],
#      "runs": "Charge the power bank on the verandah by day, charge phones all night. Good for school bags and hurricane kits.",
#      "price": "US$50", "store": "ALLPOWERS US store",
#      "url": AWIN + "40342&ued=https%3A%2F%2Fiallpowers.com%2Fproducts%2Fallpowers-pb100-portable-power-bank-100w-24000mah%3Fvariant%3D44884576600217&clickref=setja-lifestyle"},
    {"name": "ALLPOWERS SP001 21W solar charger", "group": "camp", "kicker": "Solar phone charger", "img": "images/picks/allpowers-sp001-21w.webp",
     "specs": ["21 W", "5 V USB", "Folds flat"],
     "runs": "Charges phones and power banks straight from the sun. Fits in a backpack.",
     "price": "US$39", "store": "ALLPOWERS US store",
     "url": AWIN + "40342&ued=https%3A%2F%2Fiallpowers.com%2Fproducts%2Fallpowers-sp001-5v-21w-portable-foldable-solar-panel%3Fvariant%3D45058752217241&clickref=setja-lifestyle"},
    # 2026-12-01: EcoFlow RAPID 25000 card removed (SOLD OUT on us.ecoflow.com, Firefox check 12/1). Restore when back in stock.
#   {"name": "EcoFlow RAPID Power Bank 25,000mAh", "group": "home", "kicker": "Work through outages", "img": "images/picks/ecoflow-rapid-25000.webp",
#    "specs": ["25,000 mAh", "170 W", "3 devices"],
#    "runs": "Charges a laptop about twice or a phone 4–5 times. Recharges to 50% in about 20 minutes.",
#    "price": "US$85.99", "store": "EcoFlow US store",
#    "url": AWIN + "59181&ued=https%3A%2F%2Fus.ecoflow.com%2Fproducts%2Fecoflow-rapid-power-bank-25000mah-170w%3Fvariant%3D54593882128457&clickref=setja-lifestyle"},
    {"name": "BLUETTI X20 laptop power bank", "group": "home", "kicker": "Laptop & Wi-Fi backup", "img": "images/picks/bluetti-x20.webp",
     "specs": ["153.6 Wh", "288 W", "USB-C"],
     "runs": "Keeps a laptop and router going through a long outage. Fits in a backpack.",
     "price": "US$119", "checked": "Dec 6, 2026", "store": "BLUETTI US store",
     "url": AWIN + "59271&ued=https%3A%2F%2Fwww.bluettipower.com%2Fproducts%2Fx20-portable-power-bank%3Fvariant%3D46173734699227&clickref=setja-lifestyle"},
    {"name": "EcoFlow 28W Ultra-Light Solar Panel", "group": "camp", "kicker": "Pocket solar charger", "img": "images/picks/ecoflow-28w-solar-panel.webp",
     "specs": ["28 W", "USB direct charging", "IP68, 1.3 lb"], "checked": "Dec 6, 2026",
     "runs": "Charges phones and power banks straight from the sun, no grid needed. Tablet-sized and waterproof, for the yard, the beach or a blackout.",
     "price": "US$99", "store": "EcoFlow US store",
     "url": AWIN + "59181&ued=https%3A%2F%2Fus.ecoflow.com%2Fproducts%2Fecoflow-28w-ultra-light-solar-panel&clickref=setja-lifestyle"},
    # 2026-12-01: Dr.Prepare work light card removed (SOLD OUT on renogy.com, Firefox check 12/1). Restore when back in stock.
#   {"name": "Dr.Prepare 700-Lumen Rechargeable LED Work Light", "group": "farm", "kicker": "Barn & night-chore light", "img": "images/picks/renogy-led-work-light.webp",
#    "specs": ["700 lumens", "USB rechargeable", "Magnetic base"], "checked": "Oct 28, 2026",
#    "runs": "For feeding and checks after dark in the pen, barn or packing shed. Charges from any USB port or power bank, folds, hangs or sticks to metal, and lasts up to 20 hours on low.",
#    "price": "US$16.99", "store": "Renogy US store",
#    "url": RENOGY + "dr-prepare-700-lumens-3200mah-foldable-rechargeable-led-work-light&subId1=setja-lifestyle"},
    {"name": "Renogy 276Wh Power Bank", "group": "farm", "kicker": "Power out in the field", "img": "images/picks/renogy-276wh-power-bank.webp",
     "specs": ["276 Wh", "USB-C fast charge", "12V car port"], "checked": "Dec 6, 2026",
     "runs": "Charges phones, radios and a laptop for days away from JPS, and its 12V car port runs small 12V gear. At home it can also run most CPAP machines with a CPAP adapter (sold separately).",
     "price": "US$149.99", "checked": "Nov 26, 2026", "store": "Renogy US store",
     "url": RENOGY + "2025-renogy-upgraded-76-800mah-276wh-power-bank&subId1=setja-lifestyle"},
    {"name": "Ventallion 42-Inch Solar Ceiling Fan with Light", "group": "home", "kicker": "Solar ceiling fan", "img": "images/picks/ventallion-42in-solar-ceiling-fan.webp",
     "specs": ["Solar + USB-C charging", "LiFePO4 battery", "3-colour LED light"], "checked": "Dec 6, 2026",
     "runs": "Runs off its own solar panel, no wiring to JPS. About 10 hours on high or up to 60 on low after a full charge. For the verandah, gazebo or shop front.",
     "price": "US$319", "store": "Ventallion US store",
     "url": VENTALLION + "42-inch-solar-ceiling-fan-with-light-and-battery&subId1=setja-lifestyle"},
    {"name": "Ventallion 52-Inch Solar Ceiling Fan with Light", "group": "home", "kicker": "Big solar ceiling fan", "img": "images/picks/ventallion-52in-solar-ceiling-fan.webp",
     "specs": ["Solar + USB-C charging", "12,000mAh LiFePO4", "3-colour LED light"], "checked": "Dec 6, 2026",
     "runs": "A larger panel and battery than the 42-inch. About 13 hours on high or up to 50 on low, so it keeps going through a long outage.",
     "price": "US$349", "store": "Ventallion US store",
     "url": VENTALLION + "52-inch-solar-ceiling-fan-with-light-and-battery&subId1=setja-lifestyle"},
    # 2026-11-01 (Wayne: Lifestyle split into home / farmers / campers): Renogy Impact (approved). All DC/USB.
    {"name": "Renogy 200W 12V Solar Starter Kit", "group": "farm", "rank": 1, "kicker": "Solar for the farm shed", "img": "images/picks/renogy-200w-starter-kit.webp",
     "specs": ["2 x 100 W panels", "30A PWM charge controller", "About 500 Wh a day", "Expands to 400 W"], "checked": "Dec 6, 2026",
     "runs": "Charges a 12V battery (not included) to run DC water pumps, LED lights or an electric-fence energizer at the pen or field, with no JPS line. Brackets and cables are in the box. Pair it with the 12V LiFePO4 battery under Home batteries.",
     "price": "US$229.99", "store": "Renogy US store",
     "url": RENOGY + "200-watt-12-volt-solar-starter-kit&subId1=setja-lifestyle"},
    {"name": "Renogy 10W Solar Battery Trickle Charger", "group": "farm", "rank": 2, "kicker": "Keep farm batteries charged", "img": "images/picks/renogy-10w-trickle-charger.webp",
     "specs": ["10 W", "12V batteries", "Clips, ring terminals or 12V plug"], "checked": "Dec 6, 2026",
     "runs": "Keeps a tractor, truck, boat or electric-fence battery topped up from the sun, so it isn't flat when you need it. Disconnect it before you start the engine.",
     "price": "US$39.99", "store": "Renogy US store",
     "url": RENOGY + "10w-solar-battery-trickle-charger-maintainer&subId1=setja-lifestyle"},
    # 2026-11-01 Wayne: add solar fan hat to farmers. No approved brand sells one (EcoFlow Power Hat = solar
    # charging hat, NO fan) -> generic eBay EPN search, text-only, no static price (same rule as inverters).
    {"name": "Solar Fan Hat", "group": "farm", "rank": 3, "kicker": "Shade + a breeze in the field",
     "specs": ["Solar panel powers a brim fan", "Pick one with USB backup", "Wide brim for sun"],
     "runs": "A wide-brim hat with a small fan in the brim, run by a solar panel on top. Good for long hours in the field, at the market stall or on the farm road. It's a light breeze, not air conditioning; choose one with a USB-rechargeable battery so it keeps blowing under cloud.",
     "store": "eBay", "url": EBAY("solar fan hat")},
    # 2026-11-01 Wayne: add the solar panel hat that charges phones. EcoFlow Awin 59181 (approved); us.ecoflow.com, Nov 1:
    # M-L US$99, L-XL US$129, in stock. Official image. Solar charging only, no fan.
    {"name": "EcoFlow Power Hat", "group": "farm", "rank": 4, "kicker": "Charge your phone from your hat", "img": "images/picks/ecoflow-power-hat.webp",
     "specs": ["Solar panel brim", "USB-A + USB-C out", "UPF 50+", "IP65 waterproof"], "checked": "Dec 6, 2026",
     "runs": "A wide-brim sun hat with solar panels built in. Plug your phone into its USB-C or USB-A port and it charges while you work the field or walk the farm. Two sizes: M-L (56-58 cm) and L-XL (59-61 cm). It has no fan; for a breeze, see the Solar Fan Hat.",
     "price": "From US$99", "store": "EcoFlow US store",
     "url": AWIN + "59181&ued=https%3A%2F%2Fus.ecoflow.com%2Fproducts%2Fsolar-power-hat&clickref=setja-lifestyle"},
    # 2026-11-26: Dr.Prepare camping shower card removed (Renogy product page 404). Old card kept below for reference.
    #     {"name": "Dr.Prepare Rechargeable Camping Shower Pump", "group": "camp", "kicker": "Beach & river days", "img": "images/picks/dr-prepare-camping-shower-pump.webp",
    #      "specs": ["8,000 mAh pump", "Up to 180 min on low", "USB rechargeable", "5 flow settings"], "checked": "Nov 1, 2026",
    #      "runs": "Drop the pump in a bucket of water and you have a shower: rinse off sand after the beach, wash up at camp, or bathe during a water lock-off. Recharges from a power bank or solar charger.",
    #      "price": "US$29.99", "store": "Renogy US store",
    #      "url": RENOGY + "dr-prepare-5-gallons-20l-camping-shower-with-water-pump&subId1=setja-lifestyle"},
]
# E-bikes & trikes: the Mooncool shop grid was removed 2026-10-27 at Mooncool's request (ticket 175302:
# no dedicated product showcase, official images, exact prices or "verified" badges). E-bikes are covered
# editorially in guides/ebike-vs-taxi-jamaica.html with plain-text Awin links only.
# E-scooters (2026-10-22, Wayne approved): Amazon links while Segway (Awin 93539) and NIU (Awin 96629) are pending.
# Chargers rated 100-240V 50-60Hz per maker manuals (Segway E3/Max G2 manuals; NIU KQi300 manual, AU edition).
# 2026-10-27: Amazon prices, Segway/NIU photos and 50Hz badges removed (Amazon no-static-price rule; brands not yet approved on Awin).
# Amazon price + seller checked Oct 22 (sold by Amazon.com / NIU Tech). Research: research/e-scooters-jamaica-2026-10-22.md
ESCOOTERS_CHECKED = "Oct 22, 2026"
# 2026-10-28: Amazon Associates closed -> eBay Partner Network search links (campid 5339209381).
HELMET_URL = EBAY("ILM E3-10L helmet lights")   # ILM E3-10L, CPSC-certified, front/rear LED lights, US$58.49 on Oct 22
ESCOOTERS = [
    {"name": "Segway Ninebot E3 Pro", "kicker": "Best value",
     "specs": ["Charger 100–240V 50–60Hz (maker manual)", "368 Wh", "34 mi range", "18% hills", "10\" tubeless, IPX5"],
     "runs": "Lightest pick at 40 lb, with front and rear suspension. Best for trips up to about 8 km each way on moderate hills. About J$22 to fully charge on JPS.", "store": "eBay", "url": EBAY("Segway Ninebot E3 Pro")},
    {"name": "Segway Ninebot MAX G2", "kicker": "Best all-round",
     "specs": ["Charger 100–240V 50–60Hz (maker manual)", "551 Wh", "43 mi range", "22% hills", "10\" self-sealing, IPX5"],
     "runs": "Hydraulic front suspension and traction control for mixed roads and wet days. About J$32 to fully charge on JPS, or 2.7 charges from a 2 kWh station like the EcoFlow DELTA 3 Max.", "store": "eBay", "url": EBAY("Segway Ninebot MAX G2")},
    {"name": "NIU KQi 300P", "kicker": "Best for rough roads",
     "specs": ["Charger 100–240V 50–60Hz (maker manual)", "487 Wh", "30 mi range", "20% hills", "10.5 x 2.5\" tubeless, IP55"],
     "runs": "Extra-wide tyres and hydraulic suspension for patchy roads. About J$29 to fully charge on JPS, or about 3 charges from a DELTA 3 Max or BLUETTI Elite 200 V2.", "store": "eBay", "url": EBAY("NIU KQi 300P")},
    {"name": "NIU KQi 300X", "kicker": "Best for hills",
     "specs": ["Charger 100–240V 50–60Hz (maker manual)", "608 Wh", "37 mi range", "25% hills", "10.5\" self-healing, IP55"],
     "runs": "Biggest battery here for hilly routes, with hydraulic suspension and turn signals. About J$36 to fully charge on JPS.", "store": "eBay", "url": EBAY("NIU KQi 300X")},
]
# E-bikes (2026-10-31, Wayne approved listing now; 50Hz follow-up later). Heybike replied in writing 10/28:
# Mars 3.0 / Ranger 3.0 Pro chargers 100-240V (no Hz stated; Heybike's charger page says 50-60Hz).
# 2026-11-02 Wayne approved showing 50-60Hz (Heybike charger page); no further Heybike follow-up.
# images + prices allowed with branding and a "not an authorized Heybike dealer" line. Heybike Awin 36464 is PENDING -> direct
# heybike.com links until approved, then swap. Heybike warranty excludes use outside the US.
# NIU BQi-C3 Pro: NIU support (10/28) says charger 100-240V AC; NIU's own store charger listing says
# "100-240V ~ 2.0A MAX 50-60 Hz". NIU gave no answer on images/prices -> text-only + eBay, like the NIU scooters.
# Specs/prices from heybike.com product pages and shop.niu.com, Oct 31 2026. Charge cost uses ~J$0.059/Wh (same basis as e-scooters).
EBIKES_CHECKED = "Oct 31, 2026"
EBIKES = [
    {"name": "Heybike Mars 3.0", "kicker": "Folding fat-tyre, full suspension", "img": "images/picks/heybike-mars-3-0.webp",
     "specs": ["Charger 100–240V, 50–60Hz (Heybike)", "624 Wh · up to 65 mi", "750W (1,400W peak) · 95 Nm", "20 x 4\" fat tyres", "UL 2271 + UL 2849"],
     "runs": "Full suspension and fat tyres soak up rough roads, and it folds to fit a car boot. About J$37 to fully charge on JPS.",
     "price": "US$999", "checked": "Dec 6, 2026", "store": "Heybike US store", "url": "https://www.heybike.com/products/mars-3-0"},
    {"name": "Heybike Ranger 3.0 Pro", "kicker": "Step-through, longest range", "img": "images/picks/heybike-ranger-3-0-pro.webp",
     "specs": ["Charger 100–240V, 50–60Hz (Heybike)", "720 Wh · up to 90 mi", "750W · hydraulic disc brakes", "Step-through, folding", "UL 2849"],
     "runs": "Low step-through frame that's easy to get on, with the most range of the three for longer daily trips. About J$43 to fully charge on JPS.",
     "price": "US$1,399", "checked": "Dec 6, 2026", "store": "Heybike US store", "url": "https://www.heybike.com/products/ranger-3-0-pro"},
    {"name": "NIU BQi-C3 Pro", "kicker": "Commuter, twin batteries",
     "specs": ["Charger 100–240V, 50–60Hz (NIU store listing)", "2 x 480 Wh swappable · up to 90 mi", "750W max · 20 mph", "Gates belt drive", "Kevlar-lined tyres"],
     "runs": "Two swappable batteries, so you can charge one indoors while you ride on the other. Belt drive means no chain to oil. About J$57 to charge both on JPS.",
     "store": "eBay", "url": EBAY("NIU BQi-C3 Pro")},
]
# Home batteries (2026-10-28, Wayne: "find home hybrid batteries"): Vatrer approved on Awin 119703 on 10/28
# (validDomains vatrerpower.com, US). DC LiFePO4, so no 50Hz issue on the battery itself. Prices from
# vatrerpower.com products feed, Oct 28 2026. Research: research/edirt-escooter-home-battery-2026-10-28.md
HOME_BATTERIES_CHECKED = "Oct 28, 2026"
VATRER = AWIN + "119703&clickref=setja-batteries&ued=https%3A%2F%2Fwww.vatrerpower.com%2Fproducts%2F"
HOME_BATTERIES = [
    {"name": "Vatrer 48V 100Ah Wall-Mounted LiFePO4 Battery", "kicker": "Wall battery for a hybrid system", "img": "images/picks/vatrer-48v-100ah-wall-battery.webp",
     "specs": ["51.2V 100Ah · 5.12 kWh", "LiFePO4, 6,000+ cycles", "CAN / RS485 to the inverter", "Up to 30 in parallel"],
     "runs": "Stores 5.12 kWh for a 48V hybrid solar system and hangs on the wall. About 50 kg, so it ships as one heavy box.",
     "price": "US$899.99", "checked": "Dec 25, 2026", "store": "Vatrer US store",
     "url": VATRER + "51-2v-100ah-wall-mounted-lifepo4-lithium-battery-powerwall-solution-home-energy-backup"},
    {"name": "Vatrer 48V 100Ah Server Rack Battery (Bluetooth)", "kicker": "Rack battery, easy to stack", "img": "images/picks/vatrer-48v-100ah-server-rack.webp",
     "specs": ["51.2V 100Ah · 5.12 kWh", "LiFePO4, 5,000+ cycles", "Bluetooth app", "Expands to 51.2 kWh"],
     "runs": "Rack format for an installer who stacks batteries in a cabinet. Start with one and add more as your load grows. About 51 kg.",
     "price": "US$929.99", "checked": "Dec 25, 2026", "store": "Vatrer US store",
     "url": VATRER + "vatrer-51-2v-100ah-lifepo4-lithium-solar-battery-built-in-100a-bms-max-5120w-load-power"},
    {"name": "Vatrer 12V 100Ah Group 24 LiFePO4 Battery (Bluetooth)", "kicker": "Small inverter or DIY solar", "img": "images/picks/vatrer-12v-100ah-group-24.webp",
     "specs": ["12.8V 100Ah · 1.28 kWh", "LiFePO4", "150A smart BMS", "Up to 4S4P (20.48 kWh)"],
     "runs": "For a small 12V inverter, a DIY solar kit, or swapping out a lead-acid battery. Bluetooth shows the charge level on your phone.",
     "price": "US$246.99", "checked": "Dec 6, 2026", "store": "Vatrer US store",
     "url": VATRER + "vatrer-12v-100ah-group-24-lithium-battery"},
]
# Hybrid inverters (2026-10-28): JPS supplies 110V/220V at 50Hz, so a US 120/240V inverter qualifies only if its
# maker's datasheet says the output can be set to 50Hz. EG4 12000XP spec sheet v1.2: "OUTPUT FREQUENCY 60 Hz (Default)
# | 50 Hz (Configurable)". EG4 6000XP data sheet: "OUTPUT FREQUENCY 50/60Hz". Growatt SPF 4000T-12000T DVM datasheet:
# "Output Frequency 50Hz/60Hz", output "104-110-115-120/208-220-230-240VAC (optional)". No approved programme yet ->
# eBay search, text-only, no static price. Rejected: Vatrer 5000W (product page states no frequency), Victron
# MultiPlus-II 120V (60Hz), Sol-Ark 15K (no frequency on the datasheets we found).
INVERTERS_CHECKED = "Oct 28, 2026"
INVERTERS = [
    {"name": "Renogy 3500W 48V Solar Inverter Charger", "kicker": "Inverter + solar charger in one", "img": "images/picks/renogy-3500w-48v-inverter-charger.webp",
     "specs": ["50/60Hz adjustable (maker spec)", "Output 100–120V adjustable", "3,500W (7kW surge)", "48V battery, 80A MPPT built in"],
     "runs": "An all-in-one 48V inverter with a solar charge controller and a 40A charger. Your electrician sets it to 50Hz and 110V.",
     "price": "US$599.99", "checked": "Dec 25, 2026", "store": "Renogy US store", "url": RENOGY + "48v-3500w-pure-sine-wave-solar-inverter-charger&subId1=setja-shop"},
    {"name": "EG4 6000XP Off-Grid Inverter", "kicker": "48V off-grid inverter",
     "specs": ["Output 50/60Hz (maker data sheet)", "120/240V split phase", "6,000W output", "48V battery"],
     "runs": "An all-in-one inverter with a built-in solar charge controller for a home that runs off-grid on its own solar and batteries. Your electrician sets it to 50Hz.",
     "store": "eBay", "url": EBAY("EG4 6000XP inverter")},
    {"name": "EG4 12000XP Hybrid Inverter", "kicker": "Large 48V hybrid inverter",
     "specs": ["50Hz configurable (maker spec sheet)", "120/240V split phase", "12,000W output", "48V battery"],
     "runs": "For a bigger home with heavy loads such as AC units and pumps. It ships set to 60Hz; your electrician changes it to 50Hz at commissioning.",
     "store": "eBay", "url": EBAY("EG4 12000XP inverter")},
    {"name": "Growatt SPF 6000T DVM-MPV Inverter", "kicker": "48V off-grid inverter",
     "specs": ["Output 50Hz/60Hz (maker datasheet)", "110/115/120V or 220–240V output", "6,000W rated", "48V battery"],
     "runs": "A low-frequency off-grid inverter whose output voltage can be set to match JPS's 110V, or 220V for larger appliances.",
     "store": "eBay", "url": EBAY("Growatt SPF 6000T DVM-MPV")},
]

# Renogy Black Friday 2026 (Impact, approved). Prices on renogy.com Nov 2, 2026; pre-sale to Nov 15, BF/CM Nov 16-30.
RENOGY_BF_CHECKED = "Nov 26, 2026"
RENOGY_BF = [
    INVERTERS[0],
    {"name": "Renogy Rover 60A MPPT Charge Controller", "kicker": "Sold out on Renogy (Dec 6)", "img": "images/picks/renogy-rover-60a-mppt.webp",
     "specs": ["DC: no 50Hz issue", "12V / 24V", "60A MPPT", "Up to 150V of panels"],
     "runs": "A full-size solar charge controller for a 12V or 24V battery bank. Set the battery type to LiFePO4 for lithium.",
     "price": "US$399.99", "checked": "Dec 6, 2026", "store": "Renogy US store", "url": RENOGY + "rover-60-amp-mppt-solar-charge-controller&subId1=setja-blog-renogy-black-friday-jamaica"},
    {"name": "Renogy Core Mini LiFePO4 Battery", "kicker": "100Ah from US$307.99", "img": "images/picks/renogy-core-mini-12v.webp",
     "specs": ["DC: no 50Hz issue", "12.8V", "100 / 200 / 300Ah", "IP65"],
     "runs": "Compact lithium batteries: 100Ah US$307.99, 200Ah US$653.99, 300Ah US$879.99. Ask your shipper about lithium rules first.",
     "price": "from US$307.99", "checked": "Dec 6, 2026", "store": "Renogy US store", "url": RENOGY + "renogy-12-8v-mini-size-lithium-iron-phosphate-battery&subId1=setja-blog-renogy-black-friday-jamaica"},
    {"name": "Renogy ShadowFlux 200W Solar Panel", "kicker": "4 for US$911.99", "img": "images/picks/renogy-shadowflux-200w.webp",
     "specs": ["DC: no 50Hz issue", "200W N-type", "Anti-shading", "IP67"],
     "runs": "Keeps producing in partial shade from trees or a neighbour's roof. Solar panels are duty-free and GCT-exempt in Jamaica.",
     "price": "US$239.99", "checked": "Dec 6, 2026", "store": "Renogy US store", "url": RENOGY + "renogy-200w-shadowflux-anti-shading-n-type-solar-panel&subId1=setja-blog-renogy-black-friday-jamaica"},
]
# E-dirt bikes (2026-10-28): only models whose maker's own manual states a 50Hz-capable charger.
# Sur-Ron Light Bee X 2025 owner's manual §8.2: "For USA and Japan: 100~120V AC, 45~65Hz". No Sur-Ron affiliate
# programme -> eBay Partner Network search link, text-only (no brand photos). Segway X160/X260 discontinued;
# Talaria, E Ride Pro (manual: "AC 110V / AC 220V", no Hz), Rawrr: no maker 50Hz statement -> not listed.
EDIRT_CHECKED = "Oct 28, 2026"
EDIRT = [
    {"name": "Sur-Ron Light Bee X", "kicker": "Off-road e-dirt bike",
     "specs": ["Charger 100–120V AC, 45–65Hz (US model, maker manual)", "60V system", "Off-road (X) version", "Regenerative braking"],
     "runs": "A popular light electric dirt bike, built for trails and private land. It's big: ask your shipper for the crate price and lithium rules before you buy.",
     "store": "eBay", "url": EBAY("Sur-Ron Light Bee X")},
    # Segway Xyber user manual (store.segway.com PDF): charger DZL483007 "Input Voltage 75-270V 50-60Hz". Segway is
    # pending on Awin (93539), so eBay for now; swap to the brand link on approval.
    {"name": "Segway Xyber", "kicker": "E-moto style fat-tyre e-bike",
     "specs": ["Charger 75–270V, 50–60Hz (maker manual)", "Pedals + throttle", "Fat tyres, full suspension", "Off-road capable"],
     "runs": "A moto-style e-bike with pedals, softer and lighter than a full dirt bike. Good for rough roads, trails and beach paths.",
     "store": "eBay", "url": EBAY("Segway Xyber")},
]
DISCLOSURE = ("We earn a commission when you buy through our store links, at no extra cost to you. "
              "S.E.T. is not affiliated with Dennis Shipping.")
LINES = {"power-stations": "Power station", "batteries": "Home battery", "everyday-solar": "Everyday solar"}


def wa(text):
    return f"https://wa.me/{WA_NUMBER}?text={quote(text)}"


def esc(s):
    return html.escape(str(s), quote=True)


def jmd(n):
    return f"J${n:,.0f}"


def product_card(p, up):
    has_page = bool(p.get("photos"))
    href = f'{up}shop/{p["slug"]}.html' if has_page else None
    pic = (f'<div class="pic"><img src="{up}{esc(p["photos"][0])}" alt="{esc(p["name"])}" loading="lazy"></div>'
           if has_page else "")
    tag = '<span class="badge-50">50Hz-checked</span>' if p["line"] == "power-stations" else ""
    specs = "".join(f'<span class="spec">{esc(s)}</span>' for s in p.get("specs", []))
    if p["status"] == "selling" and p.get("price_jmd"):
        price = f'<span class="price num">{jmd(p["price_jmd"])}</span>'
        cta = (f'<a class="btn btn-primary" href="{href}">Buy</a>' if href else
               f'<a class="btn btn-wa" href="{wa("Hi S.E.T. Jamaica, I would like to order the " + p["name"] + ". My parish is: ")}">Order on WhatsApp</a>')
    elif p["status"] == "sold_out":
        price = '<span class="price-tba">Sold out, more coming</span>'
        cta = f'<a class="btn btn-ghost" href="{wa("Hi S.E.T. Jamaica, please tell me when the " + p["name"] + " is back.")}">Notify me</a>'
    else:
        price = f'<span class="price-tba">Lands {esc(p.get("eta", "soon"))}</span>'
        cta = f'<a class="btn btn-ghost" href="#reserve" data-item="{esc(p["name"])}">Reserve</a>'
    title = f'<a href="{href}">{esc(p["name"])}</a>' if href else esc(p["name"])
    return f"""<article class="card pcard">{pic}
  <div class="body"><span class="line">{esc(p.get("kicker", LINES[p["line"]]))}</span>{tag and f'<div>{tag}</div>'}
    <h3>{title}</h3><div class="specs">{specs}</div><p class="runs">{esc(p.get("runs", ""))}</p>
    <div class="foot">{price}{cta}</div></div></article>"""


def picks_grid(up, items=None, checked=PICKS_CHECKED, badge='<p class="fine" style="margin:0 0 .3rem">50Hz: S.E.T. checked the maker&#x27;s published specs. Not a brand endorsement.</p>', disclose=True):
    # Items with no "img" render text-only, and items with no "price" show no price line (Amazon rules:
    # no static prices; no brand photos until that brand's programme approves us). 2026-10-27
    cards = []
    for p in items or PICKS:
        specs = "".join(f'<span class="spec">{esc(x)}</span>' for x in p["specs"])
        pic = f'<div class="pic"><img src="{up}{esc(p["img"])}" alt="{esc(p["name"])}" loading="lazy"></div>' if p.get("img") else ""
        tag = badge
        price = (f'<p class="fine" style="margin:0">{esc(p["price"])} at {esc(p["store"])} ({p.get("checked", checked)}). Prices change.</p>'
                 if p.get("price") else f'<p class="fine" style="margin:0">{esc(p.get("note", "Price and availability change often. Check today's price at " + p["store"] + "."))}</p>')
        cards.append(f"""<article class="card pcard">{pic}
  <div class="body"><span class="line">{esc(p['kicker'])}</span>{tag}
    <h3>{esc(p['name'])}</h3><div class="specs">{specs}</div><p class="runs">{esc(p['runs'])}</p>
    {price}
    <div class="foot"><a class="btn btn-primary" href="{esc(p['url'])}" target="_blank" rel="sponsored noopener">See today's price ↗</a></div></div></article>""")
    return '<div class="grid-4">' + "".join(cards) + '</div>' + (f'<p class="fine" style="margin-top:10px">{esc(DISCLOSURE)}</p>' if disclose else "")


LIFESTYLE_GROUPS = [("home", "For the home", "Fans, power banks and chargers that keep the house going when JPS goes."),
                    ("farm", "For farmers", "12V solar for pumps, lights and fence batteries out at the pen or field, plus light for night chores."),
                    ("camp", "Camping &amp; beach days", "Cold drinks, charged phones and a rinse-off shower, away from any outlet.")]


def lifestyle_grid(up):
    out = []
    for gid, title, blurb in LIFESTYLE_GROUPS:
        items = sorted((p for p in LIFESTYLE if p.get("group") == gid), key=lambda p: p.get("rank", 9))
        grid = picks_grid(up, items, LIFESTYLE_CHECKED, '<span class="badge-50">No 50Hz issue</span>', disclose=False)
        out.append(f'<div class="ls-group" id="lifestyle-{gid}"><h3 class="ls-title">{title}</h3><p class="ls-blurb">{blurb}</p>{grid}</div>')
    return "".join(out) + f'<p class="fine" style="margin-top:10px">{esc(DISCLOSURE)}</p>'


def products_grid(line, up):
    items = [p for p in PRODUCTS if p["line"] == line and p["status"] != "hidden"]
    return '<div class="grid-4">' + "".join(product_card(p, up) for p in items) + "</div>"


def reserve_form():
    opts = "".join(f"<option>{esc(p['name'])}</option>" for p in PRODUCTS if p["status"] == "reserve")
    parishes = ["Kingston", "St Andrew", "St Catherine", "Clarendon", "Manchester", "St Elizabeth", "Westmoreland",
                "Hanover", "St James", "Trelawny", "St Ann", "St Mary", "Portland", "St Thomas"]
    popts = "".join(f"<option>{x}</option>" for x in parishes) + "<option>I live abroad (it's for family)</option>"
    return f"""<form class="form" id="reserve-form" data-endpoint="{FORM_ENDPOINT}" novalidate>
  <label for="r-name">Your name<input id="r-name" name="name" autocomplete="name" required></label>
  <div class="row2">
    <label for="r-phone">WhatsApp number<input id="r-phone" name="whatsapp" inputmode="tel" autocomplete="tel" placeholder="876-555-0123" required></label>
    <label for="r-parish">Parish<select id="r-parish" name="parish">{popts}</select></label>
  </div>
  <label for="r-item">What are you interested in?<select id="r-item" name="item">{opts}<option>Not sure yet, please advise</option></select></label>
  <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn btn-primary" type="submit">Reserve my spot</button>
  <p class="fine" style="margin:0">No payment now. We'll message you on WhatsApp when it lands in Kingston.</p>
  <div class="form-msg" id="reserve-msg" role="status" hidden></div>
</form>"""


FORM_JS = """
(function () {
  var f = document.getElementById('reserve-form'); if (!f) return;
  var msg = document.getElementById('reserve-msg');
  var params = new URLSearchParams(location.search); var want = params.get('item');
  document.querySelectorAll('[data-item]').forEach(function (a) { a.addEventListener('click', function () {
    var s = document.getElementById('r-item'); for (var i = 0; i < s.options.length; i++) if (s.options[i].text === a.dataset.item) s.selectedIndex = i; }); });
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!f.name.value.trim() || !f.whatsapp.value.trim()) { msg.hidden = false; msg.className = 'form-msg err'; msg.textContent = 'Please add your name and WhatsApp number.'; return; }
    var data = { name: f.name.value, whatsapp: f.whatsapp.value, parish: f.parish.value, item: f.item.value,
      _subject: 'New reservation: ' + f.item.value, _template: 'table', _captcha: 'false', _honey: f._honey.value };
    f.querySelector('button').disabled = true;
    fetch(f.dataset.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (String(j.success) !== 'true') throw 0;
        msg.hidden = false; msg.className = 'form-msg ok'; msg.textContent = 'You\\u2019re on the list. We\\u2019ll message you on WhatsApp when it lands.'; f.reset(); })
      .catch(function () { msg.hidden = false; msg.className = 'form-msg err';
        msg.innerHTML = 'That didn\\u2019t go through. Please <a href="WA_LINK">reserve on WhatsApp</a> instead.'; })
      .finally(function () { f.querySelector('button').disabled = false; });
  });
})();
"""



SIGNUP_SKIP = {"404.html", "privacy-policy.html", "terms.html"}


def signup_block(up, path):
    return f"""<section class="section"><div class="wrap" style="max-width:760px">
<div class="card" style="padding:1.6rem;text-align:center">
  <h2 style="margin-top:0">Free JPS outage &amp; hurricane prep checklist</h2>
  <p>Get our printable checklist, plus an email when a 50Hz-ready pick drops in price. No spam. Unsubscribe anytime.</p>
  <form class="form" id="signup-form" data-endpoint="{FORM_ENDPOINT}" novalidate style="max-width:460px;margin:0 auto;text-align:left">
    <label for="s-name">First name<input id="s-name" name="name" autocomplete="given-name"></label>
    <label for="s-email">Email<input id="s-email" name="email" type="email" autocomplete="email" required></label>
    <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
    <button class="btn btn-primary" type="submit">Send me the checklist</button>
    <p class="fine" style="margin:0">See our <a href="{up}privacy-policy.html">privacy policy</a>.</p>
    <div class="form-msg" id="signup-msg" role="status" hidden></div>
  </form>
</div></div></section>
<script>
(function () {{
  var f = document.getElementById('signup-form'); if (!f) return; var msg = document.getElementById('signup-msg');
  f.addEventListener('submit', function (e) {{
    e.preventDefault(); if (f._honey.value) return;
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(f.email.value.trim())) {{ msg.hidden = false; msg.className = 'form-msg err'; msg.textContent = 'Please enter a valid email.'; return; }}
    f.querySelector('button').disabled = true;
    fetch(f.dataset.endpoint, {{ method: 'POST', headers: {{ 'Content-Type': 'application/json', 'Accept': 'application/json' }},
      body: JSON.stringify({{ name: f.name.value, email: f.email.value, source: 'setjamaica.com/{path}', _subject: 'New S.E.T. JA email signup', _template: 'table', _captcha: 'false', _honey: '' }}) }})
      .then(function (r) {{ return r.json(); }})
      .then(function (j) {{ if (String(j.success) !== 'true') throw 0; msg.hidden = false; msg.className = 'form-msg ok';
        msg.innerHTML = 'You\u2019re in! Here\u2019s the checklist now: <a href="{up}guides/hurricane-prep.html">open it</a>.'; f.reset();
        if (window.gtag) gtag('event', 'sign_up', {{ method: 'setja_checklist' }}); }})
      .catch(function () {{ msg.hidden = false; msg.className = 'form-msg err'; msg.textContent = 'That didn\u2019t go through. Please try again.'; }})
      .finally(function () {{ f.querySelector('button').disabled = false; }});
  }});
}})();
</script>"""

def layout(meta, body):
    depth = meta["path"].count("/")
    up = "../" * depth
    nav = "".join(
        f'<a href="{up}{href}"{" aria-current=\"page\"" if meta.get("nav") == key else ""}>{label}</a>'
        for key, label, href in NAV)
    canonical = SITE + "/" + meta["path"].replace("index.html", "")
    body = body.replace("{{reserve_form}}", reserve_form())
    body = re.sub(r"\{\{products:([a-z-]+)\}\}", lambda m: products_grid(m.group(1), up), body)
    body = body.replace("{{picks}}", picks_grid(up))
    body = body.replace("{{escooters}}", picks_grid(up, ESCOOTERS, ESCOOTERS_CHECKED, "")).replace("{{helmet_url}}", HELMET_URL)
    body = body.replace("{{home_batteries}}", picks_grid(up, HOME_BATTERIES, HOME_BATTERIES_CHECKED, '<span class="badge-50">No 50Hz issue (DC battery)</span>'))
    body = body.replace("{{edirt}}", picks_grid(up, EDIRT, EDIRT_CHECKED, ""))
    body = body.replace("{{ebikes}}", picks_grid(up, EBIKES, EBIKES_CHECKED, ""))
    body = body.replace("{{renogy_bf_grid}}", picks_grid(up, RENOGY_BF, RENOGY_BF_CHECKED)).replace("{{renogy_shop}}", "https://renogy.sjv.io/c/6782322/1182656/14864?u=https%3A%2F%2Fwww.renogy.com%2F&subId1=setja-blog-renogy-black-friday-jamaica")
    body = body.replace("{{inverters}}", picks_grid(up, INVERTERS, INVERTERS_CHECKED, '<span class="badge-50">50Hz-settable (maker spec)</span>'))
    body = body.replace("{{lifestyle}}", lifestyle_grid(up))
    if "{{parish_map}}" in body:
        body = body.replace("{{parish_map}}", (ROOT / "_build" / "parish_map.svg").read_text(encoding="utf-8"))
    if "{{solar_calc_js}}" in body:
        calc_js = (ROOT / "_build" / "solar_calc.js").read_text(encoding="utf-8").replace("{{wa_number}}", WA_NUMBER)
        body = body.replace("{{solar_calc_js}}", "<script>\n" + calc_js + "</script>")
    body = body.replace("{{up}}", up).replace("{{email}}", EMAIL).replace("{{address}}", ADDRESS)
    body = re.sub(r"\{\{wa:(.*?)\}\}", lambda m: wa(m.group(1)), body)
    if meta["path"] not in SIGNUP_SKIP:  # 2026-12-17 Wayne OK: email signup box on every page
        body = body + signup_block(up, meta["path"])
    extra_head = meta.get("head", "")
    js = FORM_JS.replace("WA_LINK", wa("Hi S.E.T. Jamaica, please reserve for me: ")) if "reserve-form" in body else ""
    return f"""<!doctype html>
<html lang="en-JM">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name='impact-site-verification' value='dfcfe4aa-616f-4fa5-8317-03b55c636b4b'>
<title>{meta['title']}</title>
<meta name="description" content="{meta['description']}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{meta['title']}">
<meta property="og:description" content="{meta['description']}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/logo.png">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0F3D2E">
<link rel="icon" type="image/png" sizes="32x32" href="{up}favicon-32.png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{up}assets/site.css">
{extra_head}
<!-- Cloudflare Web Analytics (cookieless; added 2026-10-27) --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "bc7b0fdac8ae42348eecf20df6b24ef0"}}'></script>
</head>
<body>
<div class="util"><div class="wrap"><span>US store prices</span><span>Door-to-door from Florida</span><span>Every pick checked for Jamaica's 50Hz grid</span></div></div>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="/" aria-label="S.E.T. Sustainable Energy Technology in Jamaica, home"><picture><source srcset="{up}images/logo-lockup.webp" type="image/webp"><img src="{up}images/logo-lockup.png" alt="Sustainable Energy Technology S.E.T. logo" width="554" height="180"></picture></a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="primary-nav">Menu</button>
    <nav id="primary-nav" class="nav" aria-label="Primary">{nav}</nav>
    <div class="header-cta"><a class="btn btn-wa" href="{wa('Hi S.E.T. Jamaica, ')}">WhatsApp us</a></div>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <picture><source srcset="{up}images/logo-full.webp" type="image/webp"><img class="footer-logo" src="{up}images/logo-full.png" alt="Sustainable Energy Technology S.E.T. logo" width="300" height="421" loading="lazy"></picture>
      <p class="footer-brand">S.E.T. Sustainable Energy Technology in Jamaica</p>
      <p>We help Jamaica buy backup power that works on our 110V / 50Hz grid, at US store prices, and ship it home door-to-door.</p>
      <p>{ADDRESS}</p>
    </div>
    <div>
      <p class="footer-head">Shop</p>
      <a href="{up}shop-and-ship.html">Shop &amp; Ship</a><a href="{up}shop/">50Hz picks</a><a href="{up}diaspora.html">Send power home</a>
    </div>
    <div>
      <p class="footer-head">Help</p>
      <a href="{up}how-to-order.html">How to order</a><a href="{up}warranty.html">Warranty</a><a href="{up}guides/50hz-power-stations-jamaica.html">Will it work on 50Hz?</a><a href="{up}guides/sizing.html">What size do I need?</a><a href="{up}blog/">Blog</a>
    </div>
    <div>
      <p class="footer-head">Contact</p>
      <a href="{wa('Hi S.E.T. Jamaica, I have a question.')}">WhatsApp 857-445-9407</a><a href="mailto:{EMAIL}">{EMAIL}</a>{''.join(f'<a href="{u}" rel="noopener me">{n}</a>' for n, u in SOCIALS)}<a href="{up}about.html">About</a><a href="{up}giving-back.html">Giving back</a><a href="{up}contact.html">Contact</a><a href="{up}privacy-policy.html">Privacy</a><a href="{up}terms.html">Terms</a>
    </div>
  </div>
  <p class="wrap copyright">&copy; {YEAR} S.E.T. Sustainable Energy Technology in Jamaica. {esc(DISCLOSURE)}</p>
</footer>
<div class="mbar"><a class="btn btn-wa" href="{wa('Hi S.E.T. Jamaica, ')}">WhatsApp</a><a class="btn btn-primary" href="{up}shop-and-ship.html">Shop &amp; Ship</a></div>
<script>
document.querySelector('.menu-toggle').addEventListener('click', function () {{
  var nav = document.getElementById('primary-nav');
  var open = nav.classList.toggle('open');
  this.setAttribute('aria-expanded', open);
}});
{js}
</script>
</body>
</html>
"""


def product_page(p):
    """Timeline 3/4: generated only when real photos exist. Payment buttons appear when status == selling."""
    specs = "".join(f'<span class="spec">{esc(s)}</span>' for s in p.get("specs", []))
    gallery = "".join(f'<img src="../{esc(x)}" alt="{esc(p["name"])} photo {i + 1}" loading="lazy">' for i, x in enumerate(p["photos"]))
    order_text = f"Hi S.E.T. Jamaica, I'd like to order the {p['name']}. Qty: 1. My parish is: "
    if p["status"] == "selling" and p.get("price_jmd"):
        price = f'<p class="price num" style="font-size:2rem">{jmd(p["price_jmd"])}</p>'
        pay = p.get("pay", {})
        btns = [f'<a class="btn btn-wa" href="{wa(order_text)}">Order on WhatsApp (Lynk / bank transfer)</a>']
        if pay.get("card_link"):
            btns.append(f'<a class="btn btn-primary" href="{esc(pay["card_link"])}" rel="noopener">Pay by card</a>')
        if pay.get("paypal_link"):
            btns.append(f'<a class="btn btn-ghost" href="{esc(pay["paypal_link"])}" rel="noopener">Pay with PayPal (US$)</a>')
        offer = {"@type": "Offer", "price": p["price_jmd"], "priceCurrency": "JMD", "availability": "https://schema.org/InStock"}
    else:
        price = f'<p class="price-tba">Lands {esc(p.get("eta", "soon"))}. Reserve now, pay nothing until it arrives.</p>'
        btns = ['<a class="btn btn-primary" href="/#reserve">Reserve</a>',
                f'<a class="btn btn-wa" href="{wa("Hi S.E.T. Jamaica, please reserve the " + p["name"] + " for me.")}">Reserve on WhatsApp</a>']
        offer = {"@type": "Offer", "priceCurrency": "JMD", "availability": "https://schema.org/PreOrder"}
    ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": p["name"], "sku": p["sku"],
                     "image": [f"{SITE}/{x}" for x in p["photos"]], "brand": {"@type": "Brand", "name": "S.E.T. Jamaica"},
                     "offers": {**offer, "url": f"{SITE}/shop/{p['slug']}.html"}})
    body = f"""<section class="section"><div class="wrap grid-2" style="align-items:start">
  <div class="card" style="padding:12px">{gallery}</div>
  <div><p class="eyebrow">{esc(p.get("kicker", ""))}</p><h1>{esc(p["name"])}</h1>
    {'<p><span class="badge-50">50Hz-checked for Jamaica</span></p>' if p["line"] == "power-stations" else ""}
    <div class="specs">{specs}</div><p class="lead" style="margin-top:1rem">{esc(p.get("runs", ""))}</p>{price}
    <div class="btn-row">{''.join(btns)}</div>
    <p class="small muted" style="margin-top:1rem">Delivery island-wide, priced by parish. Pickup at {ADDRESS} by appointment. <a href="../how-to-order.html">How ordering works</a>.</p>
  </div></div></section>"""
    meta = {"title": f"{p['name']} | S.E.T. Jamaica", "description": f"{p['name']}: {p.get('runs', '')} Stocked in Kingston.",
            "path": f"shop/{p['slug']}.html", "nav": "shop", "head": f'<script type="application/ld+json">{ld}</script>'}
    return meta, body


LASTMOD = {}


def main():
    built = []
    for src in sorted(PAGES.glob("*.html")):
        raw = src.read_text(encoding="utf-8")
        head = re.match(r"<!--(.*?)-->\s*", raw, re.S)
        keys = "title|description|path|nav|lastmod"
        meta = dict(re.findall(rf"({keys}):\s*(.*?)\s*(?=\|\s*(?:{keys}):|$)", head.group(1).strip(), re.S))
        if meta["path"] == "index.html":
            meta["head"] = '<script type="application/ld+json">' + json.dumps({
                "@context": "https://schema.org", "@type": "Store", "name": "S.E.T. Sustainable Energy Technology in Jamaica",
                "url": SITE, "email": EMAIL, "telephone": "+1-857-445-9407", "image": f"{SITE}/logo.png",
                "address": {"@type": "PostalAddress", "streetAddress": "11 Hill View Avenue", "addressLocality": "Kingston 10",
                            "addressRegion": "Kingston", "addressCountry": "JM"},
                "sameAs": [u for _, u in SOCIALS],
                "description": "Solar generators, solar panels and backup power made for Jamaica's 50Hz grid, at US store prices, delivered door-to-door.",
                "areaServed": {"@type": "Country", "name": "Jamaica"}}) + "</script>"
        if meta["path"].startswith("blog/") and meta["path"] != "blog/index.html":
            date = re.search(r'<time datetime="([\d-]+)"', raw)
            meta["head"] = meta.get("head", "") + '<script type="application/ld+json">' + json.dumps({
                "@context": "https://schema.org", "@type": "BlogPosting", "headline": html.unescape(meta["title"].split(" | ")[0]),
                "description": html.unescape(meta["description"]), "url": f"{SITE}/{meta['path']}",
                "datePublished": date.group(1) if date else None,
                "dateModified": meta.get("lastmod") or (date.group(1) if date else None), "image": f"{SITE}/logo.png",
                "author": {"@type": "Organization", "name": "S.E.T. Jamaica"},
                "publisher": {"@type": "Organization", "name": "S.E.T. Sustainable Energy Technology in Jamaica", "logo": f"{SITE}/logo.png"},
                "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer"]}}) + "</script>"
        if meta["path"].startswith("guides/") and meta["path"] != "guides/index.html" and 'class="answer"' in raw:
            date = re.search(r'<time datetime="([\d-]+)"', raw)
            article = {
                "@context": "https://schema.org", "@type": "Article", "headline": html.unescape(meta["title"].split(" | ")[0]),
                "description": html.unescape(meta["description"]), "url": f"{SITE}/{meta['path']}", "image": f"{SITE}/logo.png",
                "author": {"@type": "Organization", "name": "S.E.T. Jamaica"},
                "publisher": {"@type": "Organization", "name": "S.E.T. Sustainable Energy Technology in Jamaica", "logo": f"{SITE}/logo.png"},
                "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer"]}}
            if date:
                article["datePublished"] = date.group(1)
            if meta.get("lastmod") or date:
                article["dateModified"] = meta.get("lastmod") or date.group(1)
            meta["head"] = meta.get("head", "") + '<script type="application/ld+json">' + json.dumps(article) + "</script>"
        sec = meta["path"].split("/")[0]
        if sec in ("blog", "guides") and not meta["path"].endswith("index.html"):  # 2026-12-23: breadcrumbs for AEO
            meta["head"] = meta.get("head", "") + '<script type="application/ld+json">' + json.dumps({
                "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": "Blog" if sec == "blog" else "Guides", "item": f"{SITE}/{sec}/"},
                    {"@type": "ListItem", "position": 3, "name": html.unescape(meta["title"].split(" | ")[0]), "item": f"{SITE}/{meta['path']}"}]}) + "</script>"
        faq =re.findall(r"<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>", raw, re.S)
        if faq:  # FAQ schema on any page that has Q&A details blocks
            meta["head"] = meta.get("head", "") + '\n<script type="application/ld+json">' + json.dumps({
                "@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": html.unescape(q),
                     "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}} for q, a in faq]}) + "</script>"
        body = raw[head.end():]
        # 2026-11-26: page-level JSON-LD scripts and a leading <style> block go in <head> (matches live pages)
        for ld in re.findall(r'\n?(<script type="application/ld\+json">.*?</script>)', body, re.S):
            meta["head"] = meta.get("head", "") + "\n" + ld
        body = re.sub(r'\n?<script type="application/ld\+json">.*?</script>', "", body, flags=re.S)
        st = re.match(r"(<style>.*?</style>)\n?", body, re.S)
        if st:
            meta["head"] = meta.get("head", "") + "\n" + st.group(1)
            body = body[st.end():]
        out = ROOT / meta["path"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(layout(meta, body), encoding="utf-8")
        built.append(meta["path"])
        if meta.get("lastmod"):
            LASTMOD[meta["path"]] = meta["lastmod"]
    for p in PRODUCTS:
        if p.get("photos") and p["status"] != "hidden":
            meta, body = product_page(p)
            (ROOT / meta["path"]).write_text(layout(meta, body), encoding="utf-8")
            built.append(meta["path"])
    urls = "".join(f"  <url><loc>{SITE}/{p.replace('index.html', '')}</loc>" + (f"<lastmod>{LASTMOD[p]}</lastmod>" if p in LASTMOD else "") + "</url>\n" for p in built if p != "404.html")
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print("\n".join(built))


if __name__ == "__main__":
    main()
