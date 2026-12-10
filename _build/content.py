"""All the words on the site. Edit this file, then run:  python3 _build/build.py

Placeholders you can use in the regional text:
  {region}  e.g. Colchester
  {county}  e.g. Essex
  {towns}   e.g. Wivenhoe, Tiptree and West Mersea
"""

SITE = {
    "name": "Jelo",
    "domain": "https://jelo.design",
    "phone_display": "07395 441006",
    "phone_link": "+447395441006",
    "email": "hello@jelo.design",
    "tagline": "Custom printing & personalised apparel",
}

# ---------------------------------------------------------------------------
# Areas
# ---------------------------------------------------------------------------
REGIONS = [
    {
        "slug": "colchester",
        "name": "Colchester",
        "county": "Essex",
        "towns": ["Wivenhoe", "Tiptree", "West Mersea", "Coggeshall", "Brightlingsea", "Manningtree"],
        "intro": "Custom t-shirts, workwear and personalised apparel for Colchester and north-east Essex. Whether it’s a hen do, a new uniform for your team or a one-off gift, give us a call and we’ll help you get it right.",
        "area": "We print for people and businesses right across Colchester and the surrounding area, from Wivenhoe and Brightlingsea on the coast to Tiptree, Coggeshall and over to Manningtree. Call us to talk about your order and how you’d like to collect it or have it delivered.",
    },
    {
        "slug": "chelmsford",
        "name": "Chelmsford",
        "county": "Essex",
        "towns": ["Great Baddow", "Writtle", "Danbury", "Maldon", "Witham", "South Woodham Ferrers"],
        "intro": "Custom printed clothing for Chelmsford and mid-Essex: workwear for local businesses, matching tees for parties and celebrations, and personalised pieces made just for you. One call and we’ll take it from there.",
        "area": "We work with customers across Chelmsford and mid-Essex, including Great Baddow, Writtle, Danbury, Maldon, Witham and South Woodham Ferrers. Give us a ring to talk through your order and the easiest way to get it to you.",
    },
    {
        "slug": "ipswich",
        "name": "Ipswich",
        "county": "Suffolk",
        "towns": ["Felixstowe", "Woodbridge", "Kesgrave", "Stowmarket", "Hadleigh", "Needham Market"],
        "intro": "Printed and personalised apparel for Ipswich and east Suffolk. From branded workwear to stag do tees and personalised pyjamas, we make it simple: give us a call and tell us what you’re after.",
        "area": "We print for customers in Ipswich and across east Suffolk, including Felixstowe, Woodbridge, Kesgrave, Stowmarket, Hadleigh and Needham Market. Call us to chat about your order and collection or delivery.",
    },
]

