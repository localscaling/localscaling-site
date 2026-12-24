"""Industry page content. The results card, the year timeline, and the intent
table are illustrations, not data. Keep them that way.

Industry page content. One dict per industry, rendered by industry_page()
in build_pages.py. To add an industry: copy ACCOUNTANTS, change every value,
append it to PAGES, run the build. Keep every claim qualitative. No stats,
no client names, no results. Timing is three to six months."""

ACCOUNTANTS = {
  "slug": "local-seo-for-accountants",
  "title": "Local SEO for Tax Accountants and CPAs | LocalScaling",
  "meta": "Local SEO for tax accountants, CPAs, and bookkeeping firms. We get your practice into the Google map pack and the search results under it, in the neighborhoods you serve, ahead of tax season. Starting at $1,500/mo.",
  "crumb": "Tax accountants and CPAs",
  "eyebrow": "Local SEO for accountants",
  "h1": "Local SEO for tax accountants and CPAs",
  "lede": "Most people pick an accountant the way they pick a plumber. They search, they glance at the map, they scroll the listings under it, and they call one of the first few. We get your practice into both places in the neighborhoods you serve.",
  "short": "accountants",
  "industry_value": "Accounting or finance",

  "pack_search": "CPA near me",
  "pack_rows": [("Your firm", "Certified public accountant · 0.4 mi"), ("Another firm", "Accountant · 1.1 mi"), ("Another firm", "Tax preparation service · 2.3 mi")],
  "organic_rows": [("Tax accountant and CPA in your city", "yourfirm.com"), ("Top accountants near you", "a directory"), ("Another firm", "anotherfirm.com")],
  "pack_note": "Three spots. Most people never scroll past them.",
  "both_intro": "When someone searches for an accountant, Google shows the map first and the regular results under it. People glance at the map, then scroll to see who else is there. A firm that holds a spot in both gets the call more often than one that holds either alone.",

  "timeline": [(1, 4, "peak", "Phones ring"), (5, 8, "quiet", "Reviews, planning, city pages"), (9, 12, "build", "Profile, pages, listings")],
  "timeline_start": 9,
  "timeline_alt": "A twelve month timeline. Searches peak from January to April. The profile, pages, and listings are built from September to December so they are in place before the peak.",
  "timeline_caption": "The shape of an accountant's year. Google decides who shows up in January based on what it saw in the fall, so the build happens in the fall.",

  "intent": [
    ("CPA near me", "Someone ready to call this week", "Your Google Business Profile"),
    ("small business accountant [city]", "An owner comparing two or three firms", "A service page"),
    ("tax preparer [city]", "A person with a deadline and a shoebox", "A service page and the profile"),
    ("bookkeeping services [city]", "A business tired of doing it themselves", "A service page"),
    ("accountant in [the town next door]", "A neighbor who does not know you exist", "A city page"),
    ("CPA for dentists", "A practice that wants someone who knows their world", "A specialty page"),
  ],

  "why_eyebrow": "Why accounting is different",
  "why_h2": "Referrals built your firm. Search decides who grows it.",
  "why_paragraphs": [
    "Referrals still bring the best clients. They no longer bring enough of them. The person a client refers still looks you up before calling, and the person with no referral goes straight to the map. If you are not in the top three, they call someone who is.",
    "Then there is the calendar. Searches for a tax preparer climb every January and fall away in April. Google decides who shows up in that window months earlier, based on what your profile, your reviews, and your website looked like in the fall.",
    ("pull", "The firms that fill up in March did the work in October."),
    "The last difference is trust. Nobody hands their finances to a name on a map without checking. Your license, your reviews, and a site that explains what you do in plain language carry more weight here than in almost any other local search.",
  ],

  "leaks_h2": "Six things we find on most accounting firm profiles",
  "leaks_intro": "None of them is dramatic. Together they are the difference between page one and nowhere.",
  "leaks": [
    ("The wrong primary category", "Listed as a generic business or financial service instead of accountant, CPA, or tax preparation service. Google can only rank you for what you say you are."),
    ("One page called Services", "Tax prep, bookkeeping, payroll, and business returns all on one page. Google ranks whole pages, so a page that covers four services ranks for none of them."),
    ("Reviews that stop in April", "A burst of reviews at filing time and silence for eight months. Google reads the gap as a business that went quiet."),
    ("An old suite number on the directories", "The firm moved years ago. The old address is still on half the listings Google checks, and the mismatch drags the profile down."),
    ("No page for the towns next door", "You take clients from four cities. Your site mentions one. The other three are searching and finding someone else."),
    ("A site that says contact us", "The person who found you wants to book a consultation. The page gives them a phone number and a form with no reason to fill it in."),
  ],

  "how_h2": "Built around how people find an accountant",
  "how": [
    ("We pick the right category and stick to it", "Google has separate categories for accountant, certified public accountant, tax preparation service, and bookkeeping service. The primary one decides which searches you can win. We choose it for the work you want more of, which is often different from the work you do most."),
    ("We build a page for each service", "You probably do tax preparation, bookkeeping, payroll, business returns, and IRS representation. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map. A single services page ranks for none of them."),
    ("We put your credentials where Google and clients can see them", "Your CPA license, your state board registration, and your firm registration go on the site and on the profile, and they match. It is one of the few trust signals a search engine can check."),
    ("We ask for reviews when clients are happiest", "Right after a return is filed, while the relief is fresh. A follow-up that goes out at that moment turns good work into public proof, and keeps it coming after April."),
    ("We do the work in the right order", "Category and listings first, because everything else sits on them. Then service pages, then city pages, then reviews. Starting with content on a profile that is set up wrong wastes the content."),
    ("We report what you can bank", "Each month you see where you rank across your area, how that moved, and how many people called or booked. Traffic numbers stay off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["business tax accountant", "accountant for self employed", "IRS help near me", "payroll services", "tax planning for small business", "quarterly taxes help", "S corp accountant", "catch up bookkeeping"],
  "specialty_searches": ["accountant for real estate investors", "CPA for dentists", "CPA for contractors", "startup accountant", "nonprofit accounting", "expat tax accountant", "forensic accountant", "multi state tax accountant", "restaurant bookkeeping", "trucking company accountant"],
  "searches_note": "Add your city to any of these and that is the search. The specialty ones have fewer firms competing and better clients behind them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "The right primary category, services listed the way people search for them, and posts through tax season. This is what wins the map."),
    ("Service pages", "One page for each service you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each town you take clients from, so the neighbors can find you too."),
    ("Listings that match", "Your firm name, address, and phone matched across the directories Google checks, including the accounting ones."),
    ("Review generation", "A follow-up that asks right after filing, when clients are relieved, and keeps asking through the year."),
    ("Your website", "Built for local search, with your credentials up front, a way to book, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Who this works for",
  "fit_yes": [
    "A firm with an office, or a defined area you take clients from",
    "One to a handful of partners who want more local clients",
    "You already do good work and have clients who would say so",
    "You can start before tax season, so the work lands in time",
  ],
  "fit_no": [
    "A fully remote firm with no local presence to rank",
    "You need results by this April and it is already February",
    "You want blog posts by the dozen instead of clients",
    "You want the cheapest option. We are not it",
  ],

  "faq": [
    ("We work with clients remotely. Can you still rank us locally?", "Yes, as long as you have a real office address or a defined service area. Google ranks you around that, and remote clients come on top of it."),
    ("How long until we see results?", "Usually three to six months to start seeing big results. For accountants the timing matters more than the length. Start in the fall so the work lands before January."),
    ("We tried SEO before and nothing happened. Why would this be different?", "Most accounting firm SEO is blog posts on a profile that was set up wrong. We fix the category, the listings, and the pages first. That is the part that moves the map, and it is usually the part that was skipped."),
    ("Our website already looks professional. Is that not enough?", "A good looking site and a site that ranks are different things. Google cannot see design. It reads categories, pages, listings, and reviews. Plenty of beautiful firm sites are invisible on the map."),
    ("How do we compete with the big national chains?", "Nobody beats a national chain on the head terms, so we skip them. You win your own city and the specialty searches the chains ignore, which is where the better clients are anyway. A local firm with the right pages beats a national brand on a local search more often than you would think."),
    ("Do you write tax content for our site?", "We write service pages and city pages. We do not give tax advice on your site, and anything technical goes past you before it publishes."),
    ("We have two offices. Does that change things?", "Each office gets its own profile, its own page, and its own reviews. Google treats them as two businesses, so we do too."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Fill your calendar before January.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three firms ranking above you.",
}

DENTISTS = {
  "slug": "local-seo-for-dentists",
  "title": "Local SEO for Dentists and Dental Practices | LocalScaling",
  "meta": "Local SEO for dentists. We get your practice into the Google map pack and the search results under it for the neighborhoods your patients live in, for the services you want more of. Starting at $1,500/mo.",
  "crumb": "Dentists",
  "eyebrow": "Local SEO for dentists",
  "h1": "Local SEO for dentists and dental practices",
  "lede": "A new patient picks a dentist on a phone, in about a minute. They search, look at the map, read a few reviews, and scroll the listings under it. We get your practice into both places for the neighborhoods your patients live in and the services you want more of.",
  "short": "dentists",
  "industry_value": "Dental",
  "you": "Your practice",

  "pack_search": "dentist near me",
  "pack_rows": [("Your practice", "Dentist · 0.6 mi"), ("Another practice", "Dental clinic · 1.3 mi"), ("Another practice", "Cosmetic dentist · 2.1 mi")],
  "organic_rows": [("Family dentist in your city, new patients welcome", "yourpractice.com"), ("Best dentists near you", "a directory"), ("Another practice", "anotherpractice.com")],
  "pack_note": "Three spots. Most patients pick from these.",
  "both_intro": "When someone searches for a dentist, Google shows the map first and the regular results under it. They read the reviews on the map, then scroll to see who has a real website. A practice that holds a spot in both gets the booking more often than one that holds either alone.",

  "timeline": [(1, 2, "peak", "New benefits"), (3, 4, "quiet", "Steady"), (5, 7, "build", "Profile and pages"), (8, 8, "peak", "School"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Benefits rush")],
  "timeline_start": 5,
  "timeline_alt": "A twelve month timeline. New patient searches bump in January and February when insurance benefits reset, in August before school starts, and in November and December when unused benefits are about to expire. The profile and pages are built from May to July so they are in place before the busy stretches.",
  "timeline_caption": "The shape of a dental practice's year. Demand never really stops, but it bumps in August and again when unused benefits expire in December. A build that starts in late spring is in place for both.",

  "intent": [
    ("dentist near me", "Someone new to the area, or in pain, choosing today", "Your Google Business Profile"),
    ("emergency dentist [city]", "A person with a broken tooth who will call the first open office", "A service page and the profile"),
    ("dental implants [city]", "A patient comparing three practices on a big decision", "A service page"),
    ("Invisalign [city]", "An adult who has been thinking about it for a year", "A service page"),
    ("pediatric dentist [city]", "A parent picking for two or three kids at once", "A service page"),
    ("dentist in [the suburb next door]", "A family fifteen minutes away who does not know you exist", "A city page"),
  ],

  "why_eyebrow": "Why dentistry is different",
  "why_h2": "Patients choose from the map, and they choose fast",
  "why_paragraphs": [
    "Most people do not shop for a dentist until something forces them to. A move, a new insurance plan, a cracked tooth on a Saturday. When it happens they open Google Maps, look at the three practices closest to them, and read the reviews. The whole decision takes a minute. If you are not in that map, you are not in the decision.",
    "Reviews carry more weight here than in almost any other local search. Nobody lets a stranger work in their mouth on the strength of a logo. Patients read what other patients said, and Google reads the same reviews to decide who ranks. A practice with recent, specific reviews wins both.",
    ("pull", "A practice that is booked out has no reason to be on page two. Google does not know you are good until your patients say so where it can read it."),
    "Then there is the calendar. Dental demand never fully stops, but it bumps when benefits reset in January, when school is about to start, and when unused benefits are about to expire in December. Google decides who shows up in those weeks based on what your profile, your reviews, and your website looked like months earlier.",
  ],

  "leaks_h2": "Six things we find on most dental practice profiles",
  "leaks_intro": "Each one is small. Together they are the difference between the map and nowhere.",
  "leaks": [
    ("The practice and the dentist competing with each other", "The office has a profile and so does the doctor, with a different name and a different phone. Google cannot tell which one is the business, so it trusts neither."),
    ("A category that undersells you", "Listed as a dental clinic when the searches you want are cosmetic dentist, pediatric dentist, or emergency dental service. Google can only rank you for what you say you are."),
    ("One page called Services", "Cleanings, implants, Invisalign, veneers, and emergencies on one page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("Reviews with no words in them", "Dozens of five star ratings and no text. Patients skip them and Google learns nothing about what you do or where you are."),
    ("An old phone number on the directories", "The practice changed its number or moved down the road years ago. The old details are still on half the listings Google checks, and the mismatch drags the profile down."),
    ("No way to book from the page", "The person who found you at ten at night wants an appointment. The site offers a phone number and office hours, so they book with the practice that had a button."),
  ],

  "how_h2": "Built around how people find a dentist",
  "how": [
    ("We fix the profile before anything else", "One profile for the practice, one for each dentist if it earns its place, and the same name and phone on both. Then the right primary category for the patients you want, the services listed the way people search for them, and photos of the actual office."),
    ("We build a page for each service", "Implants, Invisalign, veneers, crowns, emergencies, kids, sedation. Each one gets its own page, written for the patient searching for it. Those pages are what put you in the results under the map."),
    ("We put your credentials where Google and patients can see them", "Your state dental board license, your degrees, and your memberships go on the site and on the profile, and they match. A patient can check them, and so can a search engine."),
    ("We ask for reviews when patients are happiest", "At the front desk after a good visit, with a text that makes it a two tap job. The ask mentions the service, so the review does too, and Google learns what you are good at."),
    ("We do the work in the right order", "Profile and listings first, because everything else sits on them. Then service pages, then pages for the suburbs you draw from, then reviews. Content on a profile that is set up wrong is content nobody sees."),
    ("We report what you can bank", "Each month you see where you rank across your area for the searches that matter, how that moved, and how many people called or booked. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next patient is typing",
  "searches": ["dentist open Saturday", "dentist that takes my insurance", "teeth cleaning near me", "tooth extraction cost", "dentist accepting new patients", "wisdom teeth removal", "root canal near me", "dental crown same day"],
  "specialty_searches": ["emergency dentist open now", "dental implants", "Invisalign dentist", "pediatric dentist", "sedation dentist", "veneers", "dentures near me", "TMJ dentist", "sleep apnea dentist", "dentist that takes Medicaid", "Spanish speaking dentist", "dentist for anxious patients"],
  "searches_note": "Add your city or suburb to any of these and that is the search. The specialty ones have fewer practices competing and higher case values behind them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "The right primary category, services listed the way patients search for them, photos of the real office, and posts through the busy stretches. This is what wins the map."),
    ("Service pages", "One page for each treatment you want more of, written for the patient typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each suburb or neighborhood you draw patients from, so the families fifteen minutes away can find you too."),
    ("Listings that match", "Your practice name, address, and phone matched across the directories Google checks, including the dental and insurance ones."),
    ("Review generation", "A follow-up that asks after a good visit, mentions the treatment, and keeps asking all year instead of in bursts."),
    ("Your website", "Built for local search, with your credentials up front, online booking, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which practices this is for",
  "fit_yes": [
    "A practice with one office, or a few, and a defined area you draw patients from",
    "One or a handful of dentists who want more of a particular kind of case",
    "You already do good work and have patients who would say so",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "A practice with no fixed address, or one that is about to move",
    "You want new patients next week. That is an ads job",
    "You want blog posts by the dozen instead of patients",
    "You are shopping on price. There are cheaper options and they are not us",
  ],

  "faq": [
    ("We have several dentists. Does each one need a profile?", "Sometimes. Google allows a profile for the practice and one for each practitioner. They help when a dentist is known by name or has a specialty. They hurt when they carry a different phone number or address. We set them up so they support the practice instead of competing with it."),
    ("How long until we see new patients?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("We are already busy. Why would we need this?", "Busy with the wrong cases, or busy this year. A practice that ranks for implants and Invisalign chooses its schedule. A practice that only ranks for its own name fills up with whoever walks in, and that changes the day a chain opens down the road."),
    ("Can we compete with the big dental chains?", "On the map, yes. Google ranks the closest, best reviewed, best described practice, and a chain location is one profile like yours. You win your own neighborhoods and the specialty searches the chains do not bother with."),
    ("Do you write about treatments on our site?", "We write service pages and city pages. Anything clinical goes past you before it publishes, and we make no claims about outcomes."),
    ("What about the reviews we cannot control?", "You reply to every one, and we help you do it without confirming anyone was a patient. A calm reply to a bad review does more for the next reader than five more good ones."),
    ("We are opening a second location. What changes?", "Almost everything doubles. The new office gets its own profile, its own page, and its own reviews from day one, and the two never share a phone number. Google treats them as two businesses, and so do we."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Fill the schedule with the cases you want.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three practices ranking above you.",
}

PLUMBERS = {
  "slug": "local-seo-for-plumbers",
  "title": "Local SEO for Plumbers and Plumbing Companies | LocalScaling",
  "meta": "Local SEO for plumbers. We get your plumbing company into the Google map pack and the search results under it, in the towns your trucks drive to, for the jobs you want more of. Starting at $1,500/mo.",
  "crumb": "Plumbers",
  "eyebrow": "Local SEO for plumbers",
  "h1": "Local SEO for plumbers and plumbing companies",
  "lede": "Most plumbing calls start with a search on a phone, often with water on the floor. People look at the map, tap the first plumber who looks open and trusted, and scroll the listings under it when the job is bigger. We get your company into both places in the towns your trucks already drive to.",
  "short": "plumbers",
  "industry_value": "Plumbing",
  "you": "Your company",

  "pack_search": "plumber near me",
  "pack_rows": [("Your company", "Plumber · 0.7 mi"), ("Another company", "Plumber · 1.5 mi"), ("Another company", "Drainage service · 2.6 mi")],
  "organic_rows": [("Water heater replacement in your town", "yourcompany.com"), ("Plumbers near you", "a directory"), ("Another company", "anothercompany.com")],
  "pack_note": "Three spots. In an emergency, most people call one of these.",
  "both_intro": "When someone searches for a plumber, Google shows the map first and the regular results under it. The person with a burst pipe calls from the map. The person pricing a new water heater or a sewer line scrolls down and reads. A company that holds a spot in both gets the emergency and the big job.",

  "timeline": [(1, 2, "peak", "Cold snaps, heaters"), (3, 5, "quiet", "Remodels, repipes"), (6, 9, "build", "Profile and pages"), (10, 10, "quiet", "Reviews"), (11, 12, "peak", "Holiday drains")],
  "timeline_start": 6,
  "timeline_alt": "A twelve month timeline. Calls climb in January and February with cold snaps and water heater failures, stay steady through spring with remodels and repipes, and climb again in November and December with holiday drains and the first freezes. The profile and pages are built from June to September so they are in place before the winter rush.",
  "timeline_caption": "The shape of a plumber's year in a cold climate. Emergencies never stop, but the winter weeks are the loud ones. A build that starts in summer is in place before the first freeze.",

  "intent": [
    ("plumber near me", "Someone with water on the floor who will call the first number that looks right", "Your Google Business Profile"),
    ("emergency plumber [city]", "A homeowner late at night who wants a person to answer", "The profile and a service page"),
    ("water heater replacement [city]", "A household comparing two or three quotes this week", "A service page"),
    ("sewer line repair [city]", "A big job, and a customer who reads everything before calling", "A service page"),
    ("slab leak detection", "Someone who just found a warm spot on the floor", "A service page"),
    ("plumber in [the town next door]", "A homeowner twenty minutes away who has never heard of you", "A city page"),
  ],

  "why_eyebrow": "Why plumbing is different",
  "why_h2": "Half your calls cannot wait, and the other half shop around",
  "why_paragraphs": [
    "An emergency search is over in a minute. Nobody with a burst pipe reads five websites. They open the map, look for a plumber who is close, open now, and has recent reviews, and they tap call. If you are not one of the first three at that moment, the job goes to someone who is.",
    "The bigger jobs work the other way. A water heater, a repipe, a sewer line, a remodel. The customer takes a day or a week, gets quotes, and reads the sites of the companies they found. That is where the listings under the map carry the weight.",
    ("pull", "The map wins the burst pipe. Your website wins the repipe."),
    "Then there are the ads. Many plumbing searches show paid listings above the map, and they stop the day the budget does. The map and the results under it keep sending calls whether or not you paid this month, and that is the part we build.",
  ],

  "leaks_h2": "Six things we find on most plumbing company profiles",
  "leaks_intro": "Each one looks minor. Together they are why the phone rings for the company down the road.",
  "leaks": [
    ("A service area drawn around the whole state", "Or a home address showing on the map when the business runs from trucks. Google ranks you around a real place, and a service area that claims everywhere reaches nowhere in particular."),
    ("Hours that do not match the phone", "The profile says open 24 hours and the phone goes to voicemail at night, or it says closed when you do take emergency calls. Both lose the job, and the first one earns bad reviews."),
    ("One page called Services", "Drains, water heaters, leaks, sewer lines, and gas lines on one page. Google ranks whole pages, so a page about every job ranks for none of them."),
    ("Stock photos of someone else's van", "Customers want to see the truck that will park in their driveway. A profile with real photos of your crew and your work gets chosen over one with none."),
    ("A different phone number on every directory", "Old ad tracking numbers and a line from before the move, scattered across the listings Google checks. The mismatch drags the profile down."),
    ("Reviews that stopped when the office manager left", "Someone used to ask. Nobody does now. Google reads the gap as a business that went quiet, and so do customers."),
  ],

  "how_h2": "Built around how people find a plumber",
  "how": [
    ("We set up the service area the way Google expects", "Most plumbing companies work from trucks, so the profile is set up as a service area business, the address is handled correctly, and the towns listed are the ones you really drive to."),
    ("We pick the categories that match the work", "Plumber is the primary. Secondary categories such as drainage service, septic system service, or gas installation service go on only when they are a real part of the business that a customer could hire on its own."),
    ("We build a page for each job", "Water heaters, drain clearing, leak detection, sewer lines, repipes, gas lines. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map, and they bring the bigger tickets."),
    ("We make calling you the easiest thing on the page", "A call button at the top on a phone, hours that are true, and your license number where your state issues one. The person in a hurry should be able to call in one tap."),
    ("We ask for reviews at the truck", "The tech asks before leaving, while the customer is still relieved, and a text follows with a link that names the job. The review mentions the work, so Google learns what you do and where you do it."),
    ("We report calls", "Each month you see where you rank across your service area, how that moved, and how many people called. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["plumber open now", "leaking pipe repair", "toilet repair near me", "garbage disposal installation", "low water pressure fix", "water heater not working", "clogged kitchen sink", "sump pump replacement"],
  "specialty_searches": ["tankless water heater installation", "sewer camera inspection", "hydro jetting", "slab leak detection", "whole house repipe", "gas line installation", "water softener installation", "backflow testing", "trenchless sewer repair", "well pump repair", "commercial plumber", "bathroom remodel plumbing"],
  "searches_note": "Add your town to any of these and that is the search. The specialty ones have fewer plumbers competing and bigger tickets behind them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "A service area set up correctly, the right categories, true hours, real photos of your crew, and posts through the busy weeks. This is what wins the map."),
    ("Service pages", "One page for each job you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each town your trucks cover, so the homeowners twenty minutes away can find you too."),
    ("Listings that match", "One name, one address, and one phone number across the directories Google checks, including the home service ones."),
    ("Review generation", "A text that goes out after every job, sent while the tech is still on site, that names the work and keeps coming all year."),
    ("Your website", "Built for local search, with a call button up top, your license where it applies, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which plumbing companies this is for",
  "fit_yes": [
    "A shop with trucks on the road and a defined area you serve",
    "One truck or a small fleet, with room for more work",
    "Someone answers the phone when it rings, day or night",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You are booked solid and cannot take more calls",
    "You want the phone ringing this week. That is an ads job",
    "You want to rank in towns your trucks will not drive to",
    "You want blog posts by the dozen instead of booked jobs",
  ],

  "faq": [
    ("We work out of our trucks with no storefront. Can we still show on the map?", "Yes. Google calls that a service area business. The profile is set up around where you work, your home address stays hidden, and you rank around the area you serve."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("Should we stop paying for ads?", "Keep them running while this builds, if they pay for themselves. Ads stop the day the budget does. Once the map and your pages are bringing calls, you can decide how much ad spend you still need, and we show you the numbers to decide with."),
    ("We only want the bigger jobs. Can you do that?", "Yes, within reason. The categories and pages decide which searches you win, so we build more around water heaters, sewer lines, and repipes if that is the work you want. You will still get some drain calls, and they turn into the big jobs later."),
    ("Can we compete with the big franchise brands?", "On the map, yes. A franchise location is one profile like yours, and Google ranks the closest, best reviewed, best described plumber. You win your own towns and the specialty searches the franchises do not bother with."),
    ("Do we need a profile for every town we cover?", "No. One profile for each real, staffed location. The other towns are covered by your service area and a page for each one. A fake address for a second profile is the quickest way to lose the first one."),
    ("Do you write about plumbing on our site?", "We write the service pages and city pages. Anything technical goes past you before it publishes, and we make no promises about prices or arrival times you have not set."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the plumber they call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three plumbers ranking above you.",
}

VETERINARIANS = {
  "slug": "local-seo-for-veterinarians",
  "title": "Local SEO for Veterinarians and Animal Hospitals | LocalScaling",
  "meta": "Local SEO for veterinarians. We get your clinic or animal hospital into the Google map pack and the search results under it, in the neighborhoods your clients live in, for the care you want more of. Starting at $1,500/mo.",
  "crumb": "Veterinarians",
  "eyebrow": "Local SEO for veterinarians",
  "h1": "Local SEO for veterinarians and animal hospitals",
  "lede": "A pet owner picks a vet the way they pick most things now. They search on a phone, look at the map, read what other owners said, and check the clinics listed under it. We get your practice into both places for the neighborhoods your clients live in and the care you want to do more of.",
  "short": "veterinarians",
  "industry_value": "Veterinary",
  "you": "Your clinic",

  "pack_search": "vet near me",
  "pack_rows": [("Your clinic", "Animal hospital · 0.8 mi"), ("Another clinic", "Veterinarian · 1.4 mi"), ("Another clinic", "Emergency veterinarian service · 3.2 mi")],
  "organic_rows": [("Dog and cat dental cleanings in your city", "yourclinic.com"), ("Best vets near you", "a directory"), ("Another clinic", "anotherclinic.com")],
  "pack_note": "Three spots. A worried owner usually calls one of these.",
  "both_intro": "When someone searches for a vet, Google shows the map first and the regular results under it. The owner with a sick dog calls from the map. The owner choosing a clinic for a new kitten, or pricing a dental cleaning, scrolls down and reads. A practice that holds a spot in both gets the first visit and keeps the client.",

  "timeline": [(1, 2, "build", "Profile and pages"), (3, 5, "peak", "Puppies, kittens, fleas"), (6, 8, "peak", "Boarding and travel"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Holidays")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. New client searches climb in spring with new puppies and kittens and the start of flea and tick season, stay busy through summer with boarding and travel vaccines, ease in the fall, and climb again in November and December with holiday emergencies. The profile and pages are built in January and February so they are in place before spring.",
  "timeline_caption": "The shape of a small animal practice's year. Pets get sick in every month, but spring and summer bring the new clients. A build that starts in winter is ready when they arrive.",

  "intent": [
    ("vet near me", "Someone with a new puppy or a new address, choosing a clinic this week", "Your Google Business Profile"),
    ("emergency vet open now", "An owner whose dog ate something at nine at night", "The profile, with true hours"),
    ("cat vet [city]", "A cat owner who wants a calmer visit than the last one", "A service page"),
    ("dog dental cleaning [city]", "An owner comparing what a few clinics charge and include", "A service page"),
    ("exotic vet [city]", "A rabbit, bird, or reptile owner with few clinics to pick from", "A service page"),
    ("vet in [the neighborhood next door]", "A family ten minutes away who drives past your sign and has never called", "A city page"),
  ],

  "why_eyebrow": "Why veterinary care is different",
  "why_h2": "A new client can mean years of visits",
  "why_paragraphs": [
    "People go looking for a vet at a few moments. A new puppy, a move, a pet that stopped eating, a clinic that closed or changed hands. In every one of them they open the map, look at the closest few, and read the reviews. The client who picks you then may stay for the whole life of the pet, and the next one after that.",
    "Owners read reviews for different things than most customers do. They want to know how the staff treated a scared animal, whether the vet explained the bill, and how the clinic handled a hard day. Google reads the same reviews to decide who ranks. A clinic with recent, specific reviews wins on both counts.",
    ("pull", "The owner with a sick pet at night calls whoever the map says is open. Make sure the map is telling the truth about you."),
    "Emergencies are the other half. Some searches happen after hours, and the owner needs to know at a glance who is open and who is not. A clinic with honest hours and a clear note about where to go after closing earns trust even from people it cannot see that night.",
  ],

  "leaks_h2": "Six things we find on most veterinary profiles",
  "leaks_intro": "None of them look serious on their own. Together they send new clients to the clinic down the road.",
  "leaks": [
    ("An emergency category on a clinic that closes at six", "It brings calls at midnight you cannot take, and the owners who drove over leave angry reviews. List the categories that match the care you really give, and nothing more."),
    ("Hours with no word about after hours", "The profile says closed and stops there. An owner in a panic wants to know where to go, and the clinic that tells them is the one they remember."),
    ("One page called Services", "Wellness exams, vaccines, dentals, surgery, and senior care on one page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("Stock photos of a golden retriever", "Owners want to see the lobby, the exam rooms, and the people who will hold their pet. Real photos get chosen over pictures from a stock library."),
    ("An old name still on the directories", "The practice was bought, renamed, or moved, and the old details are still on half the listings Google checks. The mismatch drags the profile down."),
    ("Reviews nobody answered", "Some of the most read reviews for a vet are about cost or about losing a pet. A calm reply, with no details from the visit, shows the next owner how you treat people."),
  ],

  "how_h2": "Built around how owners find a vet",
  "how": [
    ("We fix the profile before anything else", "The right primary category, which is usually Veterinarian or Animal hospital, and secondary ones such as Emergency veterinarian service only when you really provide it. Then true hours, an after hours note, the services owners search for, and photos of your real clinic."),
    ("We build a page for each kind of care", "Wellness and vaccines, dental cleanings, surgery, senior pets, cats, exotics. Each one gets its own page, written for the owner searching for it. Those pages are what put you in the results under the map."),
    ("We show the things owners check", "Your vets, their state licenses, and any accreditation or certification you hold, such as AAHA or Fear Free, go on the site and on the profile, and they match."),
    ("We ask for reviews after the good visits", "The front desk asks at checkout after a wellness visit or a pet that went home better, and a text follows with a link. We never ask after a hard visit."),
    ("We do the work in the right order", "Profile and listings first, because everything else sits on them. Then service pages, then pages for the neighborhoods you draw from, then reviews."),
    ("We report new clients", "Each month you see where you rank across your area for the searches that matter, how that moved, and how many people called or booked. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["vet open Saturday", "vet accepting new patients", "puppy shots near me", "cat vaccinations near me", "spay and neuter near me", "dog limping should I go to the vet", "pet microchip near me", "senior dog checkup"],
  "specialty_searches": ["emergency vet open now", "urgent care vet", "exotic vet", "rabbit vet", "avian vet", "reptile vet", "cat only vet", "dog dental cleaning", "fear free vet", "mobile vet", "in home pet euthanasia", "TPLO surgery"],
  "searches_note": "Add your city or neighborhood to any of these and that is the search. The specialty ones have fewer clinics competing for them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your care, true hours with an after hours note, the services owners search for, and real photos of your clinic. This is what wins the map."),
    ("Service pages", "One page for each kind of care you want more of, written for the owner typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each neighborhood or suburb you draw clients from, so the owners ten minutes away can find you too."),
    ("Listings that match", "Your clinic name, address, and phone matched across the directories Google checks, including the pet and veterinary ones."),
    ("Review generation", "A follow-up after the good visits that names the pet's care and keeps asking all year instead of in bursts."),
    ("Your website", "Built for local search, with your vets up front, online booking, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which practices this is for",
  "fit_yes": [
    "A clinic or animal hospital with a fixed address, or a mobile practice with a defined area",
    "One or a handful of vets with room in the schedule for new clients",
    "You already give good care and have owners who would say so",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You are closed to new clients and plan to stay that way",
    "You want the phones busy next week. That is an ads job",
    "You want blog posts by the dozen instead of new clients",
    "You are shopping on price. There are cheaper options and they are not us",
  ],

  "faq": [
    ("Should we list ourselves as an emergency vet?", "Only if you see emergencies when owners need you to. The category brings calls at every hour, and a clinic that cannot take them earns bad reviews. If you see urgent cases during the day, we say that on the profile and on a page instead."),
    ("How long until we see new clients?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("Our vets are booked weeks out. Why would we need this?", "Busy with what, and for how long. A clinic that ranks for dentals, surgery, or cats chooses the work it fills the schedule with. A clinic that only ranks for its own name fills up with whoever calls, and that changes the day a new hospital opens nearby."),
    ("Can we compete with the corporate groups?", "On the map, yes. A group hospital is one profile like yours, and Google ranks the closest, best reviewed, best described clinic. You win your own neighborhoods and the specialty searches the big groups do not bother with."),
    ("We are a mobile vet. Can we still show on the map?", "Yes. Google calls that a service area business. The profile is set up around where you travel, your home address stays hidden, and you rank around the area you serve."),
    ("How do we answer a review about a pet that died?", "Kindly and briefly, with no details from the visit. We help you write replies that thank the owner and invite them to call. The next owner reading it cares more about the reply than the review."),
    ("Do you write about pet health on our site?", "We write service pages and city pages. Anything medical goes past your vets before it publishes, and we make no claims about outcomes."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the vet they find first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three clinics ranking above you.",
}

HVAC = {
  "slug": "local-seo-for-hvac-contractors",
  "title": "Local SEO for HVAC Contractors and Companies | LocalScaling",
  "meta": "Local SEO for HVAC contractors. We get your heating and air company into the Google map pack and the search results under it, in the towns you serve, for the repairs and replacements you want more of. Starting at $1,500/mo.",
  "crumb": "HVAC contractors",
  "eyebrow": "Local SEO for HVAC contractors",
  "h1": "Local SEO for HVAC contractors",
  "lede": "When the air stops blowing cold or the house will not warm up, people search on a phone and call someone from the map. When it is time to replace the whole system, they scroll the listings under it and read. We get your company into both places in the towns you already serve.",
  "short": "heating and air companies",
  "industry_value": "HVAC",
  "you": "Your company",

  "pack_search": "ac repair near me",
  "pack_rows": [("Your company", "HVAC contractor · 0.9 mi"), ("Another company", "Air conditioning repair service · 1.8 mi"), ("Another company", "Heating contractor · 3.1 mi")],
  "organic_rows": [("Heat pump installation in your town", "yourcompany.com"), ("Best HVAC companies near you", "a directory"), ("Another company", "anothercompany.com")],
  "pack_note": "Three spots. On the hottest day of the year, most people call one of these.",
  "both_intro": "When someone searches for heating or air, Google shows the map first and the regular results under it. The family with no cooling in July calls from the map. The homeowner pricing a new system reads the sites under it for a week before calling anyone. A company that holds a spot in both gets the repair and the replacement that follows it.",

  "timeline": [(1, 2, "peak", "No heat calls"), (3, 4, "build", "Profile and pages"), (5, 8, "peak", "No cool calls"), (9, 10, "quiet", "Tune-ups, reviews"), (11, 12, "peak", "First cold snaps")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. Calls climb in January and February with furnace and heat pump failures, ease in March and April, climb again from May to August when air conditioners fail in the heat, ease in September and October with tune-ups, and climb again in November and December with the first cold snaps. The profile and pages are built in March and April so they are in place before the summer rush.",
  "timeline_caption": "The shape of an HVAC company's year in most of the country. Two busy seasons with quiet weeks between them. The quiet weeks are when the work that wins the next rush gets done.",

  "intent": [
    ("ac repair near me", "Someone sweating in their own living room who will call the first number that looks right", "Your Google Business Profile"),
    ("furnace not working [city]", "A family on a cold night who wants a person to answer", "The profile and a service page"),
    ("ac replacement cost [city]", "A homeowner comparing quotes on a large purchase, over days", "A service page"),
    ("heat pump installation [city]", "Someone who has read about heat pumps and wants a company that knows them", "A service page"),
    ("ductless mini split [city]", "A household cooling one room, an addition, or a garage", "A service page"),
    ("hvac company in [the town next door]", "A homeowner twenty minutes away who has never heard of you", "A city page"),
  ],

  "why_eyebrow": "Why HVAC is different",
  "why_h2": "Two busy seasons, and the big job comes after the repair",
  "why_paragraphs": [
    "Heating and air has two rushes. Air conditioners fail in the first long heat wave, and furnaces and heat pumps fail in the first hard freeze. In both, everyone searches in the same few days, and the companies already on the map take the calls. Google decides who is there from what your profile and site looked like weeks before.",
    "The repair call is often the start of a bigger decision. The tech says the system is old, and the homeowner starts reading about replacement, heat pumps, and what a new unit costs. They search again, and this time they read the sites under the map before they call anyone. The company whose pages answered their questions gets the quote.",
    ("pull", "The map wins the service call. Your website wins the new system."),
    "Then there is the quiet time between seasons. It is when tune-ups and maintenance plans get sold, and it is when the profile, the pages, and the review push get built. The companies that use those weeks well are the ones on the map when the phones light up.",
  ],

  "leaks_h2": "Six things we find on most HVAC company profiles",
  "leaks_intro": "Each one looks small. Together they are why the phone rings for the company across town.",
  "leaks": [
    ("Only one category, or a pile of wrong ones", "HVAC contractor with nothing under it, or categories for work the company does not do. The secondary categories should match the jobs you really take, and nothing more."),
    ("A service area drawn around half the state", "Google ranks you around a real place. A service area that claims every county reaches none of them well, and a home address showing on the map when you run from trucks causes problems of its own."),
    ("One page for heating and one for cooling", "Repairs, replacements, heat pumps, mini splits, duct work, and tune-ups squeezed onto two pages. Google ranks whole pages, so a page about everything ranks for nothing in particular."),
    ("Hours that say 24/7 when nobody answers", "The profile promises emergency service and the phone goes to voicemail at night. That loses the job and earns a bad review from someone who was already hot or cold."),
    ("A different phone number on every directory", "Old tracking lines, a number from before the rebrand, a line from a lead service. The mismatch across the listings Google checks drags the profile down."),
    ("Reviews that come in with the weather", "Plenty in July, none in October. Google reads a long gap as a business that went quiet, and so do customers who check the dates."),
  ],

  "how_h2": "Built around how people find heating and air",
  "how": [
    ("We set up the categories and service area", "HVAC contractor is usually the primary. Secondary categories such as Air conditioning repair service, Heating contractor, Furnace repair service, or Air duct cleaning service go on only when they are a real part of the work. The service area covers the towns you actually drive to."),
    ("We build a page for each job", "AC repair, furnace repair, system replacement, heat pumps, mini splits, duct work, and maintenance plans. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map, and they bring the replacements."),
    ("We answer the replacement questions", "What a new system involves, how long it takes, what financing you offer, and the brands you install. Only what is true for your company, and no prices you have not set. The homeowner reading for a week should find the answers on your site."),
    ("We show what can be checked", "Your license number where your state issues one, and any certifications or dealer programs you really hold. They go on the site and the profile, and they match."),
    ("We keep reviews coming in both seasons", "The tech asks before leaving, and a text follows with a link that names the job. We keep it going through the tune-up months so the reviews never stop."),
    ("We report calls", "Each month you see where you rank across your service area, how that moved, and how many people called. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["ac not blowing cold", "furnace blowing cold air", "hvac repair open now", "ac unit making noise", "thermostat not working", "heater repair near me", "ac tune up near me", "air conditioner leaking water"],
  "specialty_searches": ["heat pump installation", "ductless mini split installation", "ac replacement", "furnace replacement", "dual fuel system", "duct replacement", "zoning system installation", "indoor air quality", "whole house dehumidifier", "commercial hvac service", "rooftop unit repair", "hvac maintenance plan"],
  "searches_note": "Add your town to any of these and that is the search. The specialty ones have fewer companies competing and bigger tickets behind them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your work, a service area set up correctly, true hours, real photos of your crew and installs, and posts through both seasons. This is what wins the map."),
    ("Service pages", "One page for each job you want more of, from repairs to full replacements, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each town your trucks cover, so the homeowners twenty minutes away can find you too."),
    ("Listings that match", "One name, one address, and one phone number across the directories Google checks, including the home service ones."),
    ("Review generation", "A text after every job that names the work, sent while the tech is still there, all year round."),
    ("Your website", "Built for local search, with a call button up top, your license where it applies, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which HVAC companies this is for",
  "fit_yes": [
    "A residential or light commercial shop with a defined area you serve",
    "A few trucks or a growing fleet, with room for more installs",
    "Someone answers the phone in the busy weeks",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You are booked through the season and cannot take more work",
    "You want the phone ringing this week. That is an ads job",
    "You want to rank in towns your trucks will not drive to",
    "You want blog posts by the dozen instead of booked jobs",
  ],

  "faq": [
    ("When should we start?", "In the quiet weeks before your busy season. Rankings in July come from work done in spring, and rankings in January come from work done in the fall. Any month is fine to begin, and the plan is timed to your next rush."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("We want more replacements and fewer service calls. Can you do that?", "Partly. The pages and categories decide which searches you win, so we build more around replacements, heat pumps, and mini splits. Service calls still come, and many of them turn into replacements later."),
    ("Should we stop paying for ads?", "Keep them running while this builds, if they pay for themselves. Ads stop the day the budget does. Once the map and your pages bring calls on their own, you decide how much ad spend you still need, and we show you the numbers to decide with."),
    ("Can we compete with the big franchise brands?", "On the map, yes. A franchise location is one profile like yours, and Google ranks the closest, best reviewed, best described company. You win your own towns and the specialty searches the franchises skip."),
    ("We work from trucks with no showroom. Can we still show on the map?", "Yes. Google calls that a service area business. The profile is set up around where you work, your home address stays hidden, and you rank around the area you serve."),
    ("Do you write about HVAC on our site?", "We write the service pages and city pages. Anything technical goes past you before it publishes, and nothing about prices, rebates, or arrival times goes up unless you have set it."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the HVAC company they call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three companies ranking above you.",
}

ROOFERS = {
  "slug": "local-seo-for-roofers",
  "title": "Local SEO for Roofers and Roofing Companies | LocalScaling",
  "meta": "Local SEO for roofers. We get your roofing company into the Google map pack and the search results under it, in the towns you serve, for the repairs and replacements you want more of. Starting at $1,500/mo.",
  "crumb": "Roofers",
  "eyebrow": "Local SEO for roofers",
  "h1": "Local SEO for roofers and roofing companies",
  "lede": "A homeowner with water coming through the ceiling searches on a phone and calls someone from the map. A homeowner pricing a new roof reads the sites under it for weeks. We get your company into both places in the towns you already work.",
  "short": "roofing companies",
  "industry_value": "Roofing",
  "you": "Your company",

  "pack_search": "roof repair near me",
  "pack_rows": [("Your company", "Roofing contractor · 1.1 mi"), ("Another company", "Roofing contractor · 2.0 mi"), ("Another company", "Roofing contractor · 3.5 mi")],
  "organic_rows": [("Roof replacement in your town, free inspection", "yourcompany.com"), ("Best roofers near you", "a directory"), ("Another company", "anothercompany.com")],
  "pack_note": "Three spots. The morning after a storm, most homeowners call one of these.",
  "both_intro": "When someone searches for a roofer, Google shows the map first and the regular results under it. The homeowner with a leak calls from the map. The one replacing a whole roof reads the sites under it, checks the reviews, and asks for a few quotes. A company that holds a spot in both gets the repair and the replacement.",

  "timeline": [(1, 2, "build", "Profile and pages"), (3, 6, "peak", "Spring storms"), (7, 8, "peak", "Replacements"), (9, 10, "peak", "Before the cold"), (11, 12, "quiet", "Reviews, planning")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. Leak and storm calls climb from March to June, replacements keep crews busy through July and August, homeowners rush to finish work in September and October before the weather turns, and November and December are quieter, the time for reviews and planning. The profile and pages are built in January and February so they are in place before spring.",
  "timeline_caption": "The shape of a roofing company's year in much of the country. Storm timing changes by region, and warm states stay busier in winter. The slow weeks are when the work that wins the next season gets done.",

  "intent": [
    ("roof repair near me", "Someone with a drip in the hallway who wants a person on the roof soon", "Your Google Business Profile"),
    ("roof leak repair [city]", "A homeowner who found a stain on the ceiling after the last rain", "The profile and a service page"),
    ("roof replacement cost [city]", "A homeowner comparing quotes on one of the biggest bills a house brings", "A service page"),
    ("storm damage roof inspection [city]", "Someone whose neighbors are getting new roofs after a storm", "A service page"),
    ("metal roofing contractor [city]", "A homeowner who already knows the material they want", "A service page"),
    ("roofer in [the town next door]", "A homeowner twenty minutes away who has never heard of you", "A city page"),
  ],

  "why_eyebrow": "Why roofing is different",
  "why_h2": "Few jobs, big tickets, and a lot of trucks after every storm",
  "why_paragraphs": [
    "Most homeowners hire a roofer a few times in their life. They have no one to call, so they search, and they look hard at who they are letting onto the house. They read the reviews, check whether the company is local, and look for a license and real photos of real roofs.",
    "Storms change everything for a week. After hail or high wind, trucks from out of town arrive and knock on every door, and homeowners get wary of anyone they cannot look up. The local company with years of reviews, a real address, and pages about the neighborhoods it works in is the one people trust. Google decides who shows up from what the profile and site looked like before the storm.",
    ("pull", "The map wins the leak. Your website wins the new roof."),
    "Replacement is a long decision. The homeowner reads about materials, asks about insurance, and gets three quotes. They search again and again, and the company whose pages answer their questions is usually one of the three they call.",
  ],

  "leaks_h2": "Six things we find on most roofing company profiles",
  "leaks_intro": "Each one looks small. Together they hand the job to the roofer across town.",
  "leaks": [
    ("Categories for work the company does not do", "Roofing contractor is right. A pile of extras for siding, gutters, and solar when the crew only does roofs confuses Google about what you are."),
    ("A service area that covers three states", "Storm work pulls crews far from home, and the service area grows with it. Google ranks you around a real place, and a giant area reaches none of it well."),
    ("One page called Services", "Repairs, replacements, inspections, metal, tile, flat roofs, and gutters on one page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("Photos from a stock library", "A homeowner wants to see your crew, your trucks, and roofs you finished nearby. Real job photos get chosen over pictures anyone could buy."),
    ("A different name on every directory", "The old company name, a new LLC, a number from a lead service. The mismatch across the listings Google checks drags the profile down."),
    ("Reviews that stop after storm season", "A burst of reviews one spring and nothing since. Google reads the gap as a business that went quiet, and so do homeowners who check the dates."),
  ],

  "how_h2": "Built around how people find a roofer",
  "how": [
    ("We set up the categories and service area", "Roofing contractor is the primary. Secondary categories such as Gutter service, Siding contractor, or Skylight contractor go on only when they are a real part of the work. Repairs, replacements, and inspections go in as services. The service area covers the towns you actually drive to."),
    ("We build a page for each job", "Leak repair, full replacement, storm inspections, metal, tile, shingle, and flat roofs. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map."),
    ("We answer the replacement questions", "What a new roof involves, how long it takes, how insurance claims usually work, the warranties you offer, and the materials you install. Only what is true for your company, and no prices you have not set."),
    ("We show you are the local roofer", "Your license where your state issues one, your real address or service area, and photos of finished roofs in named towns. They go on the site and the profile, and they match."),
    ("We keep reviews coming all year", "The crew lead asks when the job is done, and a text follows with a link that names the work. It keeps going after storm season so the reviews never stop."),
    ("We report calls", "Each month you see where you rank across your service area, how that moved, and how many people called. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["roof leaking in rain", "missing shingles after wind", "roof inspection near me", "emergency roof tarp", "roofer free estimate", "roof repair open Saturday", "water stain on ceiling roof", "gutter repair near me"],
  "specialty_searches": ["metal roof installation", "tile roof repair", "flat roof repair", "TPO roofing contractor", "cedar shake roof", "slate roof repair", "skylight leak repair", "roof replacement financing", "hail damage roof inspection", "insurance claim roofer", "commercial roofing contractor", "solar panel roof repair"],
  "searches_note": "Add your town to any of these and that is the search. The specialty ones have fewer roofers competing and bigger jobs behind them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your work, a service area set up correctly, true hours, real photos of your crews and finished roofs, and posts all year. This is what wins the map."),
    ("Service pages", "One page for each job you want more of, from leak repairs to full replacements, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each town your crews cover, so the homeowners twenty minutes away can find you too."),
    ("Listings that match", "One name, one address, and one phone number across the directories Google checks, including the home service ones."),
    ("Review generation", "A text after every job that names the work, sent while the crew is still on site, all year round."),
    ("Your website", "Built for local search, with a call button up top, your license where it applies, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which roofing companies this is for",
  "fit_yes": [
    "A residential or light commercial roofer with a home base and a defined area",
    "One crew or several, with room on the schedule for more jobs",
    "You want to be the roofer people trust between storms too",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You follow storms from state to state and never stay",
    "You want the phone ringing this week. That is an ads job",
    "You want to rank in towns your crews will not drive to",
    "You want blog posts by the dozen instead of signed jobs",
  ],

  "faq": [
    ("Every roofer shows up after a storm. How do we stand out?", "By being ready before it hits. Recent reviews, true hours, real photos of your crews, and a page for each town are what Google and homeowners have to go on when the searches spike. None of it can be built the morning after."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("We want more replacements and fewer small repairs. Can you do that?", "Partly. The pages and categories decide which searches you win, so we build more around replacements, metal, and tile if that is the work you want. Repair calls still come, and some of them turn into new roofs."),
    ("We buy leads now. Should we stop?", "Keep buying them while this builds, if they pay for themselves. A shared lead goes to several roofers at once. A call from your own profile goes to you. Once those calls come in, you decide how many leads you still need, and we show you the numbers to decide with."),
    ("We work from a yard with no showroom. Can we still show on the map?", "Yes. If customers do not come to you, Google calls that a service area business. The profile is set up around where you work, your home address stays hidden, and you rank around the area you serve."),
    ("Do we need a profile for every town we cover?", "No. One profile for each real, staffed location. The other towns are covered by your service area and a page for each one. A fake address for a second profile is the quickest way to lose the first one."),
    ("Do you write about roofing and insurance on our site?", "We write the service pages and city pages. Anything technical goes past you before it publishes, and nothing about prices, warranties, or insurance goes up unless you have confirmed it."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the roofer they call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three roofers ranking above you.",
}

PERSONAL_INJURY = {
  "slug": "local-seo-for-personal-injury-lawyers",
  "title": "Local SEO for Personal Injury Lawyers | LocalScaling",
  "meta": "Local SEO for personal injury lawyers. We get your firm into the Google map pack and the search results under it, in the cities you serve, for the cases you want more of. Starting at $1,500/mo.",
  "crumb": "Personal injury lawyers",
  "eyebrow": "Local SEO for personal injury lawyers",
  "h1": "Local SEO for personal injury lawyers",
  "lede": "Someone who was hit on the way to work searches on a phone and calls a firm from the map. Someone still deciding whether they even need a lawyer reads the pages under it for days. We get your firm into both places in the cities you already serve.",
  "short": "personal injury firms",
  "industry_value": "Legal",
  "you": "Your firm",

  "pack_search": "car accident lawyer near me",
  "pack_rows": [("Your firm", "Personal injury attorney · 0.8 mi"), ("Another firm", "Personal injury attorney · 1.9 mi"), ("Another firm", "Lawyer · 2.6 mi")],
  "organic_rows": [("Car accident lawyer in your city", "yourfirm.com"), ("Best injury lawyers near you", "a directory"), ("Another firm", "anotherfirm.com")],
  "pack_note": "Three spots. Someone calling from a tow lot rarely scrolls past them.",
  "both_intro": "When someone searches for an injury lawyer, Google shows the map first and the regular results under it. The person who was just hurt calls from the map. The person who is unsure reads the sites under it, checks the reviews, and calls the firm whose pages answered their questions. A firm that holds a spot in both gets both calls.",

  "timeline": [(1, 2, "peak", "Ice, falls, crashes"), (3, 4, "build", "Profile and pages"), (5, 8, "peak", "Road trips, motorcycles"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Holiday travel")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. In a cold climate, icy roads and sidewalks bring crashes and falls in January and February, summer brings more driving and motorcycle season from May to August, September and October are steadier, and holiday travel fills November and December. The profile and pages are built in March and April so they are in place before summer.",
  "timeline_caption": "The shape of an injury firm's year in a cold climate. Accidents happen in every month, so the build can start any time. Spring is a good moment to have the profile and pages ready before the summer roads fill up.",

  "intent": [
    ("car accident lawyer near me", "Someone who was hit yesterday and wants to talk to a person today", "Your Google Business Profile"),
    ("truck accident attorney [city]", "A family facing a serious case and a trucking company's insurer", "A service page"),
    ("slip and fall lawyer [city]", "Someone hurt on a wet store floor or an icy sidewalk who is not sure they have a case", "A service page"),
    ("do I need a lawyer after a car accident", "A person still deciding whether to call anyone", "A plain answer page"),
    ("abogado de accidentes [city]", "A Spanish speaker who wants a lawyer they can talk to in their own language", "A Spanish page, if your firm speaks it"),
    ("injury lawyer in [the town next door]", "Someone hurt across the county who has never heard of you", "A city page"),
  ],

  "why_eyebrow": "Why injury law is different",
  "why_h2": "Every firm in town wants the same call",
  "why_paragraphs": [
    "Personal injury is one of the most crowded local searches there is. Billboard firms, national referral networks, and lead sellers all chase the same few words. The map is where a local firm with a real office and real reviews gets to stand next to them.",
    "Most people hire an injury lawyer once in their life, if ever. They are hurt, they are dealing with an insurer, and they are not sure they have a case. They read reviews for how a firm treated people, how fast it called back, and whether anyone explained things plainly.",
    ("pull", "Someone who was just hurt calls from the map. Someone who is still deciding reads the pages under it."),
    "The rules are tighter, too. Every state bar has rules about how lawyers advertise, and some states limit words like specialist or expert. Google has its own rules about firm names and attorney profiles. A campaign that ignores either one puts the firm at risk, so we write inside both and an attorney at your firm approves every page.",
  ],

  "leaks_h2": "Six things we find on most injury firm profiles",
  "leaks_intro": "Each one looks small. Together they hand the case to the firm across town.",
  "leaks": [
    ("Lawyer as the primary category", "Google has a category called Personal injury attorney. A firm that only picked Lawyer is telling Google less about what it does than the firm above it."),
    ("Keywords added to the firm name", "Car Accident Lawyer tacked onto the name breaks Google's rules. Competitors report it, and the edit or suspension that follows costs more than the name ever earned."),
    ("One page for every kind of case", "Car crashes, trucks, dog bites, and falls on a single practice areas page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("Attorney profiles set up wrong", "Google allows a profile for a lawyer who meets clients, and it has rules for how one is named. Set up badly, those profiles compete with the firm's own listing."),
    ("A different name on every directory", "Partners join and leave, and the firm name changes with them. The old name and old number keep living on the directories Google checks, and the mismatch drags the profile down."),
    ("Calls that go to voicemail", "Accidents happen at night and on weekends. A profile that ranks and a phone nobody answers sends the case to the next firm on the map."),
  ],

  "how_h2": "Built around how people find an injury lawyer",
  "how": [
    ("We set up the categories and the profile", "Personal injury attorney is the primary. Secondary categories such as Law firm or Civil law attorney go on only when they fit the work. Your case types go in as services, and your hours say when someone will actually answer."),
    ("We build a page for each kind of case", "Car crashes, truck crashes, motorcycles, falls, dog bites, and wrongful death, only for the cases you take. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map."),
    ("We answer the questions people ask before they call", "What to do after a crash, how your fees work, how long a case usually takes, and how long someone has to file in your state. Only what is true for your firm, inside your state bar's rules, and approved by an attorney before it goes up."),
    ("We show you are the local firm", "Your real office, your attorneys and where they are admitted, and photos of the people a client will actually meet. They go on the site and the profile, and they match."),
    ("We keep reviews coming", "A request goes out when a case closes, never with pressure and never asking for details. Replies stay short and never confirm anything about anyone's case."),
    ("We report calls", "Each month you see where you rank across the cities you serve, how that moved, and how many people called. Traffic stays off the report because nobody signs a case from traffic."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["car accident lawyer near me", "rear ended need a lawyer", "injury lawyer free consultation", "hit by a car what to do", "uber accident lawyer", "slip and fall lawyer near me", "dog bite lawyer", "injury lawyer open now"],
  "specialty_searches": ["truck accident attorney", "motorcycle accident lawyer", "pedestrian accident lawyer", "bicycle accident lawyer", "wrongful death attorney", "brain injury lawyer", "nursing home abuse lawyer", "construction accident lawyer", "rideshare accident attorney", "premises liability lawyer", "medical malpractice lawyer", "abogado de accidentes"],
  "searches_note": "Add your city to any of these and that is the search. The specialty ones have fewer firms competing and often bigger cases behind them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your practice, true hours, the case types you take, real photos of your office and people, and posts all year. This is what wins the map."),
    ("Case type pages", "One page for each kind of case you want more of, written for the person typing the search and approved by an attorney. This is what wins the listing under the map."),
    ("City pages", "One page for each city you serve, so someone hurt twenty minutes away can find you too."),
    ("Listings that match", "One name, one address, and one phone number across the directories Google checks, including the legal ones."),
    ("Review generation", "A request when a case closes, worded to fit your state bar's rules, with replies that never confirm a client."),
    ("Your website", "Built for local search, with a call button up top, your attorneys and their admissions, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which injury firms this is for",
  "fit_yes": [
    "A firm with a real office and attorneys who take injury cases",
    "A solo practice or a team, with room for more cases",
    "You want cases from your own profile instead of shared leads",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You want the phone ringing this week. That is an ads job",
    "You want keywords in your firm name or reviews you paid for",
    "You want to rank in cities where you have no real presence",
    "You want blog posts by the dozen instead of signed cases",
  ],

  "faq": [
    ("We already spend on TV and billboards. Do we still need this?", "Yes. People who see the ad often search your name before they call, and many more never saw it and search the kind of accident they had. The profile and the pages catch both."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Case pages and reviews take longer and keep building."),
    ("The firms above us have far more reviews. Can we catch up?", "You do not need the most. You need recent ones that talk about how you treated people, coming in at a steady pace. Google and the people reading them both look at the dates."),
    ("Can you get us more of one kind of case?", "Partly. The pages and categories decide which searches you win, so we build more around truck crashes or wrongful death if those are the cases you want. Other calls still come, and some of them turn into the cases you were after."),
    ("Should each attorney have a Google profile?", "Sometimes. Google allows one for a lawyer who meets clients at the office, and it has rules for how it is named. Set up right it can help. Set up wrong it competes with the firm. We decide that with you."),
    ("We serve the next county but have no office there. Can we rank there?", "With a city page, often yes, and the profile gets stronger around your office first. A second profile needs a real staffed office. A virtual office or a mailbox is the quickest way to lose the first one."),
    ("Do you write about the law on our site?", "We write the case pages and city pages in plain words. An attorney at your firm approves every page before it publishes, and nothing about fees, outcomes, or deadlines goes up unless you have confirmed it."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Get the call before the billboard firm does.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three firms ranking above you.",
}

CHIROPRACTORS = {
  "slug": "local-seo-for-chiropractors",
  "title": "Local SEO for Chiropractors | LocalScaling",
  "meta": "Local SEO for chiropractors. We get your practice into the Google map pack and the search results under it, in the neighborhoods your patients live in, for the care you want to do more of. Starting at $1,500/mo.",
  "crumb": "Chiropractors",
  "eyebrow": "Local SEO for chiropractors",
  "h1": "Local SEO for chiropractors",
  "lede": "Someone whose back went out this morning searches on a phone and calls a practice from the map. Someone with headaches that keep coming back reads the pages under it for a week before booking. We get your practice into both places for the neighborhoods you draw from and the care you want to do more of.",
  "short": "chiropractors",
  "industry_value": "Chiropractic or physical therapy",
  "you": "Your practice",

  "pack_search": "chiropractor near me",
  "pack_rows": [("Your practice", "Chiropractor · 0.7 mi"), ("Another practice", "Chiropractor · 1.5 mi"), ("Another practice", "Wellness center · 2.2 mi")],
  "organic_rows": [("Chiropractor for sciatica in your city", "yourpractice.com"), ("Best chiropractors near you", "a directory"), ("Another practice", "anotherpractice.com")],
  "pack_note": "Three spots. Someone who can barely stand up calls one of these.",
  "both_intro": "When someone searches for a chiropractor, Google shows the map first and the regular results under it. The person in pain today calls from the map. The person who has never seen a chiropractor reads the sites under it, checks what a first visit is like, and books with the practice that answered their questions. A practice that holds a spot in both gets both patients.",

  "timeline": [(1, 2, "peak", "New year goals"), (3, 4, "build", "Profile and pages"), (5, 8, "peak", "Yard work, sports, travel"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Unused benefits")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. New patient searches pick up in January and February with new year goals, climb from May to August with yard work, weekend sports, and long drives, settle in September and October, and pick up again in November and December as patients use benefits before the year ends. The profile and pages are built in March and April so they are in place before summer.",
  "timeline_caption": "The shape of a chiropractic practice's year. Backs go out in every month, so the build can start any time. Spring is a good moment to have the profile and pages ready before the summer busy stretch.",

  "intent": [
    ("chiropractor near me", "Someone whose back went out this morning and wants to be seen today", "Your Google Business Profile"),
    ("chiropractor for sciatica [city]", "Someone with leg pain who has tried rest and is ready to try something else", "A service page"),
    ("auto accident chiropractor [city]", "A driver who was rear ended last week and is still stiff", "A service page"),
    ("prenatal chiropractor [city]", "An expecting mother looking for someone trained to treat her", "A service page"),
    ("chiropractor or physical therapist for back pain", "Someone still deciding who to call at all", "A plain answer page"),
    ("chiropractor in [the neighborhood next door]", "A family ten minutes away who drives past your sign and has never come in", "A city page"),
  ],

  "why_eyebrow": "Why chiropractic is different",
  "why_h2": "Most new patients are strangers to chiropractic",
  "why_paragraphs": [
    "Plenty of people searching for a chiropractor have never been to one. They are in pain, a little nervous, and unsure what happens at a first visit or what it will cost. They read reviews for whether the doctor listened, explained things, and did not push a long plan on the first day.",
    "Then there is the patient who already knows what they want. A sports chiropractor, someone trained in prenatal care, a practice that takes their insurance, or one technique they trust. Those searches are specific, fewer practices compete for them, and a page written for each one is what wins them.",
    ("pull", "A patient who trusts you comes back for years and sends their family. The first visit is the hard part."),
    "The trust works both ways. Google reads health claims carefully, and so do patients. A practice that promises to cure everything reads as a sales pitch to both. Plain pages about what you treat and how you work earn more trust than big promises.",
  ],

  "leaks_h2": "Six things we find on most chiropractic profiles",
  "leaks_intro": "None of them look serious alone. Together they send new patients to the practice down the road.",
  "leaks": [
    ("Categories that do not exist or do not fit", "Some guides tell practices to add categories Google does not offer, or ones for services nobody at the practice provides. Chiropractor is the primary. Anything else has to match real work done in your office."),
    ("One page called Services", "Adjustments, sciatica, headaches, prenatal care, and auto injuries on one page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("A shared office with a muddled listing", "Many practices share space with a massage therapist or a physical therapist. When the listings blur together, Google cannot tell which business is which, and both rank worse."),
    ("An old name or address on the directories", "The practice moved, changed names, or an associate bought it, and the old details still sit on half the listings Google checks. The mismatch drags the profile down."),
    ("No word about insurance or cost", "New patients want to know if you take their plan or what a first visit costs. A profile and site that say nothing send them to the practice that does."),
    ("Review replies that say too much", "A reply that mentions someone's treatment confirms they are a patient. Short, kind replies with no details are safer and read better to the next person."),
  ],

  "how_h2": "Built around how patients find a chiropractor",
  "how": [
    ("We fix the profile before anything else", "Chiropractor as the primary category, and secondary ones such as Massage therapist or Physical therapy clinic only when someone on staff provides that care. Then true hours, the services patients search for, insurance details, and photos of your real office."),
    ("We build a page for each kind of care", "Back pain, sciatica, neck pain and headaches, auto injuries, sports care, prenatal and pediatric care, only for what you offer. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map."),
    ("We answer the questions people ask before they book", "What happens at a first visit, how your fees and insurance work, and whether a chiropractor or a physical therapist is the right first call. Plain answers, approved by you, with no promises about outcomes."),
    ("We show who patients will meet", "Your doctors, their state licenses, the techniques they use, and photos of the people at the front desk. They go on the site and the profile, and they match."),
    ("We keep reviews coming", "The front desk asks after a good visit, and a text follows with a link. Replies stay short and never confirm anything about anyone's care."),
    ("We report new patients", "Each month you see where you rank across your area for the searches that matter, how that moved, and how many people called or booked. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next patient is typing",
  "searches": ["chiropractor near me", "chiropractor open Saturday", "walk in chiropractor", "chiropractor that takes my insurance", "lower back pain relief near me", "neck pain chiropractor", "chiropractor for headaches", "how much is a chiropractor visit"],
  "specialty_searches": ["sports chiropractor", "prenatal chiropractor", "Webster technique chiropractor", "pediatric chiropractor", "auto accident chiropractor", "upper cervical chiropractor", "Gonstead chiropractor", "activator chiropractor", "spinal decompression", "chiropractor for sciatica", "chiropractor for TMJ", "quiropráctico"],
  "searches_note": "Add your city or neighborhood to any of these and that is the search. The specialty ones have fewer practices competing for them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your care, true hours, the services and insurance details patients look for, and real photos of your office. This is what wins the map."),
    ("Service pages", "One page for each kind of care you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each neighborhood or suburb you draw patients from, so the family ten minutes away can find you too."),
    ("Listings that match", "Your practice name, address, and phone matched across the directories Google checks, including the health ones."),
    ("Review generation", "A follow-up after the good visits that keeps asking all year, with replies that never confirm a patient."),
    ("Your website", "Built for local search, with your doctors up front, online booking, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which practices this is for",
  "fit_yes": [
    "A practice with a real office, solo or with associates",
    "Room in the schedule for new patients",
    "You already help people and have patients who would say so",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You want the schedule full next week. That is an ads job",
    "You want pages that promise to cure things",
    "You work from home with no office patients can visit",
    "You want blog posts by the dozen instead of new patients",
  ],

  "faq": [
    ("We are a cash practice. Does that change anything?", "A little. Patients still search the same way, but the questions change. Your pages explain what a visit costs and why you work that way, so the people who call are the ones who are fine with it."),
    ("How long until we see new patients?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("We share an office with a massage therapist. Do we need separate listings?", "If you are separate businesses, yes, each with its own name, phone, and profile. If the massage therapist works for your practice, it is one listing, and massage goes on as a service or a secondary category."),
    ("Should each of our doctors have a Google profile?", "Sometimes. Google allows one for a practitioner who sees patients, and it has rules for how it is named. Set up right it can help. Set up wrong it competes with the practice. We decide that with you."),
    ("Can we get more of one kind of patient?", "Partly. The pages and categories decide which searches you win, so we build more around sports care or prenatal care if that is the work you want. Other patients still come, and some of them turn into the patients you were after."),
    ("Can we compete with the big chiropractic chains?", "On the map, yes. A chain location is one profile like yours, and Google ranks the closest, best reviewed, best described practice. You win your own neighborhoods and the specialty searches the chains do not bother with."),
    ("Do you write about health on our site?", "We write service pages and city pages in plain words. You approve anything clinical before it publishes, and we make no claims about outcomes."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the chiropractor they find first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three practices ranking above you.",
}

ELECTRICIANS = {
  "slug": "local-seo-for-electricians",
  "title": "Local SEO for Electricians and Electrical Contractors | LocalScaling",
  "meta": "Local SEO for electricians. We get your shop into the Google map pack and the search results under it, in the towns you serve, for the jobs you want more of. Starting at $1,500/mo.",
  "crumb": "Electricians",
  "eyebrow": "Local SEO for electricians",
  "h1": "Local SEO for electricians",
  "lede": "Someone with a breaker that will not reset calls an electrician from the map. Someone planning a car charger or a panel upgrade reads the pages under it for a week first. We get your shop into both places, in the towns you serve, for the work you want more of.",
  "short": "electricians",
  "industry_value": "Electrical",
  "you": "Your shop",

  "pack_search": "electrician near me",
  "pack_rows": [("Your shop", "Electrician · 0.8 mi"), ("Another shop", "Electrician · 1.6 mi"), ("Another shop", "Electrical installation service · 2.4 mi")],
  "organic_rows": [("Panel upgrades in your town", "yourshop.com"), ("Best electricians near you", "a directory"), ("Another shop", "anothershop.com")],
  "pack_note": "Three spots. Someone standing in a dark kitchen calls one of these.",
  "both_intro": "When someone searches for an electrician, Google shows the map first and the regular results under it. The person with half the house dark calls from the map. The homeowner planning a charger, a generator, or a new panel reads the sites under it, compares a few shops, and calls the one that explained the job. A shop that holds a spot in both gets the service call and the project after it.",

  "timeline": [(1, 2, "build", "Profile and pages"), (3, 5, "peak", "Remodels and new projects"), (6, 8, "peak", "Heat, storms, outages"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Lighting and cold snaps")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. The profile and pages are built in January and February. Remodels and new projects pick up from March to May, storms, heat, and outages keep calls coming from June to August, September and October are a good time to push reviews, and lighting work and cold weather bring calls in November and December.",
  "timeline_caption": "The general shape of an electrical shop's year. Breakers trip in every month, so the build can start any time. Your region moves the peaks around, and we plan from yours.",

  "intent": [
    ("electrician near me", "Someone whose outlets just went dead in half the house", "Your Google Business Profile"),
    ("ev charger installation [city]", "A new car owner who wants a charger in the garage before the car arrives", "A service page"),
    ("panel upgrade [city]", "A homeowner told the old panel cannot carry a heat pump or a charger", "A service page"),
    ("whole house generator installation [city]", "Someone who sat through a long outage and wants to skip the next one", "A service page"),
    ("do I need a permit to replace a panel", "Someone still working out whether this is a job for a pro", "A plain answer page"),
    ("electrician in [the town next door]", "A family fifteen minutes away who has never heard of you", "A city page"),
  ],

  "why_eyebrow": "Why electrical work is different",
  "why_h2": "Customers cannot see the work, so they check the electrician",
  "why_paragraphs": [
    "Most people cannot judge wiring. It sits behind the walls, and if it is done badly they may not find out for years. So they judge the person instead. They read reviews for whether the electrician showed up on time, explained the problem, cleaned up, and charged what they said. They look for a license number.",
    "The job list has also changed. Car chargers, panel upgrades, standby generators, batteries, and smart home wiring each bring their own searches, and the people typing them are usually planning a real project. Many local shops still have one page that lists all of it. A page for each job is how a shop wins those searches.",
    ("pull", "A homeowner who trusts their electrician calls them for every job in the house after that."),
    "Then there is the split between homes and businesses. A property manager looking for a commercial electrician searches differently from a homeowner with a flickering light, and wants different proof. If you do both, each side needs its own pages.",
  ],

  "leaks_h2": "Six things we find on most electrician profiles",
  "leaks_intro": "None of them look serious alone. Together they send calls to the shop down the road.",
  "leaks": [
    ("Categories that miss the work", "Electrician alone, when the shop installs chargers and generators every week. Or extra categories for work nobody on the crew does. Electrician is the primary. Every other category matches real jobs."),
    ("One page called Services", "Panels, chargers, generators, lighting, rewiring, and troubleshooting on one page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("No license number anywhere", "Careful customers look for it before they let anyone open a panel. A site and profile with no license number make them wonder why."),
    ("Hours that promise more than the phone delivers", "The listing says open all night and the call goes to voicemail. The next review says so, and the next customer reads it."),
    ("Homes and businesses blurred together", "One page tries to speak to the homeowner and the facilities manager at once. Neither one finds what they came for."),
    ("Stock photos of light bulbs", "Customers want to see your panels, your trucks, and your crew. Google uses real photos to understand the business, and a stock image tells it nothing."),
  ],

  "how_h2": "Built around how people find an electrician",
  "how": [
    ("We fix the profile before anything else", "Electrician as the primary category, and secondary ones such as Electrical installation service, Lighting contractor, or Electric vehicle charging station contractor only when you do that work. Then true hours, a service area drawn around where your trucks go, and photos of real jobs."),
    ("We build a page for each job you want more of", "Panel upgrades, car chargers, generators, rewiring, lighting, troubleshooting, and commercial work, only for what you offer. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map."),
    ("We answer the questions people ask before they call", "Whether a job needs a permit, whether the panel can handle a charger, what drives the cost, and how long it takes. Plain answers, approved by you, with prices only if you choose to share them."),
    ("We show what can be checked", "Your license number where your state or city issues one, your insurance, and photos of your crew on real jobs. They go on the site and the profile, and they match."),
    ("We keep reviews coming", "The tech asks at the end of a good job, and a text follows with a link. Replies stay short and friendly, and they keep the customer's address and details out of it."),
    ("We report booked jobs", "Each month you see where you rank across your area for the searches that matter, how that moved, and how many people called. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["electrician near me", "emergency electrician", "electrician open now", "breaker keeps tripping", "outlet not working", "power out in half of house", "licensed electrician near me", "how much does an electrician cost"],
  "specialty_searches": ["ev charger installation", "panel upgrade", "200 amp service upgrade", "whole house generator installation", "knob and tube rewiring", "recessed lighting installation", "ceiling fan installation", "surge protection", "hot tub wiring", "outdoor lighting", "commercial electrician", "electricista"],
  "searches_note": "Add your city or town to any of these and that is the search. The project ones are planned by people ready to spend, and often fewer local shops compete for them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your work, true hours, a service area around where your trucks go, and real photos of your jobs. This is what wins the map."),
    ("Service pages", "One page for each job you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each town you serve, so the homeowner fifteen minutes away can find you too."),
    ("Listings that match", "Your shop name, address, and phone matched across the directories Google checks, including the trade ones."),
    ("Review generation", "A follow-up after every good job that keeps asking all year, with replies that keep customer details private."),
    ("Your website", "Built for local search, with a call button up top, your license where it applies, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which shops this is for",
  "fit_yes": [
    "A licensed shop working homes, businesses, or both, in an area you can name",
    "One truck or several, with room in the schedule",
    "Someone picks up the phone during the hours you list",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You are booked months out and turning work away",
    "You need calls by Friday. Paid ads do that faster",
    "You want to show up across the whole state from one address",
    "You care more about traffic numbers than booked jobs",
  ],

  "faq": [
    ("Should we list ourselves as open all night if we only take some emergency calls?", "List what is true. If someone answers after hours, show it and build a page for emergency work. If night calls go to voicemail, keep the hours honest, because a listing that says open and a phone that rings out turns into bad reviews."),
    ("We do homes and businesses. One profile or two?", "One business gets one profile. Each side gets its own pages on the site. A second profile only makes sense for a separate business with its own staffed office."),
    ("How long until we see more calls?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("Can we rank for car chargers and generators if we are newer to that work?", "Yes, if you do the work. A category, a page, and photos of real installs tell Google you do it. The customers who type those searches are planning a project, and the page is what they read before they call."),
    ("Do you put our prices on the site?", "Only if you want them there. Some shops post a starting price for common jobs, and some explain what drives the cost. Both answer what people are typing, and you decide."),
    ("Most of our work comes from builders. Is this worth it?", "It depends on what you want next. If you want more service calls and homeowner projects, yes, that is exactly what the map and the listings bring. If you plan to stay with builders, a strong profile still helps, but the push may not pay back."),
    ("Can we compete with the big franchise shops?", "On the map, yes. A franchise location is one profile like yours, and Google ranks the closest, best reviewed, best described shop. You win your own towns and the project searches they do not cover well."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the electrician they call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three shops ranking above you.",
}

MED_SPAS = {
  "slug": "local-seo-for-med-spas",
  "title": "Local SEO for Med Spas and Aesthetic Clinics | LocalScaling",
  "meta": "Local SEO for med spas. We get your clinic into the Google map pack and the search results under it, in the neighborhoods your clients live in, for the treatments you want to book more of. Starting at $1,500/mo.",
  "crumb": "Med spas",
  "eyebrow": "Local SEO for med spas",
  "h1": "Local SEO for med spas",
  "lede": "Someone who wants a touch up before a wedding searches on a phone and books from the map. Someone thinking about filler for the first time reads the pages under it for weeks first. We get your med spa into both places, for the neighborhoods your clients come from and the treatments you want to do more of.",
  "short": "med spas",
  "industry_value": "Medical or clinic",
  "you": "Your med spa",

  "pack_search": "med spa near me",
  "pack_rows": [("Your med spa", "Medical spa · 0.6 mi"), ("Another med spa", "Medical spa · 1.4 mi"), ("Another clinic", "Skin care clinic · 2.3 mi")],
  "organic_rows": [("Lip filler in your city", "yourmedspa.com"), ("Best med spas near you", "a directory"), ("Another med spa", "anothermedspa.com")],
  "pack_note": "Three spots. Someone with an event on Saturday books one of these.",
  "both_intro": "When someone searches for a med spa, Google shows the map first and the regular results under it. The regular client who wants a top up books from the map. The first timer reads the sites under it, looks at who does the injecting, checks what it costs, and books with the clinic that answered those questions. A med spa that holds a spot in both gets both clients.",

  "timeline": [(1, 2, "peak", "New year resets"), (3, 5, "peak", "Weddings and summer"), (6, 7, "build", "Profile and pages"), (8, 8, "quiet", "Reviews"), (9, 12, "peak", "Laser season and holidays")],
  "timeline_start": 6,
  "timeline_alt": "A twelve month timeline. Bookings pick up in January and February with new year resets, stay busy from March to May ahead of weddings and summer, and the profile and pages are built in June and July. August is a good month to push reviews, and September to December bring laser treatments that need time out of the sun plus the run up to holiday parties.",
  "timeline_caption": "The general shape of a med spa's year. Some treatments book all year, so the build can start any time. Early summer is a good moment to have the profile and pages ready before fall laser season and the holidays.",

  "intent": [
    ("med spa near me", "A regular client in a new part of town who wants a top up this week", "Your Google Business Profile"),
    ("lip filler [city]", "Someone who has been thinking about it for months and is finally ready to book", "A service page"),
    ("laser hair removal [city]", "Someone tired of shaving who wants to start before next summer", "A service page"),
    ("medical weight loss [city]", "Someone who wants a supervised program close to home", "A service page"),
    ("microneedling or chemical peel for acne scars", "Someone still working out which treatment fits their skin", "A plain answer page"),
    ("med spa in [the neighborhood next door]", "A client ten minutes away who drives past your sign and has never come in", "A city page"),
  ],

  "why_eyebrow": "Why med spas are different",
  "why_h2": "Clients are trusting someone with their face",
  "why_paragraphs": [
    "A first time client is nervous. They want to know who will hold the needle, what training that person has, whether the result will look natural, and what it will cost. They read reviews for whether the injector listened, explained the risks, and did not push extra syringes. Then they look at your photos and your team page before they book.",
    "Each treatment is its own search. Lip filler, laser hair removal, microneedling, chemical peels, and medical weight loss are typed by different people with different worries. Many clinics still list them all on one page. A page for each treatment is how a med spa wins those searches.",
    ("pull", "A client who trusts their injector comes back for years and brings friends."),
    "Google reads health and beauty claims carefully, and so do clients. Pages that promise to take ten years off read as a sales pitch to both. Plain pages about what a treatment does, who it suits, how long it lasts, and who performs it earn more trust and more bookings.",
  ],

  "leaks_h2": "Six things we find on most med spa profiles",
  "leaks_intro": "None of them look serious alone. Together they send new clients to the clinic down the road.",
  "leaks": [
    ("Day spa as the main category", "The listing says Day spa or Beauty salon, so Google shows it to people looking for a massage. Medical spa is the primary for a clinic doing injectables and lasers. Every other category has to match real treatments."),
    ("One page called Treatments", "Injectables, lasers, facials, peels, and weight loss all on one page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("No word about who does the work", "Clients want to know who injects and what their license is. A site that hides the team behind stock models makes them wonder why."),
    ("A business name stuffed with treatments", "Adding Botox and Filler to the name on the profile breaks Google's rules. It can work for a while, and then the profile gets suspended or a competitor reports it."),
    ("Stock photos of models", "Clients want to see your rooms, your team, and your front desk. Google uses real photos to understand the business, and a stock face tells it nothing."),
    ("Review replies that say too much", "A reply that mentions someone's treatment confirms they are a client. Short, warm replies with no details are safer and read better to the next person."),
  ],

  "how_h2": "Built around how clients find a med spa",
  "how": [
    ("We fix the profile before anything else", "Medical spa as the primary category, and secondary ones such as Skin care clinic, Laser hair removal service, Facial spa, or Weight loss service only when you offer that care. Then true hours, the treatments clients search for, and photos of your real clinic."),
    ("We build a page for each treatment", "Injectables, fillers, laser hair removal, skin treatments, body treatments, and weight loss, only for what you offer. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map."),
    ("We answer the questions people ask before they book", "Does it hurt, how long does it last, how much downtime is there, and what does it cost. Plain answers, approved by your medical team, with prices only if you choose to share them."),
    ("We show who clients will meet", "Your medical director, your injectors and their licenses, and photos of the people at the front desk. They go on the site and the profile, and they match."),
    ("We keep reviews coming", "The front desk asks after a good visit, and a text follows with a link. Replies stay short and never confirm anything about anyone's treatment."),
    ("We report booked clients", "Each month you see where you rank across your area for the searches that matter, how that moved, and how many people called or booked. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["med spa near me", "botox near me", "lip filler near me", "laser hair removal near me", "facials near me", "med spa open Saturday", "best injector near me", "how much is botox"],
  "specialty_searches": ["lip flip", "cheek filler", "tear trough filler", "microneedling", "RF microneedling", "chemical peel", "IPL photofacial", "laser hair removal for men", "tattoo removal", "medical weight loss", "PRP for hair loss", "hydrafacial"],
  "searches_note": "Add your city or neighborhood to any of these and that is the search. The treatment ones are typed by people close to booking, and often fewer clinics compete for them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your treatments, true hours, the services clients look for, and real photos of your clinic and team. This is what wins the map."),
    ("Service pages", "One page for each treatment you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each neighborhood or suburb you draw clients from, so the client ten minutes away can find you too."),
    ("Listings that match", "Your clinic name, address, and phone matched across the directories Google checks, including the beauty and health ones."),
    ("Review generation", "A follow-up after the good visits that keeps asking all year, with replies that never confirm a client."),
    ("Your website", "Built for local search, with your team up front, online booking, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which med spas this is for",
  "fit_yes": [
    "A clinic with a real location and licensed providers on staff",
    "Open spots in the book you want filled",
    "Clients who like your work and would say so",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need the book full by next week. That is an ads job",
    "You want pages that promise to make people look years younger",
    "You only want to post discounts and flash sales",
    "You care more about followers than booked clients",
  ],

  "faq": [
    ("Can we show before and after photos?", "On your own site, with written consent and an honest note on what a typical result looks like, yes. We keep identifying details out, and your medical team approves every one. Google has its own rules for photos on the profile, and we follow them."),
    ("How long until we see new clients?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Treatment pages and reviews take longer and keep building."),
    ("Should our injectors each have a Google profile?", "Sometimes. Google allows one for a provider who sees clients, with rules for how it is named. Set up right it can help. Set up wrong it competes with the clinic. We decide that with you."),
    ("Can we rank for one treatment we want to grow?", "Yes, if you offer it. A category where one exists, a page written for that treatment, real photos, and reviews that mention it tell Google you do it well. We put more of the work into the treatment you want to grow."),
    ("Do you put our prices on the site?", "Only if you want them there. Some clinics show a starting price per unit or per session, and some explain what drives the cost. Both answer what people are typing, and you decide."),
    ("Can we compete with the big med spa chains?", "On the map, yes. A chain location is one profile like yours, and Google ranks the closest, best reviewed, best described clinic. You win your own neighborhoods and the treatment searches the chains do not cover well."),
    ("Do you write the medical content?", "We write treatment pages and city pages in plain words. Your medical director approves anything clinical before it publishes, and we make no claims about outcomes."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the med spa they book first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three clinics ranking above you.",
}

FAMILY_LAW = {
  "slug": "local-seo-for-family-law-attorneys",
  "title": "Local SEO for Family Law Attorneys | LocalScaling",
  "meta": "Local SEO for family law attorneys and divorce lawyers. We get your firm into the Google map pack and the search results under it, in the counties you practice in, for the cases you want more of. Starting at $1,500/mo.",
  "crumb": "Family law attorneys",
  "eyebrow": "Local SEO for family law attorneys",
  "h1": "Local SEO for family law attorneys",
  "lede": "Someone served with papers on Friday searches on a phone that night and calls a firm from the map. Someone still deciding whether to leave reads the pages under it for weeks, often in private. We get your firm into both places, in the counties where you file.",
  "short": "family law firms",
  "industry_value": "Legal",
  "you": "Your firm",

  "pack_search": "divorce lawyer near me",
  "pack_rows": [("Your firm", "Family law attorney · 0.7 mi"), ("Another firm", "Divorce lawyer · 1.5 mi"), ("Another firm", "Law firm · 2.8 mi")],
  "organic_rows": [("Divorce and custody lawyer in your county", "yourfirm.com"), ("Best divorce lawyers near you", "a directory"), ("Another firm", "anotherfirm.com")],
  "pack_note": "Three spots. A parent with a hearing next week calls one of these.",
  "both_intro": "When someone searches for a family lawyer, Google shows the map first and the regular results under it. The person with a deadline calls from the map. The person who is still deciding reads the sites under it, checks how firms talk about custody and cost, and calls the one that sounded calm and clear. A firm that holds a spot in both gets both calls.",

  "timeline": [(1, 3, "peak", "After the holidays"), (4, 6, "build", "Profile, pages, listings"), (7, 7, "quiet", "Reviews"), (8, 9, "peak", "Back to school"), (10, 12, "quiet", "Steady calls, reviews")],
  "timeline_start": 4,
  "timeline_alt": "A twelve month timeline. Calls often pick up from January to March once the holidays are over, the profile, pages, and listings are built from April to June, July is a good month for reviews, August and September bring another rise as children go back to school, and October to December are steadier.",
  "timeline_caption": "The general shape of a family law firm's year. Many families wait until after the holidays or until the school year starts before they act. Cases come in every month, so the build can start any time.",

  "intent": [
    ("divorce lawyer near me", "Someone who has decided and wants to talk to a person this week", "Your Google Business Profile"),
    ("child custody lawyer [county]", "A parent worried about time with their kids", "A service page"),
    ("how much does a divorce cost in [state]", "Someone still deciding, trying to work out what they can afford", "A plain answer page"),
    ("modify child support [county]", "A parent whose job or income changed since the order", "A service page"),
    ("uncontested divorce lawyer", "A couple who agree on most things and want it done simply", "A service page"),
    ("family lawyer in [the county next door]", "Someone who needs a lawyer who knows that courthouse", "A county or city page"),
  ],

  "why_eyebrow": "Why family law is different",
  "why_h2": "People search for a family lawyer in private",
  "why_paragraphs": [
    "Most people hire a family lawyer at the worst moment of their life. They may be searching on a phone their spouse can see, late at night, and they read carefully before they call anyone. They look for a firm that sounds calm, explains the process plainly, and talks about the children before it talks about winning.",
    "Each kind of case is its own search. Divorce, custody, child support, adoption, protective orders, and prenups are typed by different people with different fears. A single page called practice areas tells none of them they are in the right place.",
    ("pull", "The person searching for a family lawyer wants to feel safe calling. Every page should make that easy."),
    "The work is local by nature. Cases are filed in a county court, and people often search by county or ask for a lawyer who knows their judges. The rules are tight too. State bars limit how lawyers advertise, and reviews and replies have to protect the people involved. We write inside those rules, and an attorney at your firm approves every page.",
  ],

  "leaks_h2": "Six things we find on most family law profiles",
  "leaks_intro": "Each one looks minor. Together they send the call to the firm across town.",
  "leaks": [
    ("Lawyer as the only category", "Google has Family law attorney and Divorce lawyer as categories. A firm listed only as Lawyer tells Google less than the firms above it."),
    ("One page for every kind of case", "Divorce, custody, support, and adoption on a single page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("Review replies that confirm a client", "A warm reply that mentions a divorce or a custody fight tells the world that person was your client. Short replies with no details protect them and read better to the next person."),
    ("Pages that sound like a fight", "Aggressive and ruthless read badly to a parent who wants this over without hurting the kids. Plenty of people are looking for a steady hand."),
    ("No word about cost or process", "People want to know how a retainer works and what happens first. A site that says call us for everything loses the reader who is not ready to call."),
    ("Old names on the directories", "Partners come and go, and the old firm name and number keep living on the legal directories Google checks. The mismatch drags the profile down."),
  ],

  "how_h2": "Built around how people find a family lawyer",
  "how": [
    ("We set up the categories and the profile", "Family law attorney as the primary. Divorce lawyer or Law firm as secondaries only when they fit the work. Your case types go in as services, and your hours say when someone will actually answer."),
    ("We build a page for each kind of case", "Divorce, contested and uncontested, custody, child support, spousal support, adoption, protective orders, and prenups, only for the cases you take. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We build a page for each county you practice in", "People search by the county where they will file. A page for each courthouse you know, written for the people who live there, reaches them before they call anyone."),
    ("We answer the questions people ask before they call", "How long a divorce usually takes in your state, how custody is decided, how your fees work, and what to bring to the first meeting. Only what is true for your firm, inside your state bar's rules, and approved by an attorney."),
    ("We keep reviews coming, carefully", "A request goes out when a matter closes, only to clients who are comfortable sharing, never asking for details. Replies stay short and never confirm anything about anyone's case."),
    ("We report calls", "Each month you see where you rank across the counties you serve, how that moved, and how many people called. Traffic stays off the report because nobody hires you from traffic."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["divorce lawyer near me", "family lawyer near me", "child custody lawyer", "how to file for divorce", "how much is a divorce", "free consultation divorce lawyer", "child support lawyer", "family lawyer open Saturday"],
  "specialty_searches": ["uncontested divorce", "fathers rights lawyer", "grandparents rights lawyer", "military divorce lawyer", "high asset divorce attorney", "prenuptial agreement lawyer", "stepparent adoption lawyer", "paternity lawyer", "protective order lawyer", "relocation custody lawyer", "divorce mediation", "collaborative divorce"],
  "searches_note": "Add your county or city to any of these and that is the search. The specialty ones have fewer firms competing and often the cases you want most. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your practice, true hours, the case types you take, real photos of your office and people, and posts all year. This is what wins the map."),
    ("Case type pages", "One page for each kind of case you want more of, written for the person typing the search and approved by an attorney. This is what wins the listing under the map."),
    ("County and city pages", "One page for each county or city you serve, so someone filing in the next courthouse over can find you too."),
    ("Listings that match", "One name, one address, and one phone number across the directories Google checks, including the legal ones."),
    ("Review generation", "A careful request when a matter closes, worded to fit your state bar's rules, with replies that never confirm a client."),
    ("Your website", "Built for local search, with a call button up top, your attorneys and where they are admitted, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which family law firms this is for",
  "fit_yes": [
    "A firm with a real office and attorneys who practice family law",
    "A solo practice or a team, with room for more cases",
    "You want calls from your own profile instead of shared leads",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need consultations booked this week. That is an ads job",
    "You want keywords in your firm name or reviews you paid for",
    "You want pages that promise to win custody",
    "You want to rank in counties where you never appear in court",
  ],

  "faq": [
    ("Our clients do not want to leave reviews. How do we get any?", "Many will not, and that is fine. We ask only clients whose matter went well and who are comfortable, and we never ask for details. A steady trickle of recent reviews does more than a big batch."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Case pages and county pages take longer and keep building."),
    ("Can you get us more of one kind of case?", "Partly. The pages and categories decide which searches you win, so we build more around custody or high asset divorce if those are the cases you want. Other calls still come."),
    ("Should each attorney have a Google profile?", "Sometimes. Google allows one for a lawyer who meets clients, with rules for how it is named. Set up right it can help. Set up wrong it competes with the firm. We decide that with you."),
    ("We practice in three counties but have one office. Can we rank in all three?", "With a page for each county, often yes, and the profile gets stronger around your office first. A second profile needs a real staffed office. A virtual office or a mailbox can get the first one suspended."),
    ("Do you put our fees on the site?", "Only if you want them there. Some firms explain how a retainer works and what drives the cost, and some list a starting figure for an uncontested divorce. Both answer what people are typing, and you decide."),
    ("Do you write about the law on our site?", "We write the case pages and county pages in plain words. An attorney at your firm approves every page before it publishes, and nothing about outcomes, timelines, or fees goes up unless you have confirmed it."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the firm they feel safe calling.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three firms ranking above you.",
}

PHYSICAL_THERAPISTS = {
  "slug": "local-seo-for-physical-therapists",
  "title": "Local SEO for Physical Therapists | LocalScaling",
  "meta": "Local SEO for physical therapists and PT clinics. We get your clinic into the Google map pack and the search results under it, in the neighborhoods your patients live in, for the care you want to do more of. Starting at $1,500/mo.",
  "crumb": "Physical therapists",
  "eyebrow": "Local SEO for physical therapists",
  "h1": "Local SEO for physical therapists",
  "lede": "A runner with a sore knee searches on a phone and calls a clinic from the map. A patient whose surgeon handed them a referral looks up the clinic before they book, and reads the pages under the map to see if it feels right. We get your clinic into both places for the neighborhoods you draw from and the care you want to do more of.",
  "short": "physical therapy clinics",
  "industry_value": "Chiropractic or physical therapy",
  "you": "Your clinic",

  "pack_search": "physical therapy near me",
  "pack_rows": [("Your clinic", "Physical therapy clinic · 0.6 mi"), ("Another clinic", "Physical therapist · 1.4 mi"), ("Another clinic", "Sports medicine clinic · 2.5 mi")],
  "organic_rows": [("Physical therapy after knee surgery in your city", "yourclinic.com"), ("Best physical therapists near you", "a directory"), ("Another clinic", "anotherclinic.com")],
  "pack_note": "Three spots. A patient holding a referral slip calls one of these.",
  "both_intro": "When someone searches for physical therapy, Google shows the map first and the regular results under it. The patient with a referral calls the closest clinic that looks good on the map. The patient comparing options reads the sites under it, checks which clinics take their insurance and treat their problem, and books with the one that answered both. A clinic that holds a spot in both gets both patients.",

  "timeline": [(1, 2, "peak", "New plans, new goals"), (3, 4, "build", "Profile and pages"), (5, 8, "peak", "Sports, yard work, surgery"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Deductibles met")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. New patient searches pick up in January and February as insurance plans renew and people start new routines, the profile and pages are built in March and April, searches climb from May to August with sports, yard work, and planned surgeries, settle in September and October, and rise again in November and December as patients who met their deductible try to finish care before the year ends.",
  "timeline_caption": "The general shape of a physical therapy clinic's year. Injuries and surgeries happen in every month, so the build can start any time. Spring is a good moment to have the profile and pages ready before summer.",

  "intent": [
    ("physical therapy near me", "Someone with a referral in hand who wants a clinic close to home or work", "Your Google Business Profile"),
    ("physical therapy after ACL surgery [city]", "A patient with a surgery date who is picking where to do rehab", "A service page"),
    ("pelvic floor therapist [city]", "Someone who has put off asking about this for a long time", "A service page"),
    ("vertigo physical therapy [city]", "Someone dizzy for weeks who just learned PT can help", "A service page"),
    ("do I need a referral for physical therapy", "Someone deciding whether to call you or their doctor first", "A plain answer page"),
    ("physical therapy in [the neighborhood next door]", "A family ten minutes away whose old clinic closed", "A city page"),
  ],

  "why_eyebrow": "Why physical therapy is different",
  "why_h2": "Patients choose the clinic, even with a referral",
  "why_paragraphs": [
    "A doctor's referral used to settle where a patient went. Now most patients look up the clinic first. They check the map for distance, the reviews for whether the therapists listened, and the site for their insurance. A referral to a clinic with a thin profile often ends up at the clinic down the street.",
    "Plenty of patients never see a doctor first. Every state lets people see a physical therapist without a referral in some form, with limits that vary by state, and some insurance plans still ask for one. People search for the problem they have, such as a frozen shoulder or a sore back, and the clinic with a clear page about it gets the call.",
    ("pull", "A patient comes two or three times a week for weeks. The clinic that is easy to reach wins that schedule."),
    "Distance matters more here than in most care. Nobody wants a long drive three times a week, so patients pick a clinic near home or work. That makes the map, and the neighborhoods your profile reaches, most of the game.",
  ],

  "leaks_h2": "Six things we find on most physical therapy profiles",
  "leaks_intro": "None of them look serious alone. Together they send referrals and new patients to the clinic down the road.",
  "leaks": [
    ("Categories that undersell the clinic", "Physical therapy clinic or Physical therapist as the primary, then Sports medicine clinic or Occupational therapist only if that care is really offered. Many clinics stop at one category and leave the rest to competitors."),
    ("One page called Services", "Post surgery rehab, sports injuries, back pain, vertigo, and pelvic floor therapy on one page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("No word about insurance", "Patients want to know if you are in network before they call. A site that lists the plans you take, and says what happens if yours is not on the list, keeps them from calling someone else."),
    ("Each location muddled with the others", "Clinic groups often share one phone number and one page for every location. Google cannot tell the clinics apart, so each one ranks worse than it should."),
    ("Old details on the directories", "A clinic that moved, was bought by a group, or changed its name keeps the old details on health directories for years. The mismatch drags the profile down."),
    ("Review replies that say too much", "A reply that mentions someone's surgery or injury confirms they are a patient. Short, kind replies with no details are safer and read better to the next person."),
  ],

  "how_h2": "Built around how patients find a physical therapist",
  "how": [
    ("We fix the profile before anything else", "The right primary category, secondary ones only for care you provide, true hours including early and late slots, the conditions you treat as services, the plans you take, and photos of your real gym and team."),
    ("We build a page for each kind of care", "Post surgery rehab, sports injuries, back and neck pain, vertigo and balance, pelvic floor therapy, and dry needling, only for what you offer. Each one gets its own page, written for the person searching for it. Those pages are what put you in the results under the map."),
    ("We answer the questions people ask before they book", "Whether they need a referral in your state, which plans you take, what happens at a first visit, and how many visits care usually takes. Plain answers, approved by you, with no promises about outcomes."),
    ("We make the clinic easy to refer to", "Surgeons and doctors send patients to clinics they trust, and their staff look you up too. A clear page for each surgery you rehab, with your therapists and their training, gives them something to point to."),
    ("We keep reviews coming", "The front desk asks near the end of a plan of care, when the patient feels the difference, and a text follows with a link. Replies stay short and never confirm anything about anyone's care."),
    ("We report new patients", "Each month you see where you rank across your area for the searches that matter, how that moved, and how many people called or booked. Traffic stays off the report because nobody pays you in traffic."),
  ],

  "searches_h2": "What your next patient is typing",
  "searches": ["physical therapy near me", "physical therapist near me", "physical therapy that takes my insurance", "physical therapy open late", "knee pain physical therapy", "shoulder pain physical therapy", "physical therapy for lower back pain", "do I need a referral for physical therapy"],
  "specialty_searches": ["pelvic floor physical therapy", "vestibular therapy for vertigo", "ACL rehab", "physical therapy after hip replacement", "rotator cuff rehab", "dry needling", "sports physical therapy", "pediatric physical therapy", "running injury physical therapist", "concussion physical therapy", "plantar fasciitis treatment", "terapia física"],
  "searches_note": "Add your city or neighborhood to any of these and that is the search. The specialty ones have fewer clinics competing for them. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your care, true hours, the conditions and plans patients look for, and real photos of your clinic. This is what wins the map."),
    ("Service pages", "One page for each kind of care you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("City pages", "One page for each neighborhood or suburb you draw patients from, so people close to your door can find you."),
    ("Listings that match", "Your clinic name, address, and phone matched across the directories Google checks, including the health and insurance ones."),
    ("Review generation", "A follow-up near the end of each plan of care that keeps asking all year, with replies that never confirm a patient."),
    ("Your website", "Built for local search, with your therapists up front, online booking, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which clinics this is for",
  "fit_yes": [
    "A clinic with a real location, independent or part of a small group",
    "Open slots in the schedule and therapists who can take them",
    "You already help people and have patients who would say so",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You want the schedule full next week. That is an ads job",
    "You want pages that promise patients will be pain free",
    "You only see patients at home and want a clinic listing anyway",
    "You want blog posts by the dozen instead of new patients",
  ],

  "faq": [
    ("Most of our patients come from doctor referrals. Do we still need this?", "Yes. Referred patients look you up before they call, and many pick a different clinic if yours looks thin. Doctors' staff check too. A strong profile and clear pages help the referral turn into a booked visit."),
    ("How long until we see new patients?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and reviews take longer and keep building."),
    ("We have several locations. One profile or several?", "One profile for each real location with staff and posted hours, each with its own phone number and its own page on your site. That way each clinic can rank in its own neighborhood."),
    ("Should each therapist have a Google profile?", "Sometimes. Google allows one for a practitioner who sees patients, and it has rules for how it is named. Set up right it can help. Set up wrong it competes with the clinic. We decide that with you."),
    ("Can we get more of one kind of patient?", "Partly. The pages and categories decide which searches you win, so we build more around pelvic floor or sports rehab if that is the work you want. Other patients still come."),
    ("We are out of network with most plans. Does that change anything?", "A little. Patients still search the same way, but the questions change. Your pages explain how payment works and why you work that way, so the people who call are fine with it."),
    ("Do you write about health on our site?", "We write service pages and city pages in plain words. You approve anything clinical before it publishes, and we make no claims about outcomes."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the clinic patients find first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three clinics ranking above you.",
}

PEST_CONTROL = {
  "slug": "local-seo-for-pest-control-companies",
  "title": "Local SEO for Pest Control Companies | LocalScaling",
  "meta": "Local SEO for pest control companies and exterminators. We get your company into the Google map pack and the search results under it, in the towns you service, for the pests you want more calls about. Starting at $1,500/mo.",
  "crumb": "Pest control companies",
  "eyebrow": "Local SEO for pest control companies",
  "h1": "Local SEO for pest control companies",
  "lede": "Someone who just saw a mouse run across the kitchen searches on a phone and calls a company from the map. Someone selling a house, or tired of ants every spring, reads the pages under it and picks who to sign a yearly plan with. We get your company into both places, in the towns your trucks already drive.",
  "short": "pest control companies",
  "industry_value": "Pest control",
  "you": "Your company",

  "pack_search": "exterminator near me",
  "pack_rows": [("Your company", "Pest control service · 0.9 mi"), ("Another company", "Pest control service · 2.2 mi"), ("Another company", "Bird control service · 3.6 mi")],
  "organic_rows": [("Mouse and rodent control in your town", "yourcompany.com"), ("Best exterminators near you", "a directory"), ("Another company", "anothercompany.com")],
  "pack_note": "Three spots. Someone with wasps over the back door calls one of these.",
  "both_intro": "When someone searches for pest control, Google shows the map first and the regular results under it. The person with a pest in the house right now calls from the map. The person thinking about a yearly plan, or a termite inspection before closing on a house, reads the sites under it and calls the company that explained the work plainly. A company that holds a spot in both gets both calls.",

  "timeline": [(1, 2, "build", "Profile, pages, listings"), (3, 5, "peak", "Ants and termite swarms"), (6, 8, "peak", "Wasps and mosquitoes"), (9, 11, "peak", "Mice move indoors"), (12, 12, "quiet", "Reviews, renewals")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. The profile, pages, and listings are built in January and February, ant and termite calls pick up from March to May, wasps and mosquitoes fill June to August, mice and other rodents push indoors from September to November, and December is a good month for reviews and plan renewals.",
  "timeline_caption": "The general shape of a pest control company's year in much of the country. The season starts earlier in the south and later in the north. Winter is the time to build, so the profile and pages are ready before the first warm week.",

  "intent": [
    ("exterminator near me", "Someone with a pest in the house who wants a truck there today", "Your Google Business Profile"),
    ("termite inspection [city]", "A buyer or seller with a closing date coming up", "A service page"),
    ("bed bug treatment [city]", "Someone embarrassed and worried, who wants it handled quietly", "A service page"),
    ("mice in walls how to get rid of", "Someone deciding whether to try it alone or call a pro", "A plain answer page"),
    ("quarterly pest control service", "A homeowner ready to stop dealing with bugs every spring", "A service page"),
    ("pest control in [the town next door]", "Someone who wants a company that already services their street", "A city page"),
  ],

  "why_eyebrow": "Why pest control is different",
  "why_h2": "Half your calls are urgent and half are a yearly decision",
  "why_paragraphs": [
    "A wasp nest by the front door or droppings in the pantry is an urgent call. People search on a phone, look at the map, and call the first company that looks real and answers. They rarely scroll far.",
    "The rest of the business is slower. A homeowner signing up for a quarterly plan, a landlord who needs a building treated every month, or a family selling a house compares a few companies before choosing one. They read the pages, check the reviews for the technician's name, and look for a company that explains what it sprays and when.",
    ("pull", "One urgent call can turn into years of plan renewals. The map is where most of them start."),
    "Each pest is its own search. Termites, bed bugs, mice, mosquitoes, and stinging insects are typed by different people at different times of year. A single page called services tells none of them they are in the right place. Pest control is licensed work too, and people want to know a licensed technician is coming into their home.",
  ],

  "leaks_h2": "Six things we find on most pest control profiles",
  "leaks_intro": "Each one looks small. Together they send the call, and the yearly plan after it, to the truck down the street.",
  "leaks": [
    ("A service area that covers half the state", "Drawing the service area wider than your routes does not stretch the map. Google still weighs distance, and the area reads better when it matches the towns you really service."),
    ("One page for every pest", "Termites, bed bugs, rodents, and mosquitoes on a single page. Google ranks whole pages, so a page about everything ranks for nothing."),
    ("No license number anywhere", "Your state license is a real trust signal for a company that sprays inside people's homes. Many sites leave it off."),
    ("Review replies that name the problem", "A reply that thanks someone for letting you treat their bed bugs tells their neighbors what they had. Short, warm replies with no details protect the customer and read better."),
    ("Photos from a stock library", "A generic bug photo tells nobody anything. Real trucks, real technicians in uniform, and real work give Google and the customer something to trust."),
    ("Old details from a buyout", "Pest control companies change hands often. The old name and phone number keep living on directories for years, and the mismatch drags the profile down."),
  ],

  "how_h2": "Built around how people find a pest control company",
  "how": [
    ("We set up the categories and the profile", "Pest control service as the primary. Bird control service or Animal control service as secondaries only when you really do that work. Termites, bed bugs, mosquitoes, and rodents go in as services, and your hours say when someone will actually pick up."),
    ("We build a page for each pest and service", "Termite inspections and treatment, bed bugs, mice and rats, ants, wasps and hornets, mosquito yard treatment, and recurring home plans, only for the work you do. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We build a page for each town on your routes", "People want the company whose truck is already in their neighborhood. A page for each town you service, with the pests that show up there, reaches them before they call anyone else."),
    ("We answer the questions people ask before they call", "Whether a treatment is safe around kids and pets, how long until they can go back in a room, what a plan includes, and how follow-up visits work. Only what is true for your products and your company, approved by you."),
    ("We keep reviews coming", "The technician asks at the end of a visit that went well, and a text follows with a link. Recurring customers get asked once, after a few quiet months. Replies never name the pest or the address."),
    ("We report calls", "Each month you see where you rank across your routes, how that moved, and how many people called. Traffic stays off the report because nobody signs a plan from traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["exterminator near me", "pest control near me", "pest control same day", "mice in house", "ant exterminator", "wasp nest removal", "how much is pest control", "pet safe pest control"],
  "specialty_searches": ["termite inspection for home sale", "bed bug heat treatment", "mosquito yard spraying", "rodent exclusion", "carpenter ant treatment", "stink bug control", "flea treatment for house", "spider control", "commercial pest control for restaurants", "apartment pest control", "yellow jacket nest in ground", "control de plagas"],
  "searches_note": "Add your town or city to any of these and that is the search. The specialty ones have fewer companies competing and often bring the bigger jobs. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match your work, true hours, the pests and services people look for, real photos of your trucks and team, and posts all year. This is what wins the map."),
    ("Pest and service pages", "One page for each pest or service you want more calls about, written for the person typing the search. This is what wins the listing under the map."),
    ("Town pages", "One page for each town on your routes, so people in the next town over can find you too."),
    ("Listings that match", "One name, one address, and one phone number across the directories Google checks, including the home service ones."),
    ("Review generation", "A request after each good visit and a check-in with plan customers, with replies that never name the problem."),
    ("Your website", "Built for local search, with a call button up top, your license number, online booking if you take it, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which pest control companies this is for",
  "fit_yes": [
    "A licensed company with trucks on the road and room on the routes",
    "An owner operator or a team of technicians",
    "You want calls from your own profile instead of shared leads",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need the schedule full next week. That is an ads job",
    "You want pages that promise a pest free home forever",
    "You want a fake address in a town you do not reach",
    "You want reviews you paid for or keywords in your business name",
  ],

  "faq": [
    ("Most of our money is in recurring plans. Does local SEO help with that?", "Yes. Most plan customers start with one urgent call or one search for a yearly service. A page for your plans, and reviews that mention the same technician coming back, help those calls turn into renewals."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Pest pages and town pages take longer and keep building."),
    ("We work out of a home office. Can we still rank on the map?", "Yes. You hide the address and set a service area of the towns you really cover. Google still uses your real location to decide how far you reach, so town pages and reviews do the rest."),
    ("Can you get us more termite or bed bug work?", "Partly. The pages and categories decide which searches you win, so we build more around the jobs you want. Other calls still come."),
    ("Should we list our prices?", "Only if you want to. Some companies list a starting price for a one time treatment or a plan, and some explain what drives the cost. Both answer what people are typing, and you decide."),
    ("We just bought another company. What happens to its listings?", "We look at both before anything changes. Usually the old profile and listings are merged or updated to the new name and number, carefully, so the reviews and history are not thrown away."),
    ("Do you write about chemicals and safety on our site?", "We write in plain words about how you treat and what customers should do before and after. You approve anything about products or safety before it publishes, and nothing goes up that your labels and license do not support."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the truck they call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three companies ranking above you.",
}

LANDSCAPERS = {
  "slug": "local-seo-for-landscapers",
  "title": "Local SEO for Landscapers | LocalScaling",
  "meta": "Local SEO for landscapers and lawn care companies. We get your company into the Google map pack and the search results under it, in the towns your crews work, for the jobs you want more of. Starting at $1,500/mo.",
  "crumb": "Landscapers",
  "eyebrow": "Local SEO for landscapers",
  "h1": "Local SEO for landscapers",
  "lede": "Someone looking at an overgrown yard in April searches on a phone and calls a company from the map. Someone planning a patio or a new front yard reads the pages under it, looks through your past jobs, and asks for a quote. We get your company into both places, in the towns your crews already work.",
  "short": "landscaping companies",
  "industry_value": "Landscaping",
  "you": "Your company",

  "pack_search": "landscapers near me",
  "pack_rows": [("Your company", "Landscaper · 0.9 mi"), ("Another company", "Lawn care service · 2.1 mi"), ("Another company", "Landscaper · 3.4 mi")],
  "organic_rows": [("Paver patios and retaining walls in your town", "yourcompany.com"), ("Best landscapers near you", "a directory"), ("Another company", "anothercompany.com")],
  "pack_note": "Three spots. Someone with a yard that got away from them calls one of these.",
  "both_intro": "When someone searches for a landscaper, Google shows the map first and the regular results under it. The person who wants a yard cleaned up soon calls from the map. The person planning a bigger project reads the sites under it, looks for work like theirs, and asks a few companies for quotes. A company that holds a spot in both gets both jobs.",

  "timeline": [(1, 2, "build", "Profile, pages"), (3, 5, "peak", "Cleanups, planting, mulch"), (6, 8, "peak", "Mowing, patios, irrigation"), (9, 11, "peak", "Leaves, aeration"), (12, 12, "quiet", "Snow")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. The profile and pages are built in January and February, cleanups, planting, and mulch fill March to May, mowing, patios, and irrigation run June to August, leaves and aeration take September to November, and December goes to snow work where it falls.",
  "timeline_caption": "The general shape of a landscaping year in much of the country. Warm states start earlier and mow longer, and snow states add plowing. Winter is the time to build, because homeowners start planning spring projects before the ground thaws.",

  "intent": [
    ("landscapers near me", "Someone who wants a yard handled and a quote this week", "Your Google Business Profile"),
    ("paver patio installation [city]", "A homeowner with a project in mind who is comparing a few companies", "A service page"),
    ("lawn mowing service [city]", "Someone ready to hand off the mowing for the whole season", "A service page"),
    ("fall leaf removal [city]", "Someone looking at a full yard with cold weather coming", "A seasonal page"),
    ("how much does a retaining wall cost", "Someone deciding whether the project is worth asking for a quote", "A plain answer page"),
    ("landscaping in [the town next door]", "Someone who wants a crew that already works nearby", "A city page"),
  ],

  "why_eyebrow": "Why landscaping is different",
  "why_h2": "A mowing route and a patio job are two different searches",
  "why_paragraphs": [
    "A yard that got away from someone is a quick call. They search on a phone, look at the map, and call whoever looks real and picks up. Mowing, cleanups, and mulch are often decided in minutes, and a crew already working nearby has the edge.",
    "A patio, a retaining wall, or a new front yard takes longer. People look for weeks, study photos, ask neighbors, and get a few quotes. They read your site to decide if you are worth the visit.",
    ("pull", "The mowing customer wants your truck on their street. The patio customer wants to see a patio you built near their street."),
    "Most companies do some of both, and that is where the profile goes wrong. The primary category should match the work that pays the bills: Landscaper for project work, Lawn care service for recurring routes. Everything else goes in as a service, and each kind of job needs its own page. Timing matters too. Spring cleanups, fall leaves, and snow all get searched in short windows, so the pages have to be up before the window opens.",
  ],

  "leaks_h2": "Six things we find on most landscaping profiles",
  "leaks_intro": "Each one seems minor in the middle of a busy season. Together they hand the better jobs to the crew in the next town.",
  "leaks": [
    ("A primary category picked years ago", "Many companies started out mowing and now want patios, or the other way around. The category on the profile still says what the business was back then, and it shapes which searches you show up for."),
    ("One page for every job", "Mowing, cleanups, planting, patios, and irrigation all sit on a page called services. Google ranks whole pages, and a page that covers everything gives it no reason to pick you for any one job."),
    ("Great work with no town attached", "The best photos are on someone's phone, or in a gallery with no captions. A job photo with the kind of work and the town beside it tells Google and the next customer far more."),
    ("A service area wider than the crews drive", "Adding towns two hours away does not stretch the map. Google still weighs distance, and the leads you do get from far off are ones you will turn down."),
    ("Reviews that all came in one spring", "A burst of reviews followed by a long gap makes a profile look asleep. Steady reviews through the season, mentioning the work and the town, read much better."),
    ("Seasonal pages that go up too late", "A fall cleanup page published when the leaves are already down has no time to rank. New pages take a while to get picked up, so they go live well before their season."),
  ],

  "how_h2": "Built around how people find a landscaper",
  "how": [
    ("We pick the categories from the work you want", "Landscaper or Lawn care service as the primary. Gardener, Tree service, or Snow removal service as secondaries only when you really run that work. Patios, retaining walls, irrigation, and cleanups go in as services."),
    ("We build a page for each kind of job", "Mowing and maintenance, spring and fall cleanups, mulch and planting, paver patios, retaining walls, sod, drainage, and irrigation, only for the work you do. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We build town pages around real jobs", "People want proof you have worked near them. A page for each town you serve, with photos of jobs there and what the work involved, reaches them where a generic gallery cannot."),
    ("We get seasonal pages up ahead of the rush", "Spring cleanups, aeration, leaf removal, and snow plowing where it applies. Each page goes up well before its season, and your profile posts follow the same calendar."),
    ("We keep reviews coming all season", "Whoever is on site asks when the job is done, and a text follows with a link. Project customers get asked with the finished work fresh. Mowing customers get asked once, after a few good visits."),
    ("We report calls and quote requests", "Each month you see where you rank across your towns, how that moved, and how many people called or asked for a quote. Traffic stays off the report because nobody hires a crew from traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["landscaping near me", "lawn care near me", "lawn mowing service", "yard cleanup", "landscaping companies near me", "spring cleanup", "mulch installation", "how much does landscaping cost"],
  "specialty_searches": ["paver patio installation", "retaining wall contractor", "french drain installation", "sod installation", "sprinkler repair", "outdoor lighting installation", "lawn aeration and overseeding", "leaf removal service", "commercial grounds maintenance", "snow plowing", "hardscaping", "jardinería"],
  "searches_note": "Put your town or city on the end of any of these and that is the search. The specialty ones have fewer companies after them, and many lead to bigger jobs. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "A primary category that fits your main work, the jobs you do listed as services, true hours, job photos by town, and seasonal posts. This is what wins the map."),
    ("Job and season pages", "One page for each kind of work you want more of, plus pages ready before each busy season. This is what wins the listing under the map."),
    ("Town pages", "One page for each town your crews work, with real jobs from that town wherever you have them."),
    ("Listings that match", "The same name, address, and phone number across the directories Google checks, including the home service ones people use for quotes."),
    ("Review generation", "A request after each finished project and a well-timed ask for mowing customers, so reviews keep coming through the season."),
    ("Your website", "Built for local search, with a call button up top, a quote form, your past work by town, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which landscaping companies this is for",
  "fit_yes": [
    "A lawn or project company with real crews and real jobs to photograph",
    "You have room for more work, or you want better work than you have now",
    "You would rather own your calls than buy leads other companies also get",
    "You will give it three to six months before deciding",
  ],
  "fit_no": [
    "You need the calendar full by next week. Ads do that better",
    "You want pages that promise a perfect lawn",
    "You want to list an address in a town you never work",
    "You want bought reviews, or a town name stuffed into your business name",
  ],

  "faq": [
    ("Should we go after lawn care searches or landscaping searches?", "Whichever work pays you best, and usually some of both. People use the two words differently, so each kind of work gets its own pages. Your primary category follows your main line of work."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Job pages and town pages take longer and keep building."),
    ("We are booked all summer. Why would we want more calls?", "More calls let you choose. You can take the jobs that pay better and drop the ones that do not. They also help fill the slower weeks at the start and end of the season."),
    ("Can we rank in towns where we have no office?", "Yes, with limits. Google weighs distance on the map, so nearby towns come first. A page for each town, with real jobs and reviews from there, can win the listings under the map. A rented mailbox or virtual office can get the profile suspended."),
    ("Does this do anything for us in winter?", "Yes. People plan spring projects over the winter and look for quotes early. Where it snows, plowing and removal get searched too. Winter is also when your crews have time to send us photos and details."),
    ("Do we need professional photos?", "No. Phone photos from real jobs work fine, as long as they are clear and honest. We tell your crews what to shoot, and we ask for the town and the kind of work with each one."),
    ("Should we list our prices?", "Only if you want to. Some companies give a starting price for mowing or cleanups, and others explain what drives the cost of a patio or a wall. Both answer what people are typing, and you decide."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the crew they call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the landscapers showing above you on the map.",
}

INSURANCE_AGENTS = {
  "slug": "local-seo-for-insurance-agents",
  "title": "Local SEO for Insurance Agents | LocalScaling",
  "meta": "Local SEO for insurance agents and agencies. We get your agency into the Google map pack and the search results under it, in the towns you write business in, for the lines you want more of. Starting at $1,500/mo.",
  "crumb": "Insurance agents",
  "eyebrow": "Local SEO for insurance agents",
  "h1": "Local SEO for insurance agents",
  "lede": "Someone who just bought a house, a car, or a business searches on a phone and calls an agency from the map. Someone unhappy with a renewal reads the pages under it and picks who to ask for a quote. We get your agency into both places, in the towns where you already write policies.",
  "short": "insurance agencies",
  "industry_value": "Insurance",
  "you": "Your agency",

  "pack_search": "insurance agency near me",
  "pack_rows": [("Your agency", "Insurance agency · 0.8 mi"), ("Another agency", "Auto insurance agency · 1.9 mi"), ("Another agency", "Insurance broker · 3.1 mi")],
  "organic_rows": [("Home and auto insurance in your town", "youragency.com"), ("Best insurance agents near you", "a directory"), ("Another agency", "anotheragency.com")],
  "pack_note": "Three spots. Someone with a closing date this week calls one of these.",
  "both_intro": "When someone searches for insurance, Google shows the map first and the regular results under it. The person who needs proof of coverage by Friday calls from the map. The person shopping a renewal, or setting up a new business, reads the sites under it and calls the agency that explained things plainly. An agency that holds a spot in both gets both calls.",

  "timeline": [(1, 2, "build", "Profile, pages"), (3, 8, "peak", "Home buying and moves"), (9, 9, "quiet", "Reviews"), (10, 12, "peak", "Open enrollment")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. The profile and pages are built in January and February, home purchases and moves keep home and auto calls busy from March to August, September is a good month for reviews, and Medicare and health insurance enrollment fill October to December.",
  "timeline_caption": "The general shape of a year for an agency that writes personal lines and some health. Renewals land every month, each on its own date, and commercial work follows your clients' policy dates. Build early so the pages are ready before the spring moves.",

  "intent": [
    ("insurance agency near me", "Someone who needs a policy soon and wants a person to talk to", "Your Google Business Profile"),
    ("home insurance [city]", "A buyer with a closing date and a lender asking for proof of coverage", "A service page"),
    ("insurance for contractors [city]", "A business owner who needs a certificate before a job can start", "A service page"),
    ("why did my car insurance go up", "Someone with a renewal notice deciding whether to shop around", "A plain answer page"),
    ("medicare agent [city]", "Someone turning 65, or helping a parent, who wants it explained in person", "A service page"),
    ("insurance agent in [the town next door]", "Someone who wants an agent they could meet nearby", "A city page"),
  ],

  "why_eyebrow": "Why insurance is different",
  "why_h2": "People shop for insurance when their life changes",
  "why_paragraphs": [
    "Most people do not think about insurance until they have to. A new house, a new car, a teenager with a new license, a wedding, a baby, a new business. Each of those sends someone to a search bar, often with a deadline attached.",
    "The other big trigger is a renewal notice with a higher number on it. That person is in no rush. They read pages, compare a few agencies, and look through reviews for signs that someone will answer the phone when they have a claim.",
    ("pull", "A national carrier can outspend you on ads. It cannot sit on every street the way the map needs."),
    "Every line is its own search. Home, auto, life, health, Medicare, and commercial are typed by different people, and a page called insurance services tells none of them they are in the right place. Captive and independent agents also play by different rules. Captive agents usually work inside the carrier's brand rules, and some carriers manage the website for them, so the work starts with what you are allowed to change.",
  ],

  "leaks_h2": "Six things we find on most insurance agency profiles",
  "leaks_intro": "Each one is easy to miss. Together they send the quote request to the agency across town.",
  "leaks": [
    ("Duplicate listings from the carrier", "Carriers and listing services sometimes create profiles for agents, and old ones linger after a move or a switch. Two listings for one office split the reviews and leave Google unsure which one is real."),
    ("An old name that never left the directories", "Agents who go independent, or buy a book from a retiring agent, often leave the old name and phone number out there for years. The mismatch drags the profile down."),
    ("One page for every line", "Home, auto, life, and business all on a single page. Google picks one page to show for a search, and a page about every policy gives it no reason to pick yours for any of them."),
    ("Reviews kept on a private widget", "Some review tools collect feedback on a page Google never sees. Reviews on your Google profile are the ones that help on the map, so that is where the ask should point."),
    ("No people on the profile", "Insurance is bought from a person. Stock photos and no faces give the shopper nothing to go on. Real photos of the office and the team make the call feel safe."),
    ("Showing up for lines you do not write", "An agency that only writes personal lines and ranks for business insurance wastes the caller's time and yours. The categories and pages should match the policies you can actually quote."),
  ],

  "how_h2": "Built around how people find an insurance agent",
  "how": [
    ("We set up the categories and the profile", "Insurance agency as the primary for most offices, or Insurance broker if that is how you work. Auto insurance agency, Home insurance agency, Life insurance agency, or Health insurance agency as secondaries only for lines you really write. Your hours say when a person will answer."),
    ("We build a page for each line you write", "Home, auto, renters, umbrella, life, Medicare, and commercial lines like general liability or workers comp, only for what you quote. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We build a page for each town you write in", "People like an agent they could meet in person, even if they never do. A page for each town you serve, with what people there tend to need, reaches them before they call anyone else."),
    ("We work inside your carrier's rules", "If you are captive, we read the brand rules and check what the carrier already manages before we touch anything. If you are independent, we make it clear which carriers you can quote, with nothing on the page a carrier would object to."),
    ("We keep reviews coming", "A text with a link goes out after a policy is bound or a claim is handled well. Replies thank the person and never mention their policy, their claim, or their health."),
    ("We report calls and quote requests", "Each month you see where you rank across your towns, how that moved, and how many people called or asked for a quote. Traffic stays off the report because nobody buys a policy from traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["insurance agency near me", "insurance agent near me", "car insurance near me", "home insurance quote", "cheap auto insurance", "renters insurance", "life insurance agent", "insurance office open saturday"],
  "specialty_searches": ["commercial insurance for contractors", "general liability insurance for small business", "workers comp insurance", "medicare supplement agent", "business owners policy", "umbrella insurance", "flood insurance", "sr22 insurance", "classic car insurance", "landlord insurance", "high risk auto insurance", "seguro de auto"],
  "searches_note": "Add your town or city to any of these and that is the search. The specialty ones have fewer agencies after them, and many bring bigger policies or a whole household. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that match the lines you write, true hours, the policies people look for listed as services, real photos of your office and team, and regular posts. This is what wins the map."),
    ("Line of business pages", "One page for each kind of policy you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("Town pages", "One page for each town you write business in, so people nearby can find an agent close to them."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks, with old carrier and former agency listings cleaned up."),
    ("Review generation", "A request after each new policy or well handled claim, with replies that never mention coverage or claims."),
    ("Your website", "Built for local search, with a quote form, a call button up top, your license number, the carriers you work with, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which insurance agencies this is for",
  "fit_yes": [
    "An independent agency, or a captive agent whose carrier lets you market locally",
    "You have licensed staff with time to answer more calls",
    "You want quote requests from your own profile instead of shared leads",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need new policies this week. Ads or bought leads do that faster",
    "You want pages that promise the lowest rate in town",
    "You want an office address in a town where nobody works",
    "You want paid reviews or a city name added to your agency name",
  ],

  "faq": [
    ("We are a captive agent. Can we still do local SEO?", "Usually, yes. What you can change depends on your carrier. Some manage the website or the listing for you, and some leave more of it to the agent. We start from your brand guide and agreement, and anything unclear goes to the carrier before we change it."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Line pages and town pages take longer and keep building."),
    ("We just went independent. What happens to our old listings?", "We find the old profile and every directory listing with the former name or number, then update or merge them carefully. Some of it may belong to the carrier, and we tell you what can move with you before anything changes."),
    ("Can you help us win more commercial business?", "Partly. The categories and pages decide which searches you show up for, so we build more around the commercial lines you want. Personal lines calls still come."),
    ("Can we list the carriers we write with?", "Usually yes, as long as your appointments are current and the carrier allows it. A page that says who you can quote helps people who already have a carrier in mind."),
    ("We serve clients by phone across the state. Do we still need town pages?", "The map still weighs distance from your office, so nearby towns come first. For clients further out, pages for each line of business do more of the work, along with reviews from people across the state."),
    ("Do you write about coverage on our site?", "We write in plain words about what each policy is for and when people usually need it. You approve anything about coverage before it publishes, and nothing goes up that your carriers' rules do not support."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the agent they call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three agencies showing above you on the map.",
}

FINANCIAL_ADVISORS = {
  "slug": "local-seo-for-financial-advisors",
  "title": "Local SEO for Financial Advisors | LocalScaling",
  "meta": "Local SEO for financial advisors and planning firms. We get your practice into the Google map pack and the search results under it, in the towns your clients live in, for the kind of planning you want more of. Starting at $1,500/mo.",
  "crumb": "Financial advisors",
  "eyebrow": "Local SEO for financial advisors",
  "h1": "Local SEO for financial advisors",
  "lede": "Someone who just inherited money, sold a business, or got a retirement date searches for an advisor nearby and looks at the map. Then they read the pages under it for weeks before they book a call. We get your practice into both places, in the towns where your clients already live.",
  "short": "advisory firms",
  "industry_value": "Accounting or finance",
  "you": "Your practice",

  "pack_search": "financial advisor near me",
  "pack_rows": [("Your practice", "Financial planner · 0.7 mi"), ("Another firm", "Financial consultant · 1.8 mi"), ("Another firm", "Investment service · 3.0 mi")],
  "organic_rows": [("Retirement planning in your town", "yourpractice.com"), ("Top rated financial advisors near you", "a directory"), ("Another firm", "anotherfirm.com")],
  "pack_note": "Three spots. Someone with a rollover form on the kitchen table looks here first.",
  "both_intro": "When someone searches for a financial advisor, Google shows the map first and the regular results under it. Very few people hire an advisor from the map alone. They use it to see who is close, then read the sites under it to learn how each firm works, how it is paid, and who they would sit across from. A practice that holds a spot in both gets the first meeting.",

  "timeline": [(1, 2, "build", "Profile, pages"), (3, 4, "peak", "Tax season"), (5, 8, "quiet", "Reviews, guides"), (9, 12, "peak", "Year-end planning")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. The profile and pages are built in January and February, tax season keeps people thinking about money in March and April, May to August goes to reviews and guides, and year-end planning fills September to December.",
  "timeline_caption": "The general shape of a year for a planning practice. Retirements, inheritances, and job changes land in any month, so the pages need to be ready all year. People think hardest about money around tax time and as the year closes.",

  "intent": [
    ("financial advisor near me", "Someone ready to talk to a person who is close enough to meet", "Your Google Business Profile"),
    ("fee only financial planner [city]", "Someone who already knows how they want an advisor to be paid", "A service page"),
    ("401k rollover help [city]", "Someone who just left a job and has a form to fill out", "A service page"),
    ("how much does a financial advisor cost", "Someone deciding whether advice is worth paying for", "A plain answer page"),
    ("financial advisor for small business owners", "An owner thinking about a sale, a succession, or their own retirement", "A specialty page"),
    ("financial planner in [the town next door]", "Someone who wants an advisor they can see in person", "A city page"),
  ],

  "why_eyebrow": "Why financial advice is different",
  "why_h2": "Nobody hires an advisor on the first visit",
  "why_paragraphs": [
    "Most people go looking for an advisor after something changes. A retirement date, an inheritance, a divorce, a business sale, a new job with a pile of stock. They search with real money on the line, and they are careful about who they call.",
    "So they read. They look at how you are paid, who you work with, what a first meeting looks like, and whether you seem like someone they could trust for twenty years. A thin site with a stock photo of a sunset gives them nothing to go on.",
    ("pull", "The map shows them you are close. Your pages show them you are the right person."),
    "Rules shape all of it. What you can say, how you can use reviews, and who controls your listing depend on how you are registered and which firm you work through. Some advisors at large firms cannot touch their own website. Every word we write goes to your compliance team before it goes live.",
  ],

  "leaks_h2": "Six things we find on most advisor profiles",
  "leaks_intro": "None of them look urgent. Together they send the careful reader to the firm across town.",
  "leaks": [
    ("A category that says nothing", "Many practices sit under a broad finance category, or a category picked by whoever set up the profile years ago. Financial planner and Financial consultant tell Google what you do."),
    ("Old listings from a former firm", "Advisors who change firms or go independent often leave a profile and a dozen directory listings under the old name. Those keep collecting searches and sending them nowhere."),
    ("One page for everything", "Retirement planning, investment management, tax planning, and estate coordination all on one services page. Google picks one page per search, and that page is a poor match for all of them."),
    ("Nothing about how you are paid", "Fee only, fee based, flat fee, or a percentage of assets. People search for these words, and a site that never says which one you are loses them."),
    ("No faces", "People want to see the advisor they would hire. A site with no team photos and no plain bios makes a careful reader wonder who they would actually be talking to."),
    ("Reviews nobody thought about", "Some firms never ask, and some ask with no plan for compliance. Both leave the profile thin. A clear, approved process fixes it."),
  ],

  "how_h2": "Built around how people choose an advisor",
  "how": [
    ("We set up the profile inside your rules", "Financial planner or Financial consultant as the primary, with Investment service or others only where they fit the work you do. Hours, photos, and a description your compliance team has signed off on."),
    ("We build a page for each kind of planning", "Retirement income, rollovers, investment management, tax planning, business owner planning, and planning after a loss or a divorce, only for the work you do. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We answer the questions people ask before they call", "How you are paid, what a first meeting covers, who you work best with, and what happens after they say yes. Plain answers here do more than any slogan."),
    ("We build a page for each town your clients live in", "People like an advisor they could visit, even if most meetings end up on video. A page for each town you serve reaches them close to home."),
    ("We set up reviews with your compliance team", "If your firm allows reviews, we build a simple, approved way to ask, and replies that never mention a client's money or accounts. If it does not, we lean on everything else."),
    ("We report calls and booked meetings", "Each month you see where you rank across your towns, how that moved, and how many people called or booked a meeting. Traffic stays off the report because nobody hires an advisor from traffic."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["financial advisor near me", "financial planner near me", "wealth management near me", "retirement planner near me", "investment advisor near me", "fiduciary financial advisor", "financial advisor for retirement", "how much does a financial advisor cost"],
  "specialty_searches": ["fee only financial planner", "flat fee financial advisor", "401k rollover advice", "retirement income planning", "social security claiming advice", "roth conversion planning", "financial advisor for doctors", "financial advisor for business owners", "financial planning after divorce", "inheritance financial advice", "stock options advisor", "asesor financiero"],
  "searches_note": "Add your town or city to any of these and that is the search. The specialty ones have fewer firms after them, and they bring the clients who fit you best. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Categories that fit your practice, true hours, real photos of your office and team, the planning you offer listed as services, and posts your compliance team approves. This is what wins the map."),
    ("Planning pages", "One page for each kind of planning you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("Town pages", "One page for each town your clients live in, so people nearby find an advisor close to them."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks, with old listings from former firms cleaned up."),
    ("Review process", "An approved way to ask clients for reviews where your firm allows it, and replies that stay inside the rules."),
    ("Your website", "Built for local search, with plain bios, how you are paid, what a first meeting looks like, a booking link, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which advisory practices this is for",
  "fit_yes": [
    "An independent practice, or an advisor whose firm lets you market locally",
    "You have room for new clients and a clear idea of who you serve best",
    "Your compliance team can review pages in a reasonable time",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need new clients this month. Referrals and events do that faster",
    "You want pages that talk about returns or beating the market",
    "You want an office listed in a town where nobody works",
    "You want reviews bought, traded, or written by friends",
  ],

  "faq": [
    ("Are we allowed to ask clients for Google reviews?", "Often yes, with conditions that depend on how you are registered and what your firm allows. Your compliance team decides how we ask, what replies say, and whether reviews appear on your site. We never offer anything in return for a review."),
    ("How long until we get more calls?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Planning pages and town pages take longer and keep building."),
    ("Our firm controls our website. Can we still do this?", "Usually some of it. Many firms let advisors run their own Google profile, and some allow local pages or a separate site. We start from your firm's marketing rules and ask before we change anything."),
    ("We just went independent. What happens to the old listings?", "We find the old profile and the directory listings with your former firm's name or number, then update or remove them carefully. Some of them may belong to the old firm, and we tell you which before anything changes."),
    ("Most of our meetings are on video. Does local search still matter?", "Yes. People still search for an advisor near them, and many want the option of meeting in person. Your profile wins nearby searches, and your planning pages reach people further out."),
    ("Should we list our fees?", "Only if you want to. Some firms show a starting fee or how fees are worked out, and others explain it on a call. People search for how advisors are paid, so a plain page on it helps either way."),
    ("Who approves what goes on the site?", "You and your compliance team, every time. We write in plain words about what you do and who you help, with no talk of returns, and nothing goes live until it is approved."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the advisor they call first.",
  "cta_p": "Start with a free audit of your profile, your listings, and the three firms showing above you on the map.",
}

ORTHODONTISTS = {
  "slug": "local-seo-for-orthodontists",
  "title": "Local SEO for Orthodontists | LocalScaling",
  "meta": "Local SEO for orthodontists. We get your practice into the Google map pack and the search results under it, in the towns your patients live in, for braces, aligners, and the cases you want more of. Starting at $1,500/mo.",
  "crumb": "Orthodontists",
  "eyebrow": "Local SEO for orthodontists",
  "h1": "Local SEO for orthodontists",
  "lede": "A parent whose dentist mentioned braces searches on a phone that night, looks at the map, and reads the reviews. An adult who has wanted straighter teeth for years reads the pages under it for weeks. We get your practice into both places, in the towns your patients drive in from.",
  "short": "orthodontic practices",
  "industry_value": "Dental",
  "you": "Your practice",

  "pack_search": "orthodontist near me",
  "pack_rows": [("Your practice", "Orthodontist · 0.9 mi"), ("Another practice", "Orthodontist · 2.2 mi"), ("A general dentist", "Dentist · 3.4 mi")],
  "organic_rows": [("Braces and Invisalign for kids and adults in your town", "yourpractice.com"), ("Best orthodontists near you", "a directory"), ("Another practice", "anotherpractice.com")],
  "pack_note": "Three spots. A parent with a referral slip in hand still checks these first.",
  "both_intro": "When someone searches for an orthodontist, Google shows the map first and the regular results under it. Parents use the map to see who is close to home and school, then read the reviews. Adults thinking about aligners read the sites under it to learn about cost, time, and what treatment looks like. A practice that holds a spot in both gets the consult.",

  "timeline": [(1, 2, "peak", "New benefits"), (3, 4, "build", "Profile, pages"), (5, 5, "quiet", "Reviews"), (6, 8, "peak", "Summer starts"), (9, 10, "quiet", "Early checks"), (11, 12, "peak", "Benefits end")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. The profile and pages are built in March and April, May goes to reviews, summer brings the most new starts for kids out of school, September and October are good months for early checks, and November to February fill with families using benefits before they end and after they reset.",
  "timeline_caption": "The general shape of a year for an orthodontic practice. Adults start treatment in any month, so the pages need to be ready all year. Families plan around school and around benefits, and a build in early spring is in place for the summer rush.",

  "intent": [
    ("orthodontist near me", "A parent who just heard the word braces from the family dentist", "Your Google Business Profile"),
    ("Invisalign [city]", "An adult who has thought about it for a long time and wants to know the cost", "A service page"),
    ("braces for kids [city]", "A parent comparing two or three practices before a free consult", "A service page"),
    ("how much do braces cost", "Someone deciding whether treatment fits the family budget", "A plain answer page"),
    ("adult braces [city]", "Someone who wants it done right and wants to know if it shows", "A service page"),
    ("orthodontist in [the town next door]", "A family who wants appointments close to school", "A city page"),
  ],

  "why_eyebrow": "Why orthodontics is different",
  "why_h2": "Two very different people search for you",
  "why_paragraphs": [
    "Most of your patients start with a parent. A dentist mentions crowding, or a friend's child gets braces, and the parent searches that night. The American Association of Orthodontists suggests a child's first orthodontic check no later than age seven, so some of those parents are looking well before treatment starts.",
    "The other patient is an adult. They have thought about straightening their teeth for years, and now they compare clear aligners, braces, and cost. They read more, they ask more questions, and they often pay for it themselves.",
    ("pull", "Treatment can run for a long time. Parents want to like the office before they sign up."),
    "Your competition is wider than the orthodontist down the road. General dentists offer aligners, and some aligners are sold by mail. The map and a clear page about specialty training, the consult, and payment plans are where a specialist makes the case for a visit.",
  ],

  "leaks_h2": "Six things we find on most orthodontic practice profiles",
  "leaks_intro": "Each one looks minor. Together they send the parent to the practice across town.",
  "leaks": [
    ("Listed as a dentist", "Some practices sit under Dentist or Dental clinic. Orthodontist is its own category, and it is the one that matches the search."),
    ("Satellite offices with the wrong hours", "Many practices see patients in a second office a few days a week. If the profile says it is open every day, people call to an empty office and Google gets mixed signals."),
    ("The doctor and the practice split apart", "A profile for the orthodontist and another for the practice, with different phone numbers. Reviews land on both, and neither gets strong."),
    ("One page for all treatment", "Braces, clear aligners, early treatment, and retainers on a single page. Google picks one page to show for a search, and a page about everything is a weak match for each one."),
    ("Nothing about cost or payment", "Cost is the first question most families ask. A site that never mentions consults, insurance, or monthly payment plans sends them to the practice that does."),
    ("Reviews asked for once, at the end", "Treatment runs for months, and many practices only ask on the day braces come off. Good moments come earlier too, and a steady flow of reviews does more than a burst."),
  ],

  "how_h2": "Built around how families and adults choose an orthodontist",
  "how": [
    ("We set up the categories and the profile", "Orthodontist as the primary category. Your hours for each office as they really are, photos of the team and the treatment area, and the treatments people search for listed as services."),
    ("We build a page for each treatment", "Braces for kids and teens, clear aligners, adult orthodontics, early treatment, and retainers, only for what you offer. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We answer the money questions", "What a consult covers, whether it is free, how insurance usually works for orthodontics, and whether you offer monthly payments. Plain answers on the page bring in families who would otherwise just call around."),
    ("We give every office its own presence", "Each office gets its own profile, its own page, and its own reviews, with true hours. We also build pages for the towns and school areas your families come from."),
    ("We ask for reviews at the good moments", "Starting treatment, a milestone, and the day braces come off. A text with a link goes to the parent or the adult patient, and replies never confirm who is a patient."),
    ("We report calls and booked consults", "Each month you see where you rank across your towns, how that moved, and how many people called or booked a consult. Traffic stays off the report because nobody starts treatment from traffic."),
  ],

  "searches_h2": "What your next patient is typing",
  "searches": ["orthodontist near me", "braces near me", "Invisalign near me", "free orthodontic consultation", "orthodontist that takes my insurance", "braces cost", "clear aligners near me", "orthodontist open Saturday"],
  "specialty_searches": ["adult braces", "early orthodontic treatment", "braces for teens", "ceramic braces", "lingual braces", "Invisalign Teen", "retainer replacement", "orthodontist payment plans", "overbite correction", "palate expander", "second opinion orthodontist", "ortodoncista cerca de mi"],
  "searches_note": "Add your town or city to any of these and that is the search. The specialty ones have fewer practices after them, and many bring a full case. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Orthodontist as the primary category, true hours for every office, real photos of the team, the treatments people search for listed as services, and regular posts. This is what wins the map."),
    ("Treatment pages", "One page for each treatment you want more of, written for the parent or adult typing the search. This is what wins the listing under the map."),
    ("Town pages", "One page for each town your families come from, so parents nearby can find an office close to home and school."),
    ("Listings that match", "One name, address, and phone number per office across the directories Google checks, with old doctor and practice listings merged or cleaned up."),
    ("Review generation", "Requests at the start of treatment, at milestones, and on the day braces come off, with replies that never confirm who is a patient."),
    ("Your website", "Built for local search, with your specialty training up front, consult booking, a page on cost and payment, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which orthodontic practices this is for",
  "fit_yes": [
    "A practice with one office, or a main office and a few satellites",
    "You have chair time for more consults and new starts",
    "You want more of a certain case, like adult aligners or early treatment",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need new starts this month. Ads do that faster",
    "You want pages that promise a finish date or a perfect smile",
    "You want a profile for an office that is not staffed",
    "You want reviews traded for discounts or gifts",
  ],

  "faq": [
    ("Most of our patients come from dentist referrals. Do we need this?", "Referrals still matter, and many referred parents search your name before they call. Your profile and reviews decide whether they book with you or with someone closer. Local search also brings families who never had a referral."),
    ("How long until we get more consults?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Treatment pages and town pages take longer and keep building."),
    ("We have satellite offices open two days a week. Can each one have a profile?", "Yes, if the office is staffed during the hours it lists. Each one gets true hours, its own phone number if it has one, and its own page. An office with no staff should never be listed."),
    ("General dentists near us offer Invisalign. Can we still win those searches?", "Often, yes. Orthodontist is its own category, and your pages can explain what a specialist does and who treatment is right for. The map still weighs distance, so the towns closest to you come first."),
    ("We already have a dental marketing company. Is this any different?", "Dental marketing usually targets cleanings and checkups. Orthodontic searches are fewer, come from parents and adults weighing a long treatment, and need their own category, pages, and review timing. We build for those searches only."),
    ("Can we post before and after photos?", "Only with written consent from the patient, or from a parent for a child. Photos of the office and the team do a lot of the work too."),
    ("Should we list prices?", "That is up to you. Many practices explain what changes the cost, what the consult covers, and whether they offer payment plans. People search for cost, so a plain page on it helps either way."),
    ("Do you write about treatment on our site?", "We write treatment pages and town pages in plain words. You approve anything clinical before it publishes, and we make no claims about outcomes or finish dates."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the practice parents call first.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three practices showing above you on the map.",
}

GARAGE_DOORS = {
  "slug": "local-seo-for-garage-door-companies",
  "title": "Local SEO for Garage Door Companies | LocalScaling",
  "meta": "Local SEO for garage door companies. We get your company into the Google map pack and the search results under it, in the towns your techs cover, for spring repairs, openers, and new doors. Starting at $1,500/mo.",
  "crumb": "Garage door companies",
  "eyebrow": "Local SEO for garage door companies",
  "h1": "Local SEO for garage door companies",
  "lede": "A homeowner with a car stuck behind a door that will not open grabs a phone and calls a company from the map. A family thinking about a new door reads the pages under it, looks at styles and prices, and asks two or three companies to come out. We get your company into both places, in the towns your trucks already drive.",
  "short": "garage door companies",
  "industry_value": "Other trade",
  "you": "Your company",

  "pack_search": "garage door repair near me",
  "pack_rows": [("Your company", "Garage door supplier · 1.1 mi"), ("Another company", "Garage door supplier · 2.6 mi"), ("A general contractor", "General contractor · 3.8 mi")],
  "organic_rows": [("Garage door spring repair, same day in your town", "yourcompany.com"), ("Best garage door companies near you", "a directory"), ("Another company", "anothercompany.com")],
  "pack_note": "Three spots. Someone late for work with the car stuck inside calls one of these.",
  "both_intro": "When someone searches for garage door repair, Google shows the map first and the regular results under it. The person with a broken spring calls from the map, often within a minute. The person shopping for a new door or opener reads the sites under it and compares a few companies. A company that holds a spot in both gets the emergency call and the bigger job.",

  "timeline": [(1, 2, "peak", "Cold repairs"), (3, 4, "build", "Profile, pages"), (5, 8, "peak", "New doors, openers"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Cold snaps")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. January and February bring repair calls on cold mornings, the profile and pages are built in March and April, May to August is the main season for new doors and openers, September and October go to reviews, and November and December bring cold snap repairs again.",
  "timeline_caption": "The general shape of a year for a garage door company in a place with real winters. Broken springs and stuck doors happen in every month, so the profile has to be ready all year. A build in early spring is in place before people start planning new doors.",

  "intent": [
    ("garage door repair near me", "Someone whose door will not open and who needs a truck today", "Your Google Business Profile"),
    ("garage door spring repair [city]", "Someone who heard a loud bang and found a snapped spring", "A service page"),
    ("garage door opener installation [city]", "A homeowner whose old opener died or who wants one that works from a phone", "A service page"),
    ("new garage door cost", "A family weighing a new door against one more repair", "A plain answer page"),
    ("insulated garage doors [city]", "Someone who uses the garage as a gym, a shop, or a laundry room", "A service page"),
    ("garage door repair in [the town next door]", "Someone who wants a company close enough to come out this afternoon", "A city page"),
  ],

  "why_eyebrow": "Why garage doors are different",
  "why_h2": "Half your calls are emergencies, half are shopping",
  "why_paragraphs": [
    "A broken spring or a door off its track leaves a car stuck inside or a house open to the street. The person searching wants someone today. They look at the map, check the stars, and call the first company that seems close and honest.",
    "A new door is a different sale. People look at styles, insulation, windows, and price, and they want to see doors you have put on houses like theirs. They read the pages under the map and ask a few companies for a quote.",
    ("pull", "Homeowners have heard about the low price on the phone that grows at the door. They look for signs you are not that company."),
    "The map in this trade is crowded. Some listings belong to call centers that pass the job to whoever is free, and some have no real office behind them. A real company with a true address, real photos of its trucks and its work, and recent reviews from nearby has the better case.",
  ],

  "leaks_h2": "Six things we find on most garage door company profiles",
  "leaks_intro": "Each one looks minor. Together they send the call to the company across town.",
  "leaks": [
    ("The wrong primary category", "Some companies sit under a general contractor or handyman category. Garage door supplier fits most garage door companies, and it matches what people search for."),
    ("No pages for the jobs that pay", "Springs, openers, cables, new doors, and commercial doors all on one page. Google picks one page to show for a search, and a page about everything is a weak match for each one."),
    ("Hours that say open all night", "Some profiles list 24 hours when nobody answers after six. People call, get voicemail, and call the next company. If you do run after hours, the profile should say so and the phone should be answered."),
    ("Stock photos", "Photos of doors you never installed and a truck that is not yours. Real photos of your crew, your vans, and finished jobs tell people you are a real local company."),
    ("Nothing about price", "People ask about the service call fee and what a spring costs before anything else. A site that never mentions how you price sends them to the company that does."),
    ("Reviews that stopped", "A burst of reviews two years ago and nothing since. Every repair is a chance to ask, and a steady flow of recent reviews does more than an old pile."),
  ],

  "how_h2": "Built around how homeowners pick a garage door company",
  "how": [
    ("We set up the categories and the profile", "Garage door supplier as the primary category, your true hours, the services people search for listed one by one, and photos of your crew, trucks, and finished doors."),
    ("We build a page for each service", "Spring repair, opener repair and installation, cable and roller repair, new doors, and commercial doors, only for what you do. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We answer the price questions", "How your service call works, what changes the cost of a repair, and what goes into the price of a new door. Plain answers bring in people who would otherwise call around and pick the lowest number."),
    ("We build pages for the towns you cover", "One page for each town your techs drive to, with work you have done there. Your profile keeps your real address, and the pages reach the towns around it."),
    ("We ask for reviews after every job", "A text with a link goes out when the door is working again. Reviews that mention the town and the job help the most, and you never pay or trade anything for them."),
    ("We report calls and booked jobs", "Each month you see where you rank across your towns, how that moved, and how many people called. Traffic stays off the report because nobody fixes a door from traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["garage door repair near me", "garage door spring repair", "garage door won't open", "garage door opener repair", "new garage door", "garage door off track", "same day garage door repair", "garage door installation"],
  "specialty_searches": ["broken garage door spring", "garage door cable repair", "garage door roller replacement", "garage door panel replacement", "smart garage door opener", "insulated garage doors", "carriage style garage doors", "garage door weather seal", "commercial garage door repair", "roll up door repair", "garage door keypad not working", "reparacion de puertas de garaje"],
  "searches_note": "Add your town or city to any of these and that is the search. The specialty ones have fewer companies after them, and many turn into a bigger job. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Garage door supplier as the primary category, true hours, the services people search for, real photos of your crew and work, and regular posts. This is what wins the map."),
    ("Service pages", "One page for each service you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("Town pages", "One page for each town your trucks cover, so people nearby can see you work on their street."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks, with old numbers and duplicate listings cleaned up."),
    ("Review generation", "A request after every job, sent while the customer is still glad the door works, with replies from you on each one."),
    ("Your website", "Built for local search, with a click to call button up top, a page on how you price, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which garage door companies this is for",
  "fit_yes": [
    "A company with its own trucks, techs, and a real address",
    "You have room on the schedule for more repair calls or installs",
    "You want more of a certain job, like new doors or commercial work",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need the phone to ring this week. Ads do that faster",
    "You want listings at addresses where nobody works",
    "You sell leads on to other companies",
    "You want reviews traded for discounts or gifts",
  ],

  "faq": [
    ("We already run Google ads. Do we need this?", "Ads stop the day you stop paying. The map and the results under it keep sending calls, and many people scroll past the ads to the map. Most companies do best with both, and the ads can shrink as the organic calls grow."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and town pages take longer and keep building."),
    ("We cover towns where we have no office. Can we show up there?", "In the results under the map, yes, with a good page for each town. On the map, distance from your address counts, so the closest towns come first. A second listing needs a real staffed office, and a mailbox or virtual office can get the whole profile suspended."),
    ("The map is full of listings that are not real companies. What can we do?", "You can report listings that break Google's rules, and we show you how. The steadier answer is a profile that is clearly real: a true address, real photos, and recent reviews from nearby. That is the profile people trust when they call."),
    ("Should we list our prices?", "That is up to you. Many companies explain the service call fee and what changes the cost of a repair or a new door. People search for price, so a plain page on it helps either way."),
    ("We do commercial doors too. Can that have its own pages?", "Yes. Commercial searches are a separate set of words and a separate customer. They get their own pages, and the profile lists the services."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the company people call when the door will not open.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three companies showing above you on the map.",
}

WATER_DAMAGE = {
  "slug": "local-seo-for-water-damage-restoration-companies",
  "title": "Local SEO for Water Damage Restoration Companies | LocalScaling",
  "meta": "Local SEO for water damage restoration companies. We get your company into the Google map pack and the search results under it, in the towns your crews cover, for burst pipes, flooded basements, and sewage backups. Starting at $1,500/mo.",
  "crumb": "Water damage restoration",
  "eyebrow": "Local SEO for water damage restoration",
  "h1": "Local SEO for water damage restoration companies",
  "lede": "A homeowner standing in an inch of water at two in the morning searches on a phone, looks at the map, and calls whoever answers first. A property manager with a slow leak behind a wall reads the pages under it and checks who knows insurance work. We get your company into both places, in the towns your crews can reach fast.",
  "short": "restoration companies",
  "industry_value": "Restoration",
  "you": "Your company",

  "pack_search": "water damage restoration near me",
  "pack_rows": [("Your company", "Water damage restoration service · 1.0 mi"), ("Another company", "Water damage restoration service · 2.4 mi"), ("A carpet cleaner", "Carpet cleaning service · 3.6 mi")],
  "organic_rows": [("Emergency water removal and drying in your town", "yourcompany.com"), ("Best water damage companies near you", "a directory"), ("Another company", "anothercompany.com")],
  "pack_note": "Three spots. Someone with water spreading across the floor calls one of these and stops looking.",
  "both_intro": "When someone searches for water damage help, Google shows the map first and the regular results under it. The person with a burst pipe calls from the map within minutes. The person with a stain on the ceiling or a musty basement reads the sites under it to learn what it costs and how insurance works. A company that holds a spot in both gets the emergency call and the bigger claim.",

  "timeline": [(1, 2, "peak", "Burst pipes"), (3, 4, "build", "Profile, pages"), (5, 6, "quiet", "Reviews"), (7, 9, "peak", "Storms"), (10, 10, "quiet", "Prep"), (11, 12, "peak", "Freezes")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. January and February bring burst pipe calls, the profile and pages are built in March and April, May and June go to reviews, July to September bring storm calls in many places, October is for getting ready, and November and December bring the first hard freezes.",
  "timeline_caption": "The general shape of a year for a restoration company in a place with cold winters and a storm season. Leaks from water heaters, dishwashers, and supply lines happen every week, so the profile has to be ready all year. A build in early spring is in place before the next storm or freeze.",

  "intent": [
    ("water damage restoration near me", "Someone with water on the floor right now who needs a crew tonight", "Your Google Business Profile"),
    ("flooded basement cleanup [city]", "A homeowner after a heavy rain or a failed sump pump", "A service page"),
    ("sewage backup cleanup [city]", "Someone with a backed up drain who wants it gone and the house safe", "A service page"),
    ("does insurance cover water damage", "A homeowner who wants to know what the claim looks like before calling", "A plain answer page"),
    ("ceiling water damage repair [city]", "Someone who found a stain or a sag and wants to know how bad it is", "A service page"),
    ("water removal in [the town next door]", "Someone who wants a crew close enough to be there within the hour", "A city page"),
  ],

  "why_eyebrow": "Why restoration is different",
  "why_h2": "The call is urgent and the job runs through an insurer",
  "why_paragraphs": [
    "Most of your work starts with a bad night. A pipe bursts, a water heater gives out, or a storm pushes water under the door. The person searching is scared and wants to know one thing: who can be here soon. They look at the map, check the stars, and call.",
    "Then the job gets long. There is drying, a claim, an adjuster, photos, and often rebuild work after. Homeowners and property managers want a company that knows how that goes, and many read your site before they let a crew start.",
    ("pull", "People call the first company that answers. They keep the one that explains the claim."),
    "The map in this trade is crowded with call centers and lead sellers that pass the job to whoever is free. Some insurers also send work to their own preferred vendors. A real local company with a true address, real photos of its crew and equipment, and recent reviews from nearby has a strong case on the map and in the results under it.",
  ],

  "leaks_h2": "Six things we find on most restoration company profiles",
  "leaks_intro": "Each one looks minor. Together they send the call to the company across town.",
  "leaks": [
    ("The wrong primary category", "Some companies sit under carpet cleaning or a general contractor category. Water damage restoration service is its own category, and it matches what people search for."),
    ("Open all night on paper", "The profile says 24 hours and the phone goes to voicemail at midnight. People call the next company. If you run after hours, the profile should say so and someone should answer."),
    ("One page for every kind of damage", "Water, sewage, storms, fire, and mold on a single page. Google picks one page to show for a search, and a page about everything is a weak match for each one."),
    ("Nothing about insurance", "The first question after the water stops is whether insurance pays. A site that never explains how you work with claims sends people to the company that does."),
    ("Stock photos of floods", "Pictures of a flood you never worked and equipment that is not yours. Real photos of your vans, your drying equipment, and your crew tell people you are a real local company."),
    ("Reviews asked for at the wrong time", "Many companies ask once the rebuild is done, months later. A good moment comes earlier, when the house is dry, and a steady flow of reviews does more than a burst."),
  ],

  "how_h2": "Built around how people pick a restoration company",
  "how": [
    ("We set up the categories and the profile", "Water damage restoration service as the primary category, other categories only for work you really do, your true hours, the services people search for, and photos of your crew, trucks, and equipment."),
    ("We build a page for each kind of job", "Water removal, flooded basements, sewage backups, ceiling and wall damage, storm damage, and commercial work, only for what you do. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We answer the insurance questions", "How you work with insurance, what the homeowner does first, and what happens when the adjuster comes. Plain answers bring in people who are still deciding who to call."),
    ("We build pages for the towns you cover", "One page for each town your crews reach fast, with work you have done there. Your profile keeps your real address, and the pages reach the towns around it."),
    ("We ask for reviews when the house is dry", "A text with a link goes out once the drying is done and the customer can breathe again. Reviews that name the town and the job help the most, and you never pay or trade anything for them."),
    ("We report calls and booked jobs", "Each month you see where you rank across your towns, how that moved, and how many people called. Traffic stays off the report because nobody dries a basement from traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["water damage restoration near me", "emergency water removal", "water extraction", "flooded basement cleanup", "water mitigation", "flood cleanup", "water damage restoration cost", "water damage repair"],
  "specialty_searches": ["sewage backup cleanup", "basement flood cleanup", "ceiling water damage repair", "burst pipe water damage", "water heater leak cleanup", "storm damage repair", "commercial water damage restoration", "mold remediation", "black mold removal", "smoke damage restoration", "hardwood floor water damage", "crawl space water removal"],
  "searches_note": "Add your town or city to any of these and that is the search. The specialty ones have fewer companies after them, and many turn into a bigger job. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Water damage restoration service as the primary category, true hours, the services people search for, real photos of your crew and equipment, and regular posts. This is what wins the map."),
    ("Service pages", "One page for each kind of job you want more of, written for the person typing the search. This is what wins the listing under the map."),
    ("Town pages", "One page for each town your crews cover, so people nearby can see you work on their street."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks, with old numbers and duplicate listings cleaned up."),
    ("Review generation", "A request once the house is dry, sent while the customer still remembers who showed up, with replies from you on each one."),
    ("Your website", "Built for local search, with a click to call button up top, your certifications if you hold them, a page on insurance, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which restoration companies this is for",
  "fit_yes": [
    "A company with its own crews, equipment, and a real address",
    "You can answer the phone and send a crew at night",
    "You want more of a certain job, like sewage work or commercial losses",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need the phone to ring this week. Ads do that faster",
    "You want listings at addresses where nobody works",
    "You sell leads on to other companies",
    "You want reviews traded for discounts or gifts",
  ],

  "faq": [
    ("We get most jobs from insurance referrals. Do we need this?", "Referrals still matter, and many homeowners search your name before they agree to a company. Local search also brings the people who call before they ever talk to their insurer, and that is a lot of people at two in the morning."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and town pages take longer and keep building."),
    ("We already run Google ads and Local Services Ads. Do we need this too?", "Ads stop the day you stop paying, and many people scroll past them to the map. The map and the results under it keep sending calls. Most companies do best with both, and the ads can shrink as the organic calls grow."),
    ("The map is full of call centers. What can we do?", "You can report listings that break Google's rules, and we show you how. The steadier answer is a profile that is clearly real: a true address, real photos, and recent reviews from nearby. That is the profile people trust when they call."),
    ("We cover towns where we have no office. Can we show up there?", "In the results under the map, yes, with a good page for each town. On the map, distance from your address counts, so the closest towns come first. A second listing needs a real staffed office, and a mailbox or virtual office can get the whole profile suspended."),
    ("Should we talk about cost on our site?", "That is up to you. Many companies explain what changes the cost and how they work with insurance. People search for both, so a plain page helps either way."),
    ("We also do fire and mold work. Can that have its own pages?", "Yes. Each kind of job is a separate set of searches and often a separate customer. They get their own pages, and the profile lists the services."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the company people call when the water is still coming in.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three companies showing above you on the map.",
}

HOME_CARE = {
  "slug": "local-seo-for-home-care-agencies",
  "title": "Local SEO for Home Care Agencies | LocalScaling",
  "meta": "Local SEO for home care agencies. We get your agency into the Google map pack and the search results under it, in the towns your caregivers cover, for families looking for personal care, companion care, and help at home. Starting at $1,500/mo.",
  "crumb": "Home care agencies",
  "eyebrow": "Local SEO for home care agencies",
  "h1": "Local SEO for home care agencies",
  "lede": "A daughter who just saw her father struggle on the stairs searches for help near his house, often from a different city. She checks the map, then reads the pages under it to learn what care costs and who the caregivers are. We get your agency into both places, in the towns your caregivers already serve.",
  "short": "home care agencies",
  "industry_value": "Other health",
  "you": "Your agency",

  "pack_search": "home care near me",
  "pack_rows": [("Your agency", "Home health care service · 1.2 mi"), ("Another agency", "Home health care service · 2.5 mi"), ("An assisted living community", "Assisted living facility · 3.1 mi")],
  "organic_rows": [("In-home care for seniors, personal and companion care in your town", "youragency.com"), ("Best home care agencies near you", "a directory"), ("Another agency", "anotheragency.com")],
  "pack_note": "Three spots. A worried family calls one or two of these and books a visit.",
  "both_intro": "When a family searches for home care, Google shows the map first and the regular results under it. The person who needs help this week calls from the map. The person planning ahead reads the sites under it and compares a few agencies on cost, hours, and caregivers. An agency that holds a spot in both gets the urgent call and the family still deciding.",

  "timeline": [(1, 2, "peak", "After visits"), (3, 4, "build", "Profile, pages"), (5, 8, "quiet", "Reviews, hiring"), (9, 10, "build", "Town pages"), (11, 12, "peak", "Family visits")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. January and February bring calls from families who saw a parent over the holidays, the profile and pages are built in March and April, May to August goes to reviews and caregiver hiring, town pages are added in September and October, and November and December bring holiday visits and the first calls.",
  "timeline_caption": "The general shape of a year for a home care agency. A fall, a hospital stay, or a new diagnosis can start a search in any month, so the profile has to be ready all year. Many families notice a parent needs help when they visit over the holidays.",

  "intent": [
    ("home care near me", "Someone whose parent came home from the hospital and needs help this week", "Your Google Business Profile"),
    ("in-home care for elderly parents [city]", "An adult child searching for a parent who lives in another town", "A service page"),
    ("dementia care at home [city]", "A spouse or child caring for someone with memory loss who needs a break", "A service page"),
    ("home care vs home health", "A family trying to work out which kind of help their parent needs", "A plain answer page"),
    ("how much does home care cost", "Someone weighing care at home against a move to assisted living", "A plain answer page"),
    ("caregiver jobs [city]", "A caregiver looking for steady hours close to home", "A careers page"),
  ],

  "why_eyebrow": "Why home care is different",
  "why_h2": "The person searching is often not the person who needs care",
  "why_paragraphs": [
    "Most home care searches start with a son, a daughter, or a spouse. Something happened: a fall, a hospital stay, a parent who stopped eating well. They search for help near the parent's home, and many of them live hours away. They call from the map and read the sites under it, often late at night.",
    "What they want to know is plain. Who will come into the house, how the caregivers are screened, what it costs, the shortest visit you take, and how soon you can start. A site that answers those questions gets the call. A site that only says compassionate care gets skipped.",
    ("pull", "Families pick the agency that explains its caregivers. They stay with the one that sends the same caregiver each week."),
    "There is a second audience. Your growth depends on caregivers, and they look for work on Google too. The same profile, site, and town pages that bring families can bring applicants, and an agency that can staff a case says yes more often.",
  ],

  "leaks_h2": "Six things we find on most home care agency profiles",
  "leaks_intro": "Each one looks minor. Together they send the family to the agency across town.",
  "leaks": [
    ("The wrong primary category", "Some agencies sit under a category for assisted living or nursing homes. Home health care service is what most home care agencies use, and hospice has its own category if you offer it."),
    ("One page for every kind of care", "Personal care, companion care, dementia care, overnight care, and respite care all on one page. Google picks one page to show for a search, and a page about everything is a weak match for each one."),
    ("Nothing about cost", "Families ask about the hourly rate and the shortest visit before anything else. A site that never explains how you price sends them to the agency that does."),
    ("Stock photos of smiling seniors", "Pictures of people who have never worked for you. Real photos of your office, your team, and your caregivers, with their permission, tell families who will come to the door."),
    ("No careers page", "Caregivers search for jobs near home and land on the agency with a clear page about pay, hours, and how to apply. Without one, the applicants go elsewhere."),
    ("Reviews that stopped", "A few reviews from years ago and nothing since. Families and caregivers both read them, and a steady flow of recent reviews does more than an old pile."),
  ],

  "how_h2": "Built around how families pick a home care agency",
  "how": [
    ("We set up the categories and the profile", "Home health care service as the primary category, other categories only for care you really give, your true hours, the services people search for, and real photos of your team."),
    ("We build a page for each kind of care", "Personal care, companion care, dementia care, overnight and live-in care, respite care, and help after a hospital stay, only for what you offer. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We answer the questions families ask first", "How you screen and train caregivers, how billing works, the shortest visit you take, and how soon care can start. Plain answers bring in families who are still comparing agencies."),
    ("We build pages for the towns you cover", "One page for each town your caregivers reach, so a family searching for a parent there can see you serve that street. Your profile keeps your real office address, and the pages reach the towns around it."),
    ("We build a careers page that ranks", "Pay, hours, the areas you staff, and how to apply, on a page written for the caregiver typing the search. More applicants means fewer cases turned away."),
    ("We report calls and new clients", "Each month you see where you rank across your towns, how that moved, and how many families and applicants reached you. Traffic stays off the report because no family books care from traffic."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["home care near me", "in-home care for seniors", "senior care near me", "home care agency", "caregiver for elderly", "elderly care at home", "home care services", "in-home caregivers"],
  "specialty_searches": ["dementia care at home", "Alzheimer's home care", "24 hour home care", "live-in caregiver", "overnight caregiver", "respite care for caregivers", "home care after surgery", "hospital to home care", "companion care for seniors", "personal care aide", "home care for veterans", "caregiver jobs near me"],
  "searches_note": "Add your town or city to any of these and that is the search. The specialty ones have fewer agencies after them, and many become long term clients. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "Home health care service as the primary category, true hours, the care you offer listed one by one, real photos of your team, and regular posts. This is what wins the map."),
    ("Service pages", "One page for each kind of care you want more of, written for the family typing the search. This is what wins the listing under the map."),
    ("Town pages", "One page for each town your caregivers cover, so a family searching for a parent there can see you work nearby."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks and the senior care directories families use, with duplicates cleaned up."),
    ("Review generation", "A request to families once care is settled, and replies from you on each one that never share details about a client's care."),
    ("Your website", "Built for local search, with a click to call button up top, a page on cost, a careers page, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which home care agencies this is for",
  "fit_yes": [
    "An agency with a real office, licensed where your state requires it",
    "You can staff new cases, or you want help hiring so you can",
    "You want more of a certain kind of care, like dementia or overnight",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need new clients this week. Ads do that faster",
    "You want listings at addresses where nobody works",
    "You only take referrals and want no calls from search",
    "You want reviews traded for discounts or gifts",
  ],

  "faq": [
    ("We get most clients from hospital and doctor referrals. Do we need this?", "Referrals still matter, and most families search your name before they call. Search also brings the families who never get a referral, the ones who find out a parent needs help on a holiday visit."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages and town pages take longer and keep building."),
    ("Most of our callers live in another state. Does local search reach them?", "Yes. People searching for care for a parent add the parent's town to the search, and Google shows agencies near that town. A good page for each town you serve is what puts you in front of them."),
    ("We are up against big franchise brands. Can we compete?", "On the map, distance, a complete profile, and recent reviews from nearby count for a lot, and a franchise office ranks by the same rules. Pages that show your real team and how you work give families a reason to call a local agency."),
    ("Can local search help us hire caregivers?", "Yes. Caregivers search for jobs near where they live. A careers page for each area you staff, and a profile that shows a real office and good reviews, brings in applicants along with clients."),
    ("We offer non-medical care only. Does that change anything?", "It changes the pages. Families mix the two up, so a plain page that explains the difference helps them and helps you. If you also run a home health or hospice service, each one gets its own pages and categories."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the agency families call when a parent needs help.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three agencies showing above you on the map.",
}

AUTO_REPAIR = {
  "slug": "local-seo-for-auto-repair-shops",
  "title": "Local SEO for Auto Repair Shops | LocalScaling",
  "meta": "Local SEO for auto repair shops. We get your shop into the Google map pack and the search results under it, for drivers looking for brakes, diagnostics, AC repair, and a mechanic they can trust near home or work. Starting at $1,500/mo.",
  "crumb": "Auto repair shops",
  "eyebrow": "Local SEO for auto repair shops",
  "h1": "Local SEO for auto repair shops",
  "lede": "A check engine light comes on during the drive home, and the driver searches for a shop before they reach the driveway. They look at the map, then read reviews and the pages under it to decide who they trust with the car. We get your shop into both places, close to where your customers live and work.",
  "short": "auto repair shops",
  "industry_value": "Other local service",
  "you": "Your shop",

  "pack_search": "auto repair near me",
  "pack_rows": [("Your shop", "Auto repair shop · 0.9 mi"), ("Another shop", "Auto repair shop · 1.6 mi"), ("A tire and service chain", "Tire shop · 2.4 mi")],
  "organic_rows": [("Brake repair, diagnostics, and AC service in your town", "yourshop.com"), ("Best auto repair shops near you", "a directory"), ("Another shop", "anothershop.com")],
  "pack_note": "Three spots. A driver with a warning light calls one of these and asks how soon they can bring it in.",
  "both_intro": "When a driver searches for a mechanic, Google shows the map first and the regular results under it. The driver whose car will not start calls from the map. The one planning a timing belt job or getting a second opinion reads the sites under it and compares a few shops. A shop that holds a spot in both gets the urgent call and the planned job.",

  "timeline": [(1, 2, "peak", "Tax refunds"), (3, 4, "build", "Profile, pages"), (5, 8, "peak", "AC, road trips"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Holiday trips")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. January and February bring repairs people put off until tax refunds arrive, the profile and pages are built in March and April, May to August brings AC work and checks before road trips, September and October go to reviews, and November and December bring car checks before holiday travel and the first calls.",
  "timeline_caption": "The general shape of a year for a repair shop. A breakdown can start a search on any day, so the profile has to be ready all year. Where winters are cold, batteries and tires take the place of AC work.",

  "intent": [
    ("mechanic near me", "A driver whose car started making a new noise and wants it looked at today", "Your Google Business Profile"),
    ("check engine light diagnostic [city]", "Someone who wants to know what the light means before it gets worse", "A service page"),
    ("brake repair [city]", "A driver who hears grinding every time they stop", "A service page"),
    ("Honda repair shop [city]", "An owner who wants a shop that knows their make, outside the dealer", "A service page"),
    ("how much does a brake job cost", "Someone checking a quote before they say yes", "A plain answer page"),
    ("is it safe to drive with the check engine light on", "A driver deciding whether to call today or wait", "A plain answer page"),
  ],

  "why_eyebrow": "Why auto repair is different",
  "why_h2": "The driver is deciding who to trust with a big bill",
  "why_paragraphs": [
    "Most people know little about what is wrong with their car, and they know it. They worry about paying for work they do not need. So before they call, they read reviews, look at photos of the shop, and check whether the site explains the work in plain words.",
    "There are two kinds of searches. One is urgent: a car that will not start, a warning light, brakes that grind. That driver calls from the map and wants to know how soon you can look at it. The other is planned: a timing belt, a second opinion on a dealer quote, a shop to stick with. That driver reads the pages under the map.",
    ("pull", "Drivers pick the shop that explains the work. They come back to the one that called before doing more."),
    "The competition is close by. Dealers, tire chains, and quick lube shops show up for the same searches, often a short drive away. An independent shop wins with reviews that name the repair, a page for each service and make, and a profile that shows the people who do the work.",
  ],

  "leaks_h2": "Six things we find on most auto repair shop profiles",
  "leaks_intro": "Each one looks minor. Together they send the driver to the shop down the road.",
  "leaks": [
    ("A category that does not match the work", "Auto repair shop fits most general shops. Brake shop, tire shop, oil change service, or transmission shop belong as extra categories only for work you really do."),
    ("One services page for everything", "Brakes, diagnostics, AC, suspension, and engine work in one long list. Google picks one page to show for a search, and a list is a weak match for each one."),
    ("Nothing about the makes you work on", "Owners of European cars, hybrids, or diesel trucks search for a shop that knows them. A shop that never says which makes it works on loses those calls to the dealer."),
    ("Hours that are wrong", "A driver with a dead battery calls the shop the map says is open. Hours that are off, holidays included, send them to a locked door and a bad review."),
    ("Photos of nothing", "A logo and a stock picture of a wrench. Real photos of your bays, your techs, and the front counter tell a nervous driver who will work on the car."),
    ("Reviews that stopped", "A pile from years ago and nothing since. Drivers read the recent ones, and a steady flow that mentions the actual repair does more than an old pile."),
  ],

  "how_h2": "Built around how drivers pick a repair shop",
  "how": [
    ("We set up the categories and the profile", "Auto repair shop or mechanic as the primary category, extra categories only for work you really do, true hours including holidays, your services listed one by one, and real photos of the shop."),
    ("We build a page for each repair", "Brakes, diagnostics, AC, suspension, transmission, and maintenance, only for what you do. Each one gets its own page. Those pages are what put you in the results under the map."),
    ("We build pages for the makes you know", "If you specialize in certain makes, each one gets a page written for the owner looking for a shop outside the dealer."),
    ("We answer the questions drivers ask first", "How you quote, whether you call before doing more work, how long a job usually takes, and how your warranty works if you offer one. Plain answers bring in drivers who are still comparing shops."),
    ("We cover the areas around the shop", "One page for each nearby town or neighborhood you want, so a driver there can see you are close. Your profile keeps your real address."),
    ("We report calls and booked jobs", "Each month you see where you rank around the shop, how that moved, and how many drivers called or booked. Traffic stays off the report because no car gets fixed from traffic."),
  ],

  "searches_h2": "What your next customer is typing",
  "searches": ["mechanic near me", "auto repair near me", "car repair shop", "auto repair shop near me", "car mechanic", "brake repair near me", "oil change near me", "check engine light diagnostic"],
  "specialty_searches": ["transmission repair", "car AC repair", "wheel alignment", "timing belt replacement", "car battery replacement", "suspension repair", "hybrid car repair", "European auto repair", "diesel truck repair", "pre-purchase car inspection", "second opinion car repair", "Honda repair shop"],
  "searches_note": "Add your town or neighborhood to any of these and that is the search. The specialty ones have fewer shops after them, and the drivers who type them often turn into regulars. Each one needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "The right primary category, true hours, each service listed, real photos of the bays and the team, and regular posts. This is what wins the map."),
    ("Service pages", "One page for each repair you want more of, and for each make you specialize in, written for the driver typing the search. This is what wins the listing under the map."),
    ("Area pages", "One page for each nearby town or neighborhood you want, so drivers there can see the shop is close."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks and the car repair sites drivers use, with duplicates cleaned up."),
    ("Review generation", "A request after each pickup, and a reply from you on every review, the hard ones included."),
    ("Your website", "Built for local search, with a click to call button and a booking link up top, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which auto repair shops this is for",
  "fit_yes": [
    "An independent shop with a real address and bays you can fill",
    "You want more of a certain kind of work, like diagnostics or a make you know well",
    "You can ask customers for a review when they pick up the car",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need cars in the bays this week. Ads do that faster",
    "You want listings at addresses where nobody works",
    "You want reviews traded for a discount on the next oil change",
    "You are booked weeks out and cannot take more work",
  ],

  "faq": [
    ("Most of our customers come from word of mouth. Do we need this?", "Word of mouth still matters, and most of those people search your name before they call. Search brings the drivers who have no one to ask, like someone new to town or a car that broke down far from home."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile, hours, and listings moves the map first. Service pages take longer and keep building."),
    ("Can we compete with dealers and the big chains?", "On the map, distance, a complete profile, and recent reviews from nearby count for a lot, and a chain location ranks by the same rules. Reviews that name real repairs and a page for each service give drivers a reason to pick an independent shop."),
    ("We specialize in a few makes. Should the site say so?", "Yes. Owners of those cars search by make, and fewer shops go after those searches. Each make you want more of gets its own page."),
    ("Should we post prices on the site?", "You do not need a price list. A page that explains how you quote, when you call before doing more, and what a diagnosis includes answers the worry behind the question."),
    ("What about bad reviews?", "Every shop gets a few. A calm, short reply that offers to make it right shows the next driver how you treat people, and a steady flow of new reviews matters more than one bad one."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the shop drivers call when the light comes on.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three shops showing above you on the map.",
}

ESTATE_PLANNING = {
  "slug": "local-seo-for-estate-planning-attorneys",
  "title": "Local SEO for Estate Planning Attorneys | LocalScaling",
  "meta": "Local SEO for estate planning attorneys. We get your firm into the Google map pack and the search results under it, for families looking for help with wills, trusts, powers of attorney, and probate near home. Starting at $1,500/mo.",
  "crumb": "Estate planning attorneys",
  "eyebrow": "Local SEO for estate planning attorneys",
  "h1": "Local SEO for estate planning attorneys",
  "lede": "Most people put off a will for years. Then a baby arrives, a parent gets sick, or a trip is coming up, and they search for a lawyer close to home. We get your firm onto the map and into the results under it, so you are there when they finally look.",
  "short": "estate planning firms",
  "industry_value": "Legal",
  "you": "Your firm",

  "pack_search": "estate planning attorney near me",
  "pack_rows": [("Your firm", "Estate planning attorney · 1.1 mi"), ("Another firm", "Elder law attorney · 1.9 mi"), ("Another firm", "Law firm · 3.2 mi")],
  "organic_rows": [("Wills, trusts, and probate in your town", "yourfirm.com"), ("Best estate planning lawyers near you", "a directory"), ("Another firm", "anotherfirm.com")],
  "pack_note": "Three spots. A couple who just had their first child calls one of these to ask about a will.",
  "both_intro": "When someone searches for an estate planning lawyer, Google shows the map first and the regular results under it. A daughter who was just named executor wants help soon and calls from the map. A couple weighing a will against a trust reads the sites under it, sometimes for weeks, before they book. A firm that holds a spot in both meets each of them.",

  "timeline": [(1, 3, "peak", "New year plans"), (4, 5, "build", "Profile, pages"), (6, 8, "peak", "Summer trips"), (9, 10, "quiet", "Reviews"), (11, 12, "peak", "Family visits")],
  "timeline_start": 4,
  "timeline_alt": "A twelve month timeline. January to March bring people who resolved to get a will done, the profile and pages are built in April and May, June to August bring parents who want papers signed before a trip, September and October go to reviews, and November and December bring families who talked things over at the holidays.",
  "timeline_caption": "The general shape of a year for an estate planning firm. Probate and illness follow no calendar, so those calls come in every month and the build can start any time.",

  "intent": [
    ("estate planning attorney near me", "Someone who has decided to get it done and wants a lawyer close by", "Your Google Business Profile"),
    ("probate lawyer [county]", "A son or daughter who was just named executor and has never done this", "A service page"),
    ("living trust attorney [city]", "A homeowner who wants to spare their family a court process", "A service page"),
    ("special needs trust lawyer", "Parents planning for a child who will need care as an adult", "A service page"),
    ("do I need a will or a trust", "Someone at the start, trying to learn which one fits", "A plain answer page"),
    ("what does an executor do", "Someone who just lost a parent and found their name in the will", "A plain answer page"),
  ],

  "why_eyebrow": "Why estate planning is different",
  "why_h2": "Nobody has to call today, until something happens",
  "why_paragraphs": [
    "A will has no due date. People know they need one and let it slide until life pushes them: a new baby, a house, a second marriage, a diagnosis, a funeral. The search happens in that short window, and the firm they find then is usually the one they call.",
    "Two very different people are searching. One is planning ahead and has time to compare. They want to know what a trust does, what the meeting is like, and whether a form from the internet would do the same job. The other just lost someone. They are grieving, they have a stack of papers, and they need a lawyer who knows the local probate court.",
    ("pull", "One person is planning ahead. The other is holding a death certificate. They need different pages."),
    "Referrals matter here, from financial advisors, accountants, and past clients. Most referred people still look you up before they call. They read your reviews and your site, and if either looks thin, they keep looking. State bars also limit how lawyers advertise, so we write inside those rules and an attorney at your firm approves every page.",
  ],

  "leaks_h2": "Six things we find on most estate planning profiles",
  "leaks_intro": "Each one looks minor. Together they send the family to another firm.",
  "leaks": [
    ("The wrong primary category", "Google has Estate planning attorney, Probate attorney, and Elder law attorney as separate categories. A firm listed only as Law firm tells Google very little about what it does."),
    ("Planning and probate on one page", "Wills, trusts, powers of attorney, and probate in one list. A parent writing a first will and a grieving executor land on the same page, and it speaks to neither of them."),
    ("Legal words with no explanation", "Pour-over will, testamentary trust, letters of administration. People search in plain words, and they leave a page that makes them feel lost."),
    ("No answer to the online form question", "Many visitors have a cheap will kit open in another tab. A site that never explains what a lawyer adds loses them to it."),
    ("Nothing about the first meeting", "People do not know what to bring, how long it takes, or whether both spouses should come. That doubt is enough to put it off for another year."),
    ("Few reviews, all old", "Planning clients are often happy and rarely asked. A profile with a handful of old reviews looks quiet next to a firm that asks each time."),
  ],

  "how_h2": "Built around how families find an estate lawyer",
  "how": [
    ("We set up the categories and the profile", "Estate planning attorney as the primary for most firms. Probate attorney or Elder law attorney as extras only if you take that work. Each service listed, true hours, and real photos of the people a family will meet."),
    ("We build a page for each kind of work", "Wills, living trusts, powers of attorney, health care directives, special needs trusts, and probate, only for what you handle. Those pages are what put you in the results under the map."),
    ("We write probate pages for the person who just lost someone", "What happens first, what an executor is responsible for, and what to bring when they call. The tone is calm and the phone number is easy to find."),
    ("We answer the questions people ask before they book", "Will or trust, what happens without a will, when to update an old plan, and what a lawyer does that a form cannot. An attorney at your firm checks each answer against your state's law before it goes up."),
    ("We cover the counties and towns you serve", "Probate runs through a local court, so people search by county. Each county or town you want gets its own page, and your profile keeps your real address."),
    ("We report calls and consultations", "Each month you see where you rank around the office, how that moved, and how many people called or booked. Traffic stays off the report because a visit never signed a will."),
  ],

  "searches_h2": "What your next client is typing",
  "searches": ["estate planning attorney near me", "will lawyer near me", "trust attorney near me", "probate lawyer near me", "lawyer to write a will", "power of attorney lawyer", "estate lawyer", "living trust lawyer"],
  "specialty_searches": ["special needs trust attorney", "elder law attorney", "Medicaid planning lawyer", "trust administration lawyer", "estate planning for blended families", "estate planning for business owners", "guardianship attorney", "health care directive", "update an old will", "small estate probate", "out of state executor", "estate planning for new parents"],
  "searches_note": "Add your city or county to any of these and that is the search. The specialty ones have fewer firms after them, and each one tells you what the family is dealing with. Each needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "The right primary category, each service listed, true hours, real photos of your office and attorneys, and posts all year. This is what wins the map."),
    ("Service pages", "One page for each kind of planning or probate work you want more of, in plain words and approved by an attorney. This is what wins the listing under the map."),
    ("County and town pages", "One page for each county or town you serve, so a family there can find you before they settle on someone else."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks, the legal ones included, with old firm names cleaned up."),
    ("Review generation", "A careful request once the papers are signed, worded to fit your state bar's rules, and short replies that never reveal anything about a family."),
    ("Your website", "Built for local search, with a call button and a way to book up top, your attorneys, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which estate planning firms this is for",
  "fit_yes": [
    "A firm with a real office and attorneys who do this work every week",
    "You want more of a certain matter, like trusts or probate",
    "An attorney can spare a little time to approve pages",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need a full calendar this week. Ads do that faster",
    "You want a listing in a county where nobody works",
    "You want to scare people into signing",
    "Estate planning is a side service you rarely take on",
  ],

  "faq": [
    ("Most of our clients come from advisors and past clients. Do we need this?", "Keep those referrals. Most of those people look you up before they call, and a thin profile can lose them. Search also brings the families who have no advisor to ask."),
    ("How long until the phone rings more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages take longer and keep building."),
    ("How do we compete with online will kits?", "Those sites rarely show on the map, because the map is for local offices. Under it, a page that explains what a lawyer catches and a form misses gives people a fair reason to call you."),
    ("Should we go after planning or probate first?", "Whichever you want more of. Probate callers tend to act sooner. Planning clients take longer to decide and read more. Each gets its own pages, so you can grow one without hiding the other."),
    ("Should each attorney have a Google profile?", "Sometimes. Google allows one for a lawyer who meets clients, with rules for how it is named. In a small firm it can end up competing with the firm's own listing. We look at your case and decide with you."),
    ("I work from home and meet clients at their house. Can I be on the map?", "Often, yes. Google lets a business that travels to its clients hide its address and show a service area. A rented mailbox or virtual office is against the rules and can get the profile suspended."),
    ("Who writes the legal content?", "We write the pages in plain words, and an attorney at your firm approves every one. Nothing about your state's law, your fees, or timelines goes up until you have confirmed it."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the firm they find when they finally look.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three firms showing above you on the map.",
}

OPTOMETRISTS = {
  "slug": "local-seo-for-optometrists",
  "title": "Local SEO for Optometrists | LocalScaling",
  "meta": "Local SEO for optometrists and eye care practices. We get your practice into the Google map pack and the search results under it, for patients looking for eye exams, contact lenses, kids' exams, and medical eye care near home. Starting at $1,500/mo.",
  "crumb": "Optometrists",
  "eyebrow": "Local SEO for optometrists",
  "h1": "Local SEO for optometrists",
  "lede": "People look for an eye doctor when their benefits reset, when school starts, or when an eye turns red overnight. Most of them type eye doctor near me and pick from the map. We get your practice onto the map and into the results under it, so you are the one they book.",
  "short": "optometry practices",
  "industry_value": "Other health",
  "you": "Your practice",

  "pack_search": "eye doctor near me",
  "pack_rows": [("Your practice", "Optometrist · 0.9 mi"), ("Another practice", "Eye care center · 1.6 mi"), ("A chain optical store", "Optician · 2.4 mi")],
  "organic_rows": [("Eye exams, contact lenses, and glasses in your town", "yourpractice.com"), ("Best eye doctors near you", "a directory"), ("Another practice", "anotherpractice.com")],
  "pack_note": "Three spots. A parent whose child just failed the school vision check calls one of these.",
  "both_intro": "When someone searches for an eye doctor, Google shows the map first and the regular results under it. A person with an itchy red eye calls from the map and wants to be seen today. A patient with new benefits reads the sites under it to see who takes their plan and who has frames they like. A practice that holds a spot in both books each of them.",

  "timeline": [(1, 2, "peak", "New benefits"), (3, 4, "build", "Profile, pages"), (5, 6, "quiet", "Reviews"), (7, 8, "peak", "School exams"), (9, 10, "build", "Service pages"), (11, 12, "peak", "Benefits end")],
  "timeline_start": 3,
  "timeline_alt": "A twelve month timeline. January and February bring patients whose vision benefits just reset, the profile and pages are built in March and April, May and June go to reviews, July and August bring back to school exams, service pages are added in September and October, and November and December bring patients who want to use their benefits before the year ends.",
  "timeline_caption": "The general shape of a year for an optometry practice. Red eyes, scratches, and lost contacts follow no calendar, so those calls come in every month and the build can start any time.",

  "intent": [
    ("eye doctor near me", "Someone due for an exam who wants a practice close to home or work", "Your Google Business Profile"),
    ("optometrist that takes [vision plan]", "A patient with new benefits who wants to use them", "An insurance page"),
    ("pink eye doctor [city]", "A parent whose child woke up with a red, crusty eye", "A service page"),
    ("kids eye exam [city]", "A parent getting ready for the school year", "A service page"),
    ("dry eye treatment [city]", "Someone whose eyes burn by the end of every workday", "A service page"),
    ("optometrist or ophthalmologist", "Someone who is not sure which kind of eye doctor to call", "A plain answer page"),
  ],

  "why_eyebrow": "Why optometry is different",
  "why_h2": "An exam room and a frame wall under one roof",
  "why_paragraphs": [
    "A practice is two businesses at once. Patients search for exams, and they also search for glasses and contacts. On the map you share the space with chain stores in shopping centers, and online glasses sellers sit in the results under it. A practice that only talks about frames looks like one more store.",
    "Benefits drive a lot of the calendar. Many people only book when they know their plan covers it, and the first thing they check is whether you take that plan. Some do not know their medical insurance can cover an eye problem when their vision plan cannot.",
    ("pull", "A red eye on a Tuesday morning is a booked visit, if the patient knows you treat it."),
    "Medical eye care is where many practices go quiet online. Dry eye, pink eye, a scratch, a piece of metal in the eye, flashes and floaters. Plenty of patients head to urgent care because nobody told them their optometrist sees these. Scope of practice differs by state, so a doctor at your practice approves what each page says you treat.",
  ],

  "leaks_h2": "Six things we find on most optometry profiles",
  "leaks_intro": "Each one looks minor. Together they send the patient to the chain store down the road.",
  "leaks": [
    ("The wrong primary category", "Google has Optometrist, Eye care center, Optician, and Ophthalmologist as separate categories. A practice listed as Optician or a store category reads like a place to buy glasses."),
    ("No list of plans you take", "The patient wants to know before they call. A profile and site that never name the plans send them to a practice that does."),
    ("Medical eye care nowhere on the site", "Exams, frames, and contacts, and nothing about dry eye or red eyes. Google cannot show you for a problem your pages never mention."),
    ("Frames in every photo", "Rows of glasses and no exam room, no equipment, and no doctors. Patients want to see who will look at their eyes."),
    ("Hours that do not match the front desk", "Optical hours listed for the whole practice, or holiday closures never added. A patient who shows up to a locked door leaves a review about it."),
    ("Few reviews, all old", "Exam patients are often happy and rarely asked. A profile with a handful of old reviews looks quiet next to a chain with hundreds."),
  ],

  "how_h2": "Built around how patients find an eye doctor",
  "how": [
    ("We set up the categories and the profile", "Optometrist as the primary for most practices. Eye care center, Optician, or Contact lenses supplier as extras only where they fit. Each service listed, true hours, and real photos of your exam rooms and doctors."),
    ("We build a page for each kind of care", "Eye exams, kids' exams, contact lens fittings, dry eye, myopia control, and urgent eye care, only for what you offer. Those pages are what put you in the results under the map."),
    ("We put your plans where patients look", "A plain page listing the vision and medical plans you accept, linked from the profile. Your front desk confirms the list before it goes up, and again when it changes."),
    ("We answer the questions patients ask before they book", "Optometrist or ophthalmologist, how often kids need exams, what an exam covers, and whether a red eye can wait. A doctor at your practice checks each answer before it goes up."),
    ("We cover the neighborhoods you draw from", "Patients pick an eye doctor near home, work, or school. Each nearby neighborhood or town you want gets its own page, and your profile keeps your real address."),
    ("We report calls and booked exams", "Each month you see where you rank around the office, how that moved, and how many people called or booked. Traffic stays off the report because a visit never filled an exam chair."),
  ],

  "searches_h2": "What your next patient is typing",
  "searches": ["eye doctor near me", "optometrist near me", "eye exam near me", "contact lens exam near me", "glasses near me", "eye doctor open Saturday", "walk in eye exam", "eye doctor that takes my insurance"],
  "specialty_searches": ["dry eye treatment", "myopia control for kids", "pediatric eye exam", "pink eye treatment", "eye emergency near me", "diabetic eye exam", "scleral lenses", "ortho-k", "vision therapy", "low vision exam", "sports eye exam", "contacts for astigmatism"],
  "searches_note": "Add your city or neighborhood to any of these and that is the search. The specialty ones have fewer practices after them, and each one tells you what the patient needs. Each needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "The right primary category, each service listed, true hours, real photos of your exam rooms and doctors, and posts all year. This is what wins the map."),
    ("Service pages", "One page for each kind of care you want more of, written in plain words and approved by a doctor. This is what wins the listing under the map."),
    ("Neighborhood and town pages", "One page for each area you draw patients from, so a family there finds you before the chain store."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks, the health ones included, with old doctor and practice names cleaned up."),
    ("Review generation", "A short request after each visit, and replies that never confirm someone is a patient or mention anything about their eyes."),
    ("Your website", "Built for local search, with a call button and online booking up top, your doctors, your plans, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which optometry practices this is for",
  "fit_yes": [
    "An independent practice with doctors who see patients every week",
    "You want more of a certain kind of care, like dry eye or kids",
    "A doctor can spare a little time to approve pages",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You need a full schedule this week. Ads do that faster",
    "You want a listing in a town where nobody works",
    "You mostly sell glasses online and rarely see patients",
    "You want pages for care your state does not let you give",
  ],

  "faq": [
    ("How do we compete with the chain stores and online glasses?", "On the map you compete on distance, reviews, and a profile that shows real care, and a chain store has no edge there. Under the map, pages about medical eye care and kids' exams win searches that glasses sellers never go after."),
    ("How long until the schedule fills up more?", "Usually three to six months to start seeing big results. Fixing the profile and listings moves the map first. Service pages take longer and keep building."),
    ("Should we list the insurance plans we take?", "Yes, on the site, kept current by your front desk. It is one of the first things patients check, and a page that names the plan helps you show up when they search for it."),
    ("Can we reply to reviews without breaking privacy rules?", "Yes, with care. Replies thank the person and never confirm they are a patient or mention their eyes or their visit. We write the templates and your team approves them."),
    ("Should each doctor have a Google profile?", "Sometimes. Google allows one for a doctor who sees patients, with rules for how it is named. In a small practice it can end up competing with the practice listing. We look at your case and decide with you."),
    ("We have a second location. Does it need its own profile?", "Yes, if it is a real office with staff and its own hours. Each location gets its own profile, its own pages, and its own reviews."),
    ("Who writes the medical content?", "We write the pages in plain words, and a doctor at your practice approves every one. Nothing about what you treat, your fees, or your plans goes up until you have confirmed it."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the practice they book when the eye turns red.",
  "cta_p": "Start with a free audit of your profile, your reviews, and the three practices showing above you on the map.",
}

DERMATOLOGISTS = {
  "slug": "local-seo-for-dermatologists",
  "title": "Local SEO for Dermatologists | LocalScaling",
  "meta": "Local SEO for dermatologists and skin clinics. We get your practice into the Google map pack and the search results under it, for patients looking for skin checks, acne care, rash and eczema visits, and cosmetic treatments close to home. Starting at $1,500/mo.",
  "crumb": "Dermatologists",
  "eyebrow": "Local SEO for dermatologists",
  "h1": "Local SEO for dermatologists",
  "lede": "Someone notices a mole that looks different and wants it checked soon. They type dermatologist near me, look at the map, and call the first practice that seems good and has an opening. We get your practice onto the map and into the results under it, for the visits you want more of.",
  "short": "dermatology practices",
  "industry_value": "Medical or clinic",
  "you": "Your practice",

  "pack_search": "dermatologist near me",
  "pack_rows": [("Your practice", "Dermatologist · 1.2 mi"), ("Another practice", "Dermatologist · 2.1 mi"), ("A med spa", "Skin care clinic · 2.6 mi")],
  "organic_rows": [("Skin checks and mole removal in your city", "yourpractice.com"), ("Top dermatologists near you", "a directory"), ("Another practice", "anotherpractice.com")],
  "pack_note": "Three spots. Someone worried about a mole starts calling from the top.",
  "both_intro": "When someone searches for a dermatologist, Google shows the map first and the regular results under it. A person with a spreading rash calls from the map and asks who can see them soonest. A parent of a teenager with bad acne reads the sites under it to learn what treatment looks like. A practice that holds a spot in both hears from each of them.",

  "timeline": [(1, 2, "build", "Profile, pages"), (3, 4, "quiet", "Reviews"), (5, 8, "peak", "Skin checks and rashes"), (9, 10, "build", "Cosmetic pages"), (11, 12, "peak", "Deductibles met")],
  "timeline_start": 1,
  "timeline_alt": "A twelve month timeline. The profile and pages are built in January and February, March and April go to reviews, May through August bring skin checks, sunburns, and summer rashes, cosmetic pages are added in September and October, and November and December bring patients who have met their deductible and want to be seen before the year ends.",
  "timeline_caption": "The general shape of a year for a dermatology practice. Acne, eczema, and worrying moles turn up in every month, so the build can start any time.",

  "intent": [
    ("dermatologist near me", "Someone with a skin problem who wants the closest good practice with an opening", "Your Google Business Profile"),
    ("skin cancer screening [city]", "A person who spent years in the sun and has decided to get checked", "A service page"),
    ("acne dermatologist [city]", "A parent whose teenager has tried everything at the drugstore", "A service page"),
    ("eczema doctor for kids [city]", "A tired parent of a child who scratches all night", "A service page"),
    ("botox dermatologist [city]", "Someone who wants a doctor's office for cosmetic work", "A cosmetic page"),
    ("do I need a referral to see a dermatologist", "A new patient who is not sure they can simply call", "A plain answer page"),
  ],

  "why_eyebrow": "Why dermatology is different",
  "why_h2": "One waiting room, two kinds of patients",
  "why_paragraphs": [
    "Some patients come because something is wrong: a mole, a rash, acne that will not clear. Others come because they want something changed, like wrinkles, spots, or old scars. They type different words, worry about different things, and one of them is paying out of pocket. A site that mixes the two on one page answers neither.",
    "Finding an appointment is the hard part for many medical patients. They call down a list until someone has room. If you have openings, or keep time for urgent spots, or have a physician assistant who can see people sooner, say so on the profile and the site.",
    ("pull", "The patient with a changing mole wants two answers: are you good, and how soon can you see me."),
    "Referrals from family doctors still matter, and a referred patient looks you up before calling. They read the reviews, check the plan list, and look for the doctor's name. On the cosmetic side you share the results with med spas, so your pages need to say plainly who does the treatment and what their training is.",
  ],

  "leaks_h2": "Six things we find on most dermatology profiles",
  "leaks_intro": "Any one of them is easy to miss. Added up, they send patients to the next practice on the list.",
  "leaks": [
    ("Medical and cosmetic care on one page", "Skin cancer checks sit next to filler and peels under a heading that says Services. Google has no clear page to show for either search."),
    ("Old doctor listings still live", "A doctor who left years ago still has a profile at your address. It splits your reviews and sends calls to a number nobody answers."),
    ("Nothing about new patients", "The site never says whether you are taking new patients, how soon, or whether they need a referral. Each one is a reason to call someone else."),
    ("Pages written for other doctors", "Patients type itchy red patches or bumps on my arms. A page that only uses the clinical name misses the words they use."),
    ("Skin care clinic as the main category", "That category fits a spa or a facial studio. A practice with dermatologists on staff should lead with Dermatologist, so Google shows it to people who need a doctor."),
    ("Reviews about the wait and no reply", "Complaints about phones and waiting rooms sit unanswered at the top. A calm reply with no patient details tells the next reader that someone is listening."),
  ],

  "how_h2": "Built around how patients find a dermatologist",
  "how": [
    ("We clean up the profile and the doctor listings", "Dermatologist as the primary category, with Skin care clinic or Laser hair removal service as extras only where they fit. Doctors who left get dealt with, hours are corrected, and the photos show your real office."),
    ("We split medical and cosmetic into their own sections", "Each side gets its own menu, its own pages, and its own way to book. A worried patient never has to scroll past a filler special to find a skin check."),
    ("We build a page for each condition and treatment", "Skin checks, mole removal, acne, eczema, psoriasis, rosacea, warts, and the cosmetic treatments you offer. Those pages are what put you in the results under the map."),
    ("We say how to get in", "New patients, referrals, the plans you take, and what to do about a spot that cannot wait. Your front desk confirms every line and tells us when something changes."),
    ("We put your doctors up front", "A page for each provider with their training, their board certification where they hold it, and what they see most. Referred patients search the name, and this is where they should land."),
    ("We report calls and booked visits", "Each month you see where you rank around the office, how that moved, and how many people called or booked, with medical and cosmetic shown apart where your booking system allows it."),
  ],

  "searches_h2": "What your next patient is typing",
  "searches": ["dermatologist near me", "skin doctor near me", "dermatologist accepting new patients", "skin cancer screening near me", "acne doctor near me", "dermatologist open Saturday", "pediatric dermatologist near me", "same day dermatologist"],
  "specialty_searches": ["mole removal", "eczema treatment", "psoriasis specialist", "rosacea treatment", "Mohs surgery", "wart removal", "hair loss doctor", "skin tag removal", "cyst removal", "patch testing for allergies", "melasma treatment", "acne scar treatment"],
  "searches_note": "Add your city or neighborhood to any of these and that is the search. The condition searches come from people who already know what is bothering them, and many practices have no page for them. Each needs its own page, and that is most of the work.",

  "included": [
    ("Google Business Profile", "The right primary category, each service listed, true hours, real photos of your office and doctors, and regular posts. This is what wins the map."),
    ("Condition and treatment pages", "One page for each problem you treat and each treatment you want to do more of, in words patients use and approved by a doctor. This is what wins the listing under the map."),
    ("Neighborhood and town pages", "One page for each area you draw patients from. People will drive further for a dermatologist than for a dentist, so this often covers more ground."),
    ("Listings that match", "One name, address, and phone number across the directories Google checks, the health ones included, for the practice and for each doctor."),
    ("Review generation", "A short request after each visit, and replies that never confirm someone is a patient or say anything about their skin."),
    ("Your website", "Built for local search, with medical and cosmetic kept apart, your doctors, your plans, a clear way to book, and a structure that gets stronger every year."),
  ],

  "fit_h2": "Which dermatology practices this is for",
  "fit_yes": [
    "A practice with dermatologists who see patients in a real office",
    "You have room for new patients, or a new provider with an open schedule",
    "You know which visits you want more of, medical or cosmetic",
    "You can give it three to six months before you judge it",
  ],
  "fit_no": [
    "You are booked out for months and not adding providers",
    "You only see patients online and have no office",
    "You want before and after photos posted without written consent",
    "You need the cosmetic schedule full this week. Ads do that faster",
  ],

  "faq": [
    ("We are booked out already. Why would we do this?", "If the schedule is full of visits you want, you may not need us. Most practices who ask have a new provider to fill, a second office, or want more of one kind of visit. The pages and the profile can point at exactly that."),
    ("How long until we see new patients from it?", "Usually three to six months to start seeing big results. Fixing the profile and the doctor listings moves the map first. Condition pages take longer and keep building."),
    ("Should medical and cosmetic have separate websites?", "Usually one site with two clear sections works better, because every page adds to the same name. A separate site makes sense when the cosmetic side has its own brand, its own address, and its own staff."),
    ("Should each dermatologist have a Google profile?", "Often, yes. Google allows one for a doctor who sees patients, with rules for how it is named. It helps when patients search the doctor by name. We set each one up so it supports the practice listing."),
    ("Can we post before and after photos?", "On your own site, with written consent and an honest note about typical results. Your team approves each one. Google has its own rules for photos on the profile, and we follow them."),
    ("How do we compete with med spas for cosmetic searches?", "By being clear about who does the work. A page that names the doctor, their training, and how they decide what suits a patient answers the question people have before they let anyone near their face."),
    ("Who writes the medical content?", "We write the pages in plain words, and a dermatologist at your practice approves every one. Nothing about a condition, a treatment, or your plans goes up until you have confirmed it."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Be the practice they call about the mole.",
  "cta_p": "Start with a free audit of your profile, your doctor listings, and the three practices showing above you on the map.",
}

PAGES = [ACCOUNTANTS, DENTISTS, PLUMBERS, VETERINARIANS, HVAC, ROOFERS, PERSONAL_INJURY, CHIROPRACTORS, ELECTRICIANS, MED_SPAS, FAMILY_LAW, PHYSICAL_THERAPISTS, PEST_CONTROL, LANDSCAPERS, INSURANCE_AGENTS, FINANCIAL_ADVISORS, ORTHODONTISTS, GARAGE_DOORS, WATER_DAMAGE, HOME_CARE, AUTO_REPAIR, ESTATE_PLANNING, OPTOMETRISTS, DERMATOLOGISTS]
