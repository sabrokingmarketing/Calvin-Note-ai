# -*- coding: utf-8 -*-
"""
ALL business text, contact details and brand colour live here.
Edit this file, then run:  python3 preview/_src/build.py
(When the site moves to Next.js, this becomes content/site.ts.)

Anything marked TODO is missing information. The site shows a safe stand-in until it is filled in.
"""

BRAND = "The HiNoterBook"
TAGLINE = "Your In-person AI NoteTaker"
BRAND_BLUE = "#1f5bd6"

PRICE_USD = 450             # RRP (recommended retail price) in US dollars, once-off
REWARD_PCT = 10             # scratch-card reward = the maximum discount (10%)
CURRENCY = "USD"


def usd(n):
    """Write US dollars: $450"""
    return "$" + f"{n:,}"


PRICE = usd(PRICE_USD)                                          # "$450"
REWARD = f"{REWARD_PCT}%"                                       # "10%"
PRICE_REWARD = usd(round(PRICE_USD * (100 - REWARD_PCT) / 100))  # "$405"
GIFT = "free HiNoter Earpods"                                   # no value shown
SAVING = usd(PRICE_USD - round(PRICE_USD * (100 - REWARD_PCT) / 100))  # "$45"
POWER = "enhanced power backup supply"
POWER_NOTE = "keeps the device always on for about a week"

# TODO: real WhatsApp number in international format, no plus, no leading 0 (e.g. 27821234567)
WHATSAPP = "27XXXXXXXXX"
WHATSAPP_DISPLAY = "+27 XX XXX XXXX"   # TODO
# TODO: real phone number for tap-to-call
PHONE_TEL = "+27XXXXXXXXX"
PHONE_DISPLAY = "+27 XX XXX XXXX"      # TODO
ORDER_EMAIL = "info@survivalguide.co.za"   # pre-orders are emailed here (also set in api/pre-order.js)
# TODO: public contact email shown on the site
EMAIL = "hello@hinoterbook.example"
# TODO: city or area the team works from (district only)
LOCATION = "South Africa"
# TODO: live domain, used for sitemap.xml and share links
DOMAIN = "https://thehinoterbook.com"   # production domain (no www, https)
# TODO: business hours
HOURS = "Monday to Friday, during business hours"

COLOURS = [
    # key, display name, swatch colour, image stem, alt text
    ("tan", "Tan", "#c99a6a", "folio-tan", "Tan leather folio with a stitched envelope flap"),
    ("onyx", "Onyx", "#1c1c1e", "folio-onyx", "Black leather folio with a stitched envelope flap"),
    ("stone", "Stone", "#a9a7a5", "folio-stone", "Stone grey leather folio with a stitched envelope flap"),
    ("blush", "Blush", "#dcaaa3", "folio-blush", "Blush pink leather folio with a stitched envelope flap"),
]
# TODO: confirm the official colour names (Tan, Onyx, Stone, Blush are working names)

# Pages in the main navigation: (file, label)
NAV = [
    ("index.html", "Home"),
    ("product.html", "Product"),
    ("how-it-works.html", "How it works"),
    ("features.html", "Features"),
    ("pricing.html", "Pricing"),
    ("faq.html", "FAQ"),
]

FAQ_HOME = [
    ("Where do my notes go after a meeting?",
     "Straight to your inbox. You get the summary, action items and a draft follow-up email to review."),
    ("Is the AI assistant available today?",
     "Not yet. Pre-orders are open, and our team will share the timing when they contact you."),
    (f"How does the {PRICE} pre-order work?",
     "Send the short form; nothing is paid online. Our team contacts you to confirm colour, delivery and payment."),
    ("Which meeting apps will it work with?",
     "It listens in the room, so it works in any in-person meeting. Zoom, Google Meet and Teams connections are planned, but none are live yet."),
    ("Can I edit the notes before I share them?",
     "Yes. The summary, action items and follow-up email are drafts you check first."),
    ("How do I use the 10% scratch-card reward?",
     f"Scratch the card and the reward is applied to your pre-order, so you pay {PRICE_REWARD} instead of {PRICE}."),
]

FAQ_MORE = [
    ("What comes in the box?",
     f"The folio with its built-in AI listening device, an {POWER}, and {GIFT}."),
    ("How long does the power last?",
     f"The {POWER} {POWER_NOTE}."),
    ("Is there a bigger discount?",
     f"No. {REWARD} off from the scratch card is the maximum, and every pre-order includes {GIFT}."),
    ("Do I need my phone for it to listen?",
     "No. The listening device is built into the folio, so just open it and start."),
    ("Does everyone in the meeting need to agree to being recorded?",
     "Yes. Tell people at the start that the meeting is being captured, as POPIA expects."),
    ("Will it connect to ChatGPT, Claude and Gemini?",
     "That's planned where each company allows it. These connections aren't live yet."),
    ("What colours can I choose?",
     "Four: Tan, Onyx, Stone and Blush. Choose one on the pre-order form."),
    ("Do I pay online?",
     "No. Our team sends payment details after you send your pre-order."),
    ("Can I change my colour after I pre-order?",
     "Yes. Tell our team when they contact you, or send us a WhatsApp."),
    ("Where do you deliver?",
     "Our team confirms the delivery options for your area."),
    ("Who is it for?",
     "Anyone whose day is full of meetings: managers, sales teams, consultants and founders."),
]