# ---------------------------------------------------------------------------
# Topics (occasions and products)
# ---------------------------------------------------------------------------
TOPICS = [
    {
        "slug": "hen-parties",
        "name": "Hen Parties",
        "keyword": "hen party t-shirts",
        "eyebrow": "Hen party t-shirts & merch",
        "h1": "Hen party t-shirts the whole group will love.",
        "h1_local": "Hen party t-shirts in {region}.",
        "card": "Matching tees for the bride and her crew, personalised with names, nicknames and in-jokes.",
        "intro": "Matching t-shirts for the bride-to-be and the whole hen group, personalised with names, nicknames, dates and in-jokes. Tell us the plan and we’ll help you design something everyone will want to wear.",
        "local": [
            "Planning a hen do in {region}? We print matching hen party t-shirts for the bride and her crew, personalised with names, nicknames and dates.",
            "Getting the girls together in {region} for the big send-off? We’ll print matching hen party tees with names, nicknames and the date, so the whole group looks the part.",
            "Hen weekend coming up and the group’s based around {region}? We print personalised hen party t-shirts for the bride-to-be and every one of her hens.",
        ],
        "ideas": [
            ("Bride & bride squad tees", "A standout design for the bride-to-be and a matching one for the rest of the group."),
            ("Names & nicknames", "Everyone’s name or nickname on the back, so there’s no mistaking who’s who."),
            ("Dates & destinations", "Add the date and where you’re heading for a keepsake that lasts beyond the weekend."),
            ("In-jokes & photos", "Throwback photos, catchphrases or a design only the group will get."),
            ("Matching colours", "Pick a colour scheme for the group and a different one for the bride."),
            ("Extras for the day", "Caps, tote bags and hoodies to go with the tees."),
        ],
        "garments": ["T-shirts", "Vest tops", "Hoodies", "Caps", "Tote bags"],
        "faqs": [
            ("How far ahead should we order hen party t-shirts?", "The earlier the better, especially for bigger groups. Give us a call with your date and we’ll tell you what’s realistic."),
            ("Can everyone have a different name on their shirt?", "Yes. Send us the list of names or nicknames and we’ll personalise each one."),
            ("We don’t have a design yet. Can you help?", "Of course. Tell us the theme, colours and any ideas or in-jokes, and we’ll work out a design with you."),
        ],
        "image": "hen-parties.webp",
        "alt": "A hen party group in matching printed heart t-shirts, with the bride in white",
    },
    {
        "slug": "stag-parties",
        "name": "Stag & Bachelor Parties",
        "keyword": "stag do t-shirts",
        "eyebrow": "Stag do & bachelor party t-shirts",
        "h1": "Stag do t-shirts the lads won’t forget.",
        "h1_local": "Stag do t-shirts in {region}.",
        "card": "Matching stag do and bachelor party tees, with a special one for the groom.",
        "intro": "Matching t-shirts for the stag do or bachelor party, with something special for the groom. Nicknames, numbers, photos or a theme for the weekend: tell us the idea and we’ll print it.",
        "local": [
            "Organising a stag do in {region}? We print matching stag and bachelor party t-shirts for the whole group, with a special one for the groom.",
            "Best man sorting the stag in {region}? Leave the shirts to us: matching tees for the lads, a standout one for the groom, and nicknames on the back if you want them.",
            "Got a stag weekend planned and the group’s coming from around {region}? We’ll print matching stag do t-shirts with names, numbers or that photo the groom hoped you’d forgotten.",
        ],
        "ideas": [
            ("A shirt for the groom", "A standout design so everyone knows who the stag is."),
            ("Matching tees for the lads", "One design for the group, in whatever colour you pick."),
            ("Nicknames & numbers", "Football-shirt style names and numbers on the back."),
            ("Photo prints", "A (carefully chosen) photo of the groom, front and centre."),
            ("Weekend themes", "Sports kits, decades, fancy dress: we’ll print around your theme."),
            ("Caps & extras", "Matching caps and bags to finish the look."),
        ],
        "garments": ["T-shirts", "Polo shirts", "Football-style shirts", "Caps", "Hoodies"],
        "faqs": [
            ("Can the groom’s shirt be different from everyone else’s?", "Yes. Most stag groups do one design for the groom and a matching one for everyone else."),
            ("Can you print names and numbers on the back?", "Yes. Send us the list and we’ll personalise each shirt."),
            ("How soon do we need to order?", "Give us a call with the date and the number of people, and we’ll tell you what’s doable."),
        ],
        "image": "stag-parties.webp",
        "alt": "A stag group in a pub garden wearing matching printed t-shirts, the groom in a red shirt with a white star",
    },
    {
        "slug": "funwear",
        "name": "Funwear",
        "keyword": "novelty printed t-shirts",
        "eyebrow": "Novelty & fun printed clothing",
        "h1": "Funwear: printed clothing that makes people smile.",
        "h1_local": "Fun printed t-shirts in {region}.",
        "card": "Novelty tees for fun runs, festivals, birthdays, themed nights and anything silly.",
        "intro": "Novelty t-shirts and fun printed clothing for fun runs, festivals, birthdays, themed nights out and charity events. If it makes you laugh, we can probably print it.",
        "local": [
            "Need something fun printed in {region}? We make novelty t-shirts for fun runs, birthdays, themed nights and charity events.",
            "Fun run, fancy dress or a birthday with a theme in {region}? We’ll print bold, fun t-shirts that get people smiling.",
            "Looking for fun printed clothing around {region}? From festival tees to charity run shirts, tell us the idea and we’ll bring it to life.",
        ],
        "ideas": [
            ("Fun runs & charity events", "Matching shirts for your team, so supporters spot you from a distance."),
            ("Birthday tees", "A one-off design for the birthday star, or matching ones for the whole party."),
            ("Festival outfits", "Bold, bright prints made for a weekend in a field."),
            ("Themed nights out", "Decades, films, sports: whatever the theme, we’ll print to match."),
            ("Christmas jumpers & tees", "Office party or family Christmas, with a design that’s actually yours."),
            ("Just for a laugh", "Got a ridiculous idea? Call us, we like those."),
        ],
        "garments": ["T-shirts", "Sweatshirts", "Hoodies", "Vest tops", "Caps"],
        "faqs": [
            ("Can you print just one shirt?", "Give us a call and tell us what you need. We’re happy to talk about one-offs as well as group orders."),
            ("Can you help with the design?", "Yes. Tell us the idea and we’ll help turn it into something that prints well."),
            ("Do you print for charity events?", "Yes. Matching shirts for fun runs and fundraisers are a great way to get your team noticed."),
        ],
        "image": "funwear.webp",
        "alt": "Three friends at a fun run wearing novelty printed t-shirts with a pizza, a sun and a lightning bolt",
    },
    {
        "slug": "workwear",
        "name": "Workwear",
        "keyword": "branded workwear",
        "eyebrow": "Branded workwear & uniforms",
        "h1": "Branded workwear that makes your team look the part.",
        "h1_local": "Branded workwear in {region}.",
        "card": "Printed and embroidered uniforms for trades, hospitality, shops and offices.",
        "intro": "Printed and embroidered workwear with your logo: polos, t-shirts, hoodies, jackets and more. Ideal for trades, hospitality, shops, salons and anyone who wants their team to look professional.",
        "local": [
            "Running a business in {region}? We print and embroider branded workwear so your team looks professional on every job.",
            "Need uniforms for your {region} team? From embroidered polos to printed hoodies and jackets, we’ll put your logo on the workwear you need.",
            "Local trades, cafés, salons and offices around {region} use branded workwear to look the part. We’ll print or embroider your logo on whatever your team wears.",
        ],
        "ideas": [
            ("Embroidered polos", "A smart, hard-wearing option with your logo stitched on the chest."),
            ("Printed t-shirts", "Comfortable everyday uniform, with your logo front and back."),
            ("Hoodies & sweatshirts", "Warm layers for colder days and early starts."),
            ("Jackets & softshells", "Outerwear with your branding, for work outdoors."),
            ("Aprons", "For cafés, kitchens, salons and shops."),
            ("Caps & hats", "Finish the uniform with matching branded headwear."),
        ],
        "garments": ["Polo shirts", "T-shirts", "Hoodies", "Sweatshirts", "Jackets", "Aprons", "Caps"],
        "faqs": [
            ("Can you use our existing logo?", "Yes. Send it over and we’ll check how it will look printed or embroidered."),
            ("Should we choose printing or embroidery?", "It depends on the garment and the look you want. Give us a call and we’ll talk you through the options."),
            ("Can we reorder later when new staff join?", "Yes. Give us a call when you need more and we’ll match your previous order."),
        ],
        "image": "workwear.webp",
        "alt": "A branded work jacket and a burgundy embroidered polo shirt hanging on a rail",
    },
    {
        "slug": "fun-stuff",
        "name": "Fun Stuff",
        "keyword": "personalised gifts",
        "eyebrow": "Personalised gifts & fun stuff",
        "h1": "Fun stuff: personalised gifts and one-offs.",
        "h1_local": "Personalised gifts in {region}.",
        "card": "Personalised gifts, tote bags, aprons, caps and one-off designs.",
        "intro": "Personalised gifts and one-off printed pieces: tote bags, aprons, caps, matching family tees, pet portraits and anything else you can dream up. Perfect for birthdays, anniversaries and just because.",
        "local": [
            "Looking for a personalised gift in {region}? We print tote bags, aprons, caps and one-off t-shirts with your own design.",
            "Need a gift that nobody else will have? We print personalised pieces for people around {region}: pet portraits, family tees, aprons and more.",
            "Birthday, anniversary or just because: if you’re around {region} and want something personalised, give us a call and we’ll make it.",
        ],
        "ideas": [
            ("Pet portraits", "Your dog, cat or rabbit on a tee or tote bag."),
            ("Matching family tees", "Holidays, reunions and family days out, all in matching shirts."),
            ("Tote bags", "Everyday bags with a design that’s all yours."),
            ("Aprons", "For the barbecue king, the baker or the home chef."),
            ("Caps", "A small design or emblem on a cap, as a gift or for the group."),
            ("Couples & friends", "Matching designs for two (or more)."),
        ],
        "garments": ["Tote bags", "Aprons", "Caps", "T-shirts", "Hoodies"],
        "faqs": [
            ("Can you print a photo of my pet?", "Yes. Send us a clear photo and we’ll talk about the best way to print it."),
            ("Do you print on things other than clothing?", "We print tote bags, aprons and caps as well as clothing. Call us if you have something else in mind."),
            ("Can I order just one as a gift?", "Give us a call and tell us what you’re after. We’re happy to talk about one-off gifts."),
        ],
        "image": "fun-stuff.webp",
        "alt": "A flat lay of a printed tote bag with a dog, an apron with a cupcake, a cap and a t-shirt with an abstract face",
    },
    {
        "slug": "baby-showers",
        "name": "Baby Showers",
        "keyword": "baby shower t-shirts",
        "eyebrow": "Baby shower t-shirts & gifts",
        "h1": "Baby shower t-shirts and gifts for the mum-to-be.",
        "h1_local": "Baby shower t-shirts in {region}.",
        "card": "Tees for the mum-to-be and guests, plus personalised baby bodysuits.",
        "intro": "A special t-shirt for the mum-to-be, matching tees for the guests and personalised baby bodysuits as gifts. Perfect for baby showers, gender reveals and welcoming a new arrival.",
        "local": [
            "Planning a baby shower in {region}? We print t-shirts for the mum-to-be and her guests, plus personalised baby bodysuits.",
            "Throwing a baby shower or gender reveal around {region}? We’ll print a special tee for the mum-to-be and matching ones for everyone else.",
            "Looking for baby shower tees or a personalised gift for a new arrival in {region}? Give us a call and we’ll help you choose something lovely.",
        ],
        "ideas": [
            ("A tee for the mum-to-be", "A special design just for her, with the due date if she likes."),
            ("Matching guest tees", "Tees for the guests in a colour scheme to match the party."),
            ("Gender reveal tees", "Team boy, team girl or a surprise reveal design."),
            ("Personalised bodysuits", "Baby’s name or a cute design on a bodysuit, as a gift."),
            ("Big brother & big sister", "Tees for the older siblings so they feel part of it too."),
            ("Keepsake gifts", "Tote bags and other printed gifts to remember the day."),
        ],
        "garments": ["T-shirts", "Baby bodysuits", "Kids’ t-shirts", "Tote bags"],
        "faqs": [
            ("Can you print the baby’s name before they arrive?", "Yes, if the name’s been chosen! We can also print a design now and personalise later."),
            ("Can you match the colours of our party?", "Yes. Tell us your colour scheme and we’ll suggest garment and print colours to match."),
            ("Do you print baby bodysuits?", "Yes. Personalised bodysuits make a lovely gift. Call us to talk through sizes and designs."),
        ],
        "image": "baby-showers.webp",
        "alt": "Baby bodysuits with small printed designs and a cream tee with a large heart, on a baby shower gift table",
    },
    {
        "slug": "toddler-pyjamas",
        "name": "Toddler Pyjamas",
        "keyword": "personalised toddler pyjamas",
        "eyebrow": "Personalised toddler pyjamas",
        "h1": "Personalised pyjamas for little ones.",
        "h1_local": "Personalised toddler pyjamas in {region}.",
        "card": "Personalised PJs with names and cute designs: Christmas Eve, birthdays and bedtime.",
        "intro": "Cosy pyjamas personalised with your little one’s name and a design they’ll love. Perfect for Christmas Eve boxes, birthdays, sleepovers and matching family pyjamas.",
        "local": [
            "Looking for personalised toddler pyjamas in {region}? We print PJs with your little one’s name and a design they’ll love.",
            "Christmas Eve box, birthday or just a bedtime treat? We print personalised toddler pyjamas for families around {region}.",
            "Want matching family pyjamas or a personalised set for your toddler in {region}? Give us a call and we’ll help you choose the design.",
        ],
        "ideas": [
            ("Name pyjamas", "Your little one’s name with a design they’ll love."),
            ("Christmas Eve PJs", "A festive set for the Christmas Eve box."),
            ("Matching family pyjamas", "The whole family in matching sets, from toddler to grown-ups."),
            ("Birthday pyjamas", "A special set for their birthday, with their new age."),
            ("Big brother, big sister", "Pyjamas to celebrate a new baby in the family."),
            ("Favourite things", "Dinosaurs, rockets, unicorns, animals: whatever they’re into right now."),
        ],
        "garments": ["Toddler pyjamas", "Kids’ pyjamas", "Adult pyjamas for matching sets"],
        "faqs": [
            ("What sizes do you do?", "Give us a call and we’ll talk through the sizes available for toddlers, kids and grown-ups."),
            ("Can we have matching sets for the whole family?", "Yes. Matching family pyjamas are really popular, especially at Christmas."),
            ("When should we order for Christmas?", "Christmas is our busiest time, so call us as early as you can."),
        ],
        "image": "toddler-pyjamas.webp",
        "alt": "Three toddler pyjama sets with printed moon and stars, dinosaur and rocket designs",
    },
]

# Shown in the homepage "What we do" section
SERVICES = [
    ("Workwear", "Durable, branded workwear for trades, hospitality and teams that need to look the part.", "workwear.webp", "A branded work jacket and burgundy polo shirt hanging on a rail", "/workwear/"),
    ("Custom T-Shirts", "Prints on quality tees, from one piece to hundreds.", "tshirts.webp", "Custom printed t-shirts in white, black and burgundy laid out on a table", None),
    ("Hoodies & Sweatshirts", "Cosy, branded layers for staff, clubs, schools and merch.", "hoodies.webp", "A stack of folded hoodies and sweatshirts in burgundy, grey, cream and black", None),
    ("Personalised Apparel", "Names, numbers and one-off designs. Perfect for gifts and special occasions.", "personalised.webp", "A personalised printed t-shirt folded in a gift box with a red ribbon", "/fun-stuff/"),
    ("Embroidery", "Stitched logos on polos, caps and jackets for a premium finish.", "embroidery.webp", "An embroidery machine stitching an emblem onto a burgundy cap", None),
    ("Team & Event Wear", "Matching kit for sports clubs, events and parties.", "teamwear.webp", "Matching burgundy and white team shirts hanging in a changing room", None),
]

STEPS = [
    ("Give us a call", "Tell us what you need: the garments, quantities, sizes and your logo or idea. Not sure yet? We’ll advise."),
    ("We agree the design", "We’ll go through the design with you so you know exactly how it will look before anything is printed."),
    ("We print & you collect", "Your order is printed or embroidered and we’ll let you know as soon as it’s ready."),
]