# Features page FAQ (written for the folio; no ratings or user counts)
FAQ_FEATURES = [
    ("What are AI meeting notes?",
     "Notes the AI writes for you: a summary, decisions, action items and a mind map."),
    ("How do I take meeting notes automatically?",
     "Open the folio and tap to start. Your notes arrive in your inbox when the meeting ends."),
    ("How does the AI NoteTaker work?",
     "It listens, transcribes who said what, then turns it into structured notes."),
    ("How is this different from taking notes by hand?",
     "Nothing gets missed, and you stay in the conversation instead of writing."),
    ("Can it make a mind map of the meeting?",
     "Yes. It turns the discussion into a mind map you can review and share."),
    ("Do I need to write anything myself?",
     "No. Your handwritten notes are welcome, but the AI covers the rest."),
    ("Does it work in any language?",
     "Several languages are planned. Our team will confirm which when they contact you."),
    ("Is it ready today?",
     "Pre-orders are open now. Our team shares the timing when they contact you."),
]

# Open items for the owner (also listed in the build report)
TODO = [
    "WhatsApp number (international format, e.g. 27821234567)",
    "Phone number for tap-to-call",
    "Email address for pre-orders",
    "What the $450 pre-order includes, and delivery timing",
    "Official colour names",
    "Folio specifications: size and materials",
    "Listening device and power backup details (charging, how notes reach the inbox)",
    "Languages supported by the AI NoteTaker",
    "Screenshots for the Features page and the rows for the How we compare table",
    "Terms for the 10% reward (what it applies to, expiry)",
    "Company name and details for the Privacy Policy and pre-order terms",
    "Lifestyle photos of the folio in use (desk, meeting room)",
]


# ---------- Search (SEO): the title and description Google shows for each page ----------
# Titles: about 50-60 characters. Descriptions: about 140-160 characters.
SEO = {  # page: (title 50-60 characters, description 140-160 characters). Inner pages use the template "<page> | The HiNoterBook".
    'index.html': ('The HiNoterBook: In-person AI Note Taker for Meetings',
        'A leather folio with a built-in AI listening device that takes your meeting notes and emails them to you. Pre-order now for $450 with free HiNoter Earpods.'),
    'product.html': ('AI Meeting Notebook in Stitched Leather | The HiNoterBook',
        'An AI meeting notebook in stitched leather, with a built-in AI listening device and an enhanced power backup supply. Four colours. Free HiNoter Earpods.'),
    'how-it-works.html': ('How to Record Meetings Without a Phone | The HiNoterBook',
        'How to take notes in in-person meetings without a phone: open the folio, tap to start, and get notes, action items and a follow-up email in your inbox.'),
    'features.html': ('AI Meeting Notes, Action Items & Mind Maps | The HiNoterBook',
        'AI meeting notes written for you: structured summaries, action items with owners, mind maps and a draft follow-up email, sent to your inbox after meetings.'),
    'pricing.html': ('AI Note Taker Price: $450, Free Earpods | The HiNoterBook',
        'The HiNoterBook AI note taker costs $450 once-off (RRP) with free HiNoter Earpods. Scratch the card for 10% off and pay $405. Nothing is charged online.'),
    'faq.html': ('AI Note Taker FAQ: Pre-orders and Privacy | The HiNoterBook',
        'Answers about The HiNoterBook AI note taker: how it records in-person meetings, what is in the box, the $450 pre-order, recording consent and POPIA.'),
    'pre-order.html': ('Pre-order the AI Note Taker Notebook | The HiNoterBook',
        'Pre-order The HiNoterBook AI notebook for $450 with free HiNoter Earpods. Pick your colour and our team contacts you to confirm. Nothing is charged online.'),
    'contact.html': ('Contact Us About Your AI Notebook Order | The HiNoterBook',
        'Questions about The HiNoterBook AI meeting notebook or your pre-order? Contact our team by WhatsApp, phone or email and a real person will help you out.'),
    'privacy.html': ('Privacy Policy and POPIA Compliance | The HiNoterBook',
        "How The HiNoterBook collects, uses and protects your personal information when you pre-order, in line with South Africa's POPIA. Read our privacy policy."),
    'terms.html': ('Pre-order Terms and Scratch-card Reward | The HiNoterBook',
        'The HiNoterBook pre-order terms: the $450 RRP once-off, the 10% scratch-card reward, the free HiNoter Earpods, delivery, and how to change or cancel.'),
    '404.html': ('Page Not Found | The HiNoterBook',
        'This page could not be found. Visit The HiNoterBook homepage, see the AI meeting notes features, read the FAQ or pre-order your AI note taker today.'),
}