# ---------------------------------------------------------------------------
# Area photos: one hero per area, and one per area + topic page
# (files in assets/images/local/, named region-<area>.webp and <area>-<topic>.webp)
# ---------------------------------------------------------------------------
REGION_IMAGES = {
    "colchester": "Three small-business owners outside a shop on a historic high street, wearing custom printed t-shirts, a sweatshirt and an apron",
    "chelmsford": "A café team in matching burgundy printed t-shirts and cream aprons, laughing behind the counter",
    "ipswich": "Three friends on a waterfront quayside with sailing boats behind, wearing a printed hoodie, t-shirt and sweatshirt",
}

LOCAL_IMAGES = {
    ("colchester", "hen-parties"): "A hen party walking arm in arm down a historic Tudor street in matching printed crown t-shirts",
    ("chelmsford", "hen-parties"): "A hen party having a riverside picnic in matching printed cherry t-shirts",
    ("ipswich", "hen-parties"): "A hen party raising cocktails on a marina terrace in matching printed sparkle t-shirts",
    ("colchester", "stag-parties"): "A stag party in a traditional pub wearing matching printed moustache t-shirts",
    ("chelmsford", "stag-parties"): "A stag party on a golf course wearing matching printed golf-flag t-shirts",
    ("ipswich", "stag-parties"): "A stag party on a boat on the estuary wearing matching printed anchor t-shirts",
    ("colchester", "funwear"): "Four friends on a charity fun run past old stone walls, in novelty printed t-shirts",
    ("chelmsford", "funwear"): "A pub quiz team cheering in matching printed lightbulb t-shirts",
    ("ipswich", "funwear"): "Three friends with ice creams by colourful beach huts, in novelty printed t-shirts",
    ("colchester", "workwear"): "Two oyster bar workers on a harbour in branded burgundy polos and aprons",
    ("chelmsford", "workwear"): "A gardening team by their van in branded jackets and printed t-shirts",
    ("ipswich", "workwear"): "Two boatyard workers in a marina wearing branded jackets and embroidered hoodies",
    ("colchester", "fun-stuff"): "A woman at a farmers market carrying a printed strawberry tote bag and wearing a printed cap",
    ("chelmsford", "fun-stuff"): "A dad and daughter baking in matching personalised printed aprons",
    ("ipswich", "fun-stuff"): "A man walking his dog on the seafront with a printed tote bag, cap and dog bandana",
    ("colchester", "baby-showers"): "A mum-to-be at a garden baby shower holding up a printed baby bodysuit",
    ("chelmsford", "baby-showers"): "A flat lay of printed baby bodysuits, socks and a gift box for a baby shower",
    ("ipswich", "baby-showers"): "A baby shower afternoon tea with friends in matching printed t-shirts",
    ("colchester", "toddler-pyjamas"): "Two toddlers opening presents on Christmas morning in matching printed reindeer pyjamas",
    ("chelmsford", "toddler-pyjamas"): "A toddler at bedtime with a book, in printed owl-and-moon pyjamas",
    ("ipswich", "toddler-pyjamas"): "A toddler and sibling in a blanket fort wearing printed whale and lighthouse pyjamas",
}
