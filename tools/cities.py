"""City page content. One dict per city, rendered by city_page() in
build_pages.py. To add a city: copy LOS_ANGELES, change every value, append it
to PAGES, run the build. Every claim stays qualitative. Neighborhood names,
license boards, and anything else factual must be checked before it goes in.
No stats, no client names, no results. Timing is three to six months."""

LOS_ANGELES = {
  "slug": "local-seo-los-angeles",
  "city": "Los Angeles",
  "short": "LA",
  "region": "LA County",
  "title": "Local SEO Agency in Los Angeles | LocalScaling",
  "meta": "Local SEO for Los Angeles service businesses. We get contractors, clinics, and practices into the Google map pack and the search results under it across LA County, one service area at a time. Starting at $1,500/mo.",
  "eyebrow": "Serving LA County",
  "h1": "Local SEO agency in Los Angeles",
  "lede": "We get local service businesses into the map pack and the search results under it, in the parts of LA their customers actually search from. LA is not one market, and treating it like one is why most campaigns here stall.",

  "why_eyebrow": "Why LA is different",
  "why_h2": "Distance decides who shows up",
  "why_paragraphs": [
    "Google builds the map pack around wherever the person is standing when they search, and your office address matters less than most owners think. A plumber in Van Nuys will not show for a homeowner in Santa Monica, and a dentist in Pasadena will not show for a patient in Torrance, however strong the profile. Los Angeles County is bigger than some states.",
    ("pull", "One profile cannot cover 88 cities. Any agency selling you all of LA is selling you a ranking that geography will not permit."),
    "So we start by measuring how far your listing already reaches. Some cities sit inside that reach today. The rest need a location page and a longer runway. That map decides the plan.",
  ],

  "search_example": "emergency plumber Sherman Oaks",
  "pack_rows": [("Your business", "Plumber · 0.8 mi"), ("Another plumber", "Plumber · 1.6 mi"), ("Another plumber", "Plumber · 2.9 mi")],
  "organic_rows": [("Emergency plumber in Sherman Oaks, open now", "yourbusiness.com"), ("Plumbers in Sherman Oaks", "a directory"), ("Another plumber", "anotherplumber.com")],
  "both_intro": "When someone in LA searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood they are standing in. A business that holds a spot in both, in that neighborhood, gets the call.",

  "how_h2": "Built around how Los Angeles searches",
  "how": [
    ("We map your real radius first", "We check where your profile ranks from a grid of points across the metro. One search from your own desk tells you almost nothing. Everything after that is built on the map."),
    ("We target neighborhoods", "Nobody searches for a roofer or a dentist in Los Angeles. They search Sherman Oaks, El Segundo, Highland Park, so we build your site and profile around the names people type."),
    ("We set the profile up the way Google expects", "Plenty of LA businesses work from a truck or from home. Google calls that a service area business, and setting it up wrong caps your reach before any content work begins."),
    ("We put your credentials where people can see it", "Contractors have a CSLB number, clinics and practices have a state board. Any customer can look it up. Putting it on your site and profile gives Google and your customer something they can check."),
  ],

  "included": [
    ("Google Business Profile", "Categories, services, service area, photos, posts, and the Q and A most owners never touch. This is what wins the map."),
    ("Location pages", "One page per city you want to win, each written for that area. These are what put you in the results under the map."),
    ("Citations and NAP", "Your name, address, and phone matched across the directories Google cross checks."),
    ("Review generation", "A follow-up sequence that asks every finished customer at the right moment."),
    ("Monthly reporting", "Where you rank across the grid, how it moved, and what came in."),
    ("Your website", "Built for the way local search works. Every client gets one."),
  ],

  "areas_h2": "Areas we work across LA County",
  "areas": ["Santa Monica","Sherman Oaks","Pasadena","Glendale","Burbank","Long Beach","Torrance","Culver City","Van Nuys","Woodland Hills","Studio City","Encino","Northridge","El Segundo","Redondo Beach","Silver Lake","Highland Park","Whittier","Downey","San Pedro"],
  "areas_note": "Your own radius matters more than this list. If your area is missing, ask and we will tell you honestly whether we can move it.",

  "faq": [
    ("Do you have to be based in Los Angeles to rank my business here?", "No. Every signal Google weighs belongs to your business: your location, your profile, your reviews, your site. We work with LA companies remotely and nothing about that changes."),
    ("Can one Google profile rank across all of Los Angeles?", "No listing ranks county wide. You win a core radius first, then push outward with location pages as the profile gains strength."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some areas move sooner, dense LA cities take longer, and we tell you which yours is before you commit."),
    ("I already have a profile and a website. Do I start over?", "You keep both. Starting fresh throws away your review history and the listing's age. We fix what exists and build from there."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out how far your listing actually reaches.",
  "cta_p": "We map where you rank across LA, show you which areas are winnable now, and tell you what it takes.",
}

HOUSTON = {
  "slug": "local-seo-houston",
  "city": "Houston",
  "short": "Houston",
  "region": "the Houston metro",
  "title": "Local SEO Agency in Houston | LocalScaling",
  "meta": "Local SEO for Houston service businesses. We get contractors, clinics, and practices into the Google map pack and the search results under it, suburb by suburb, from the Loop to the Grand Parkway. Starting at $1,500/mo.",
  "eyebrow": "Serving the Houston metro",
  "h1": "Local SEO agency in Houston",
  "lede": "We get local service businesses into the map pack and the search results under it, in the suburbs and neighborhoods their customers actually search from. Houston is a ring of towns that each search on their own, and a campaign built for one address stalls at the Beltway.",

  "why_eyebrow": "Why Houston is different",
  "why_h2": "The suburbs are the market, and each one searches by name",
  "why_paragraphs": [
    "Houston is spread across a huge area, and most of the people who live here live outside the Loop. Ask someone where they are from and they say Katy, Pearland, Cypress, or The Woodlands before they say Houston. They search the same way. An electrician in Katy will not show on the map for a homeowner in Clear Lake, and a clinic in The Heights will not show for a family in Sugar Land, however good the profile.",
    ("pull", "A profile pinned to one address reaches one slice of the metro. The rest of it needs pages with the suburb's name on them."),
    "Then there is the weather. Air conditioners fail in the same weeks for everyone, and a storm sends the whole city looking for a roofer or a restoration crew at once. Google decides who shows up in those weeks based on what your profile and site looked like months earlier, so the build happens before the season.",
    "The last difference is language. A large share of Houston households speak Spanish at home. For some trades a Spanish page on the site and a Spanish reply to reviews earn calls an English only campaign never sees. We check whether that is true for your trade before we suggest it.",
  ],

  "search_example": "ac repair Katy",
  "pack_rows": [("Your business", "HVAC contractor · 1.2 mi"), ("Another company", "Air conditioning repair service · 2.4 mi"), ("Another company", "HVAC contractor · 4.1 mi")],
  "organic_rows": [("AC repair in Katy, same day service", "yourbusiness.com"), ("AC repair companies in Katy", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in Houston searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the suburb they are standing in. A business that holds a spot in both, in that suburb, gets the call.",

  "how_h2": "Built around how Houston searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the metro, from the Loop out past the Grand Parkway. One search from your own office tells you almost nothing. Everything after that is built on the grid."),
    ("We build pages for the suburbs by name", "Nobody in Pearland searches for a roofer in Houston. They search Pearland, and a family in Cypress searches Cypress, so your site and profile are built around the names people type."),
    ("We set the profile up the way Google expects", "Plenty of Houston businesses run from a truck or from home. Google calls that a service area business, and setting it up wrong caps your reach before any content work begins."),
    ("We put your license where people can check it", "Electricians and air conditioning contractors hold a state license, plumbers hold one from their own board, and clinics have a state board. Any customer can look it up. Putting it on your site and profile gives Google and the customer something they can verify."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around where you actually work, photos, and posts. This is what wins the map."),
    ("Suburb pages", "One page per suburb or neighborhood you want to win, each written for that area. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Texas and trade specific ones."),
    ("Review generation", "A follow-up sequence that asks every finished customer at the right moment, in English or Spanish."),
    ("Monthly reporting", "Where you rank on the grid, suburb by suburb, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every suburb and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across the Houston metro",
  "areas": ["The Heights","Montrose","River Oaks","Midtown","Memorial","Uptown","Bellaire","West University Place","Meyerland","Spring Branch","Westchase","Energy Corridor","Clear Lake","Kingwood","Sugar Land","Katy","Cypress","Pearland","The Woodlands","Pasadena"],
  "areas_note": "Your own reach matters more than this list. If your area is missing, ask and we will tell you honestly whether we can move it.",

  "faq": [
    ("Do you have to be based in Houston to rank my business here?", "No. Every signal Google weighs belongs to your business: your location, your profile, your reviews, your site. We work with Houston companies remotely and nothing about that changes."),
    ("Can one Google profile rank across the whole metro?", "No listing ranks from the Loop to the Grand Parkway. You win a core reach first, then push outward with suburb pages as the profile gains strength."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some suburbs move sooner, the dense parts inside the Loop take longer, and we tell you which yours is before you commit."),
    ("Our trucks go all over the metro. Do we need a second office?", "Only if it is a real one. A second listing needs a staffed address with real hours, and a mailbox or a rented desk gets the whole account suspended. Until then the suburbs are covered by pages and by the service area on your profile."),
    ("Should our site have a Spanish version?", "For some trades in some parts of the metro, yes, and we will tell you which. When it makes sense we build the pages properly, in Spanish someone would actually speak, and we set up the review replies to match."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Houston you can actually win.",
  "cta_p": "We map where you rank across the metro, show you which suburbs are winnable now, and tell you what it takes.",
}

PHOENIX = {
  "slug": "local-seo-phoenix",
  "city": "Phoenix",
  "short": "Phoenix",
  "region": "the Valley",
  "title": "Local SEO Agency in Phoenix | LocalScaling",
  "meta": "Local SEO for Phoenix service businesses. We get contractors, clinics, and practices into the Google map pack and the search results under it, city by city across the Valley. Starting at $1,500/mo.",
  "eyebrow": "Serving the Valley",
  "h1": "Local SEO agency in Phoenix",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Valley cities their customers search from. Phoenix is one metro made of many cities, and people search by the name of the one they live in.",

  "why_eyebrow": "Why Phoenix is different",
  "why_h2": "The Valley is a set of cities, and each one searches by name",
  "why_paragraphs": [
    "People here say they live in the Valley, then they name the city. Mesa, Chandler, Gilbert, Scottsdale, Glendale, Peoria. Each has its own city hall and its own name in the search bar. A pest control company in Mesa will not show on the map for a homeowner in Peoria, and a dental practice in Scottsdale will not show for a family in Goodyear, however strong the profile.",
    ("pull", "One profile reaches one part of the Valley. The rest of it needs pages with each city's name on them."),
    "Then there is the heat. Air conditioners, pools, and roofs all get tested in the same summer weeks, and a monsoon storm sends whole neighborhoods looking for help on the same night. In the cooler months the winter visitors come back, and some trades get busier just as others slow down. Google decides who shows up in each rush based on what your profile and site looked like before it started.",
    "The Valley also keeps building outward. New neighborhoods at the edges fill with families who have no plumber, dentist, or accountant yet, and they find one by searching the name of the town they just moved to.",
  ],

  "search_example": "pest control Mesa",
  "pack_rows": [("Your business", "Pest control service · 0.9 mi"), ("Another company", "Pest control service · 2.2 mi"), ("Another company", "Pest control service · 3.6 mi")],
  "organic_rows": [("Pest and scorpion control in Mesa", "yourbusiness.com"), ("Pest control companies in Mesa", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in the Valley searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the city they are searching from. A business that holds a spot in both, in that city, gets the call.",

  "how_h2": "Built around how the Valley searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the metro, from the West Valley to the East Valley. A search from your own office says almost nothing about the rest. The plan is built on the grid."),
    ("We build a page for each city you serve", "Nobody in Gilbert searches for an electrician in Phoenix. They type Gilbert, and a family in Surprise types Surprise. Your site and profile are built around the names people actually use."),
    ("We set the profile up the way Google expects", "A lot of Valley businesses run from a truck or a home office. Google calls that a service area business. Set it up wrong and your reach is capped before any page gets written."),
    ("We plan around your busy season", "Summer and monsoon season for some trades, the winter months for others. The profile, the pages, and the review push are in place before your rush begins, because the rankings in July come from the work done in spring."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the cities you actually work, photos, and posts. This is what wins the map."),
    ("City pages", "One page for each Valley city you want to win, written for that city. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Arizona and trade ones."),
    ("Review generation", "A follow-up that asks every finished customer at the right moment, all year, including the slow months."),
    ("Monthly reporting", "Where you rank on the grid, city by city, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every city and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across the Valley",
  "areas": ["Downtown Phoenix","Arcadia","Biltmore","Desert Ridge","Ahwatukee","Laveen","Paradise Valley","Scottsdale","Tempe","Mesa","Chandler","Gilbert","Queen Creek","Glendale","Peoria","Surprise","Goodyear","Avondale","Cave Creek","Fountain Hills"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your city is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston"],

  "faq": [
    ("Do you need to be in Phoenix to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Valley campaigns remotely and the work is the same."),
    ("Can one profile cover Phoenix, Scottsdale, and the East Valley?", "No single listing reaches the whole Valley. You win the cities closest to you first, then reach further out with city pages as the profile gets stronger."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some cities move sooner than others, and we tell you which yours is before you commit."),
    ("We are slow all summer. Is it worth running the whole year?", "Yes. The slow months are when the work gets done, so the rankings are there when the busy months arrive. Reviews from last season keep working through this one."),
    ("Our office is in one city and we work in five. Do we need more addresses?", "No. The other cities are covered by your service area and by a page for each one. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which Valley cities you can win.",
  "cta_p": "We map where you rank from one side of the Valley to the other, show you which cities are winnable now, and tell you what it takes.",
}

DALLAS = {
  "slug": "local-seo-dallas",
  "city": "Dallas",
  "short": "Dallas",
  "region": "the Dallas side of the Metroplex",
  "title": "Local SEO Agency in Dallas | LocalScaling",
  "meta": "Local SEO for Dallas service businesses. We get contractors, clinics, and practices into the Google map pack and the search results under it, from Oak Cliff to Frisco. Starting at $1,500/mo.",
  "eyebrow": "Serving Dallas and its suburbs",
  "h1": "Local SEO agency in Dallas",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Dallas neighborhoods and suburbs their customers search from. The Metroplex is one name on a map and dozens of markets in the search bar.",

  "why_eyebrow": "Why Dallas is different",
  "why_h2": "Every suburb searches by its own name",
  "why_paragraphs": [
    "Most people in the Dallas area live outside the city limits. Plano, Frisco, McKinney, Richardson, Garland, Irving. Each is its own city with its own name, and people type that name when they search. A roofer in Garland will not show on the map for a homeowner in Frisco, and a physical therapy clinic in Lakewood will not show for a family in Carrollton, however strong the profile.",
    ("pull", "A profile tied to one address reaches one part of the Metroplex. Every suburb past that needs a page with its own name on it."),
    "Fort Worth is the other half of DFW, and it searches as its own market. A company that wants both needs a plan for each side, and most should win the side they are on first.",
    "Then there is the weather. Spring storms bring hail across North Texas, and a single evening can send whole neighborhoods looking for a roofer, a glass company, or an auto body shop. Summer heat tests every air conditioner at once. Google decides who shows up in those weeks from what your profile and site looked like before the storm.",
    "The northern suburbs also keep growing. New subdivisions fill with families who have no dentist, electrician, or insurance agent yet, and they find one by searching the name of the town they just moved to.",
  ],

  "search_example": "roof repair Frisco",
  "pack_rows": [("Your business", "Roofing contractor · 1.1 mi"), ("Another company", "Roofing contractor · 2.3 mi"), ("Another company", "Roofing contractor · 3.8 mi")],
  "organic_rows": [("Hail damage roof repair in Frisco", "yourbusiness.com"), ("Roofers in Frisco", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in the Dallas area searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the suburb or neighborhood they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how Dallas searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the Dallas side of the Metroplex, from Oak Cliff up to the northern suburbs. A search from your own office tells you almost nothing about the rest. The plan is built on the grid."),
    ("We build a page for each suburb you serve", "Nobody in McKinney searches for a dentist in Dallas. They type McKinney, and a family in Mesquite types Mesquite. Your site and profile are built around the names people actually use."),
    ("We get ready before storm season", "For roofers, restoration crews, and anyone else the spring storms keep busy, the profile, the pages, and the review push are in place before hail season. The rankings you have the morning after a storm come from work done months earlier."),
    ("We put your license where people can check it", "In Texas, air conditioning and heating contractors are licensed by the state, and clinics and practices have their own boards. Any customer can look a license up. Putting it on your site and profile gives Google and the customer something to verify."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the suburbs you actually work, photos, and posts. This is what wins the map."),
    ("Suburb and neighborhood pages", "One page for each place you want to win, written for that place. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Texas and trade ones."),
    ("Review generation", "A follow-up that asks every finished customer at the right moment, and keeps asking after the busy season ends."),
    ("Monthly reporting", "Where you rank on the grid, suburb by suburb, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every suburb and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Dallas and its suburbs",
  "areas": ["Uptown","Oak Lawn","Deep Ellum","Lower Greenville","Lakewood","Lake Highlands","Preston Hollow","Oak Cliff","Bishop Arts District","Highland Park","University Park","Plano","Frisco","McKinney","Allen","Richardson","Garland","Irving","Carrollton","Mesquite"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your suburb is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix"],

  "faq": [
    ("Do you need to be in Dallas to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Dallas campaigns remotely and the work is the same."),
    ("Can one profile cover Dallas and Fort Worth?", "No single listing reaches across the whole Metroplex. You win the area around your address first, then reach further with suburb pages as the profile gets stronger. Fort Worth is usually a separate push."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some suburbs move sooner than others, and we tell you which yours is before you commit."),
    ("Our office is in Dallas and most of our work is in Collin County. Is that a problem?", "No. Your service area and a page for each suburb cover the places you drive to. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("Every roofer in town shows up after a hailstorm. How do we stand out?", "By being ready before it hits. Recent reviews, true hours, real photos of your crew, and a page for each suburb are what Google has to go on when the searches spike. They cannot be built the morning after."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which Dallas suburbs you can win.",
  "cta_p": "We map where you rank across the Dallas side of the Metroplex, show you which suburbs are winnable now, and tell you what it takes.",
}

SAN_DIEGO = {
  "slug": "local-seo-san-diego",
  "city": "San Diego",
  "short": "San Diego",
  "region": "San Diego County",
  "title": "Local SEO Agency in San Diego | LocalScaling",
  "meta": "Local SEO for San Diego service businesses. We get contractors, clinics, and practices into the Google map pack and the search results under it, from North County to the South Bay. Starting at $1,500/mo.",
  "eyebrow": "Serving San Diego County",
  "h1": "Local SEO agency in San Diego",
  "lede": "We get local service businesses into the map pack and the search results under it, in the San Diego neighborhoods and county towns their customers search from. The county splits into regions that rarely cross into each other, and people search that way too.",

  "why_eyebrow": "Why San Diego is different",
  "why_h2": "Canyons, mesas, and regions that search on their own",
  "why_paragraphs": [
    "Locals talk about the county in pieces. North County, East County, the South Bay, the beach towns, and the neighborhoods of the city itself. Canyons and freeways cut the city into pockets, and a drive that looks short on a map can take a long time at five o'clock. An electrician in Chula Vista will not show on the map for a homeowner in Carlsbad, and a dental office in Clairemont will not show for a family in El Cajon, however strong the profile.",
    ("pull", "One profile reaches one part of the county. Every region past that needs pages with its own names on them."),
    "The weather changes a few miles inland. The coast stays mild under the marine layer, and the inland valleys get real summer heat. A cooling company, a pool service, or a pest control crew sees a different year in Santee than in Pacific Beach, and the pages for each should say so.",
    "San Diego is also a military town, and families move in and out all year. A family that just arrived at a new base has no dentist, no mechanic, and no accountant here yet. They find one by searching the name of the neighborhood they just rented in.",
    "In the South Bay many households speak Spanish at home. For some trades a Spanish page and Spanish review replies earn calls an English only campaign never sees. We check whether that is true for your trade before we suggest it.",
  ],

  "search_example": "electrician Chula Vista",
  "pack_rows": [("Your business", "Electrician · 1.0 mi"), ("Another company", "Electrician · 2.1 mi"), ("Another company", "Electrical installation service · 3.4 mi")],
  "organic_rows": [("Panel upgrades and EV chargers in Chula Vista", "yourbusiness.com"), ("Electricians in Chula Vista", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in San Diego searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood they are searching from. A business that holds a spot in both, in that neighborhood, gets the call.",

  "how_h2": "Built around how San Diego searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the county, from Oceanside down to the border. A search from your own office says almost nothing about the rest. The plan is built on the grid."),
    ("We build pages region by region", "Nobody in Encinitas searches for a dentist in San Diego. They type Encinitas, and a family in La Mesa types La Mesa. We start with the region you are in and add the next one as the profile gets stronger."),
    ("We write for the coast and for inland", "Where the work changes with the climate, the pages change with it. A page for Escondido talks about the heat, and a page for Point Loma talks about salt air and damp. Only where that is true for your trade."),
    ("We put your license where people can check it", "California contractors hold a license from the Contractors State License Board, and anyone can look one up on the board's site. Clinics and practices have their own state boards. Putting the number on your site and profile gives Google and the customer something to verify."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the regions you actually work, photos, and posts. This is what wins the map."),
    ("Neighborhood and town pages", "One page for each place you want to win, written for that place. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the California and trade ones."),
    ("Review generation", "A follow-up that asks every finished customer at the right moment, in English or Spanish."),
    ("Monthly reporting", "Where you rank on the grid, region by region, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across San Diego County",
  "areas": ["La Jolla","Pacific Beach","Point Loma","North Park","Hillcrest","Mission Valley","Clairemont","Kearny Mesa","Mira Mesa","Rancho Bernardo","Carmel Valley","Del Mar","Encinitas","Carlsbad","Oceanside","Escondido","Poway","La Mesa","El Cajon","Chula Vista"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your neighborhood is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas"],

  "faq": [
    ("Do you need to be in San Diego to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run San Diego campaigns remotely and the work is the same."),
    ("Can one profile cover North County and the South Bay?", "No single listing reaches the whole county. You win the region around your address first, then reach further with town pages as the profile gets stronger."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some neighborhoods move sooner than others, and we tell you which yours is before you commit."),
    ("A lot of our customers are military families who move every few years. Is that a problem?", "It is a steady source of new customers. Every move brings a family that needs a new provider and searches for one. Recent reviews and a page for the neighborhoods near the bases help you be the one they pick."),
    ("Should our site have a Spanish version?", "For some trades in some parts of the county, yes, and we will tell you which. When it makes sense we build the pages properly, in Spanish someone would actually speak, and we set up the review replies to match."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of San Diego you can win.",
  "cta_p": "We map where you rank across the county, show you which neighborhoods are winnable now, and tell you what it takes.",
}

CHICAGO = {
  "slug": "local-seo-chicago",
  "city": "Chicago",
  "short": "Chicago",
  "region": "Chicagoland",
  "title": "Local SEO Agency in Chicago | LocalScaling",
  "meta": "Local SEO for Chicago service businesses. We get contractors, clinics, and practices into the Google map pack and the search results under it, from Rogers Park to Beverly and out into the suburbs. Starting at $1,500/mo.",
  "eyebrow": "Serving Chicago and its suburbs",
  "h1": "Local SEO agency in Chicago",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Chicago neighborhoods and suburbs their customers search from. Chicago is a city of neighborhoods, and people search it one neighborhood at a time.",

  "why_eyebrow": "Why Chicago is different",
  "why_h2": "People here search by neighborhood",
  "why_paragraphs": [
    "Ask someone in Chicago where they live and they name a neighborhood. Logan Square, Bridgeport, Rogers Park, Beverly. They search the same way. A dentist in Lincoln Park will not show on the map for a family in Hyde Park, and a heating company in Portage Park will not show for a homeowner in Evanston, however strong the profile.",
    ("pull", "The city is dozens of small markets laid along the lake. One profile reaches a few of them."),
    "Past the city limits the suburbs run out in every direction, into DuPage, Lake, Will, Kane, and McHenry counties, and east into Northwest Indiana. Each town searches by its own name, and Indiana is a different state with its own rules. Most businesses should win the side of the region they are on first.",
    "Winter decides a lot. One cold snap sends half the city looking for a furnace repair or a plumber for a frozen pipe on the same night, and heavy summer storms send people looking for help with a wet basement. Google decides who shows up on those nights from what your profile and site looked like before the weather turned.",
    "Much of the city is older housing. Two-flats, bungalows, greystones, and brick that needs tuckpointing. The searches follow the buildings, and a page that names the work an old Chicago house needs reads like it came from someone who has been inside one.",
  ],

  "search_example": "dentist Logan Square",
  "pack_rows": [("Your business", "Dentist · 0.6 mi"), ("Another practice", "Dentist · 1.2 mi"), ("Another practice", "Cosmetic dentist · 1.9 mi")],
  "organic_rows": [("Family dentist in Logan Square", "yourbusiness.com"), ("Dentists in Logan Square", "a directory"), ("Another practice", "anotherpractice.com")],
  "both_intro": "When someone in Chicago searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood or suburb they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how Chicago searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the city and the suburbs you serve, from Rogers Park down to Beverly. A search from your own office tells you almost nothing about the rest. The plan is built on the grid."),
    ("We build a page for each neighborhood and suburb", "Nobody in Oak Park searches for a dentist in Chicago. They type Oak Park, and a family in Andersonville types Andersonville. Your site and profile are built around the names people actually use."),
    ("We get ready before winter", "For heating, plumbing, roofing, and anyone else the cold keeps busy, the profile, the pages, and the review push are in place by the fall. The rankings you have on the first frozen night come from work done months earlier."),
    ("We put your license where people can check it", "In Illinois, roofing contractors are licensed by the state's Department of Financial and Professional Regulation, and anyone can look a license up on its site. Clinics and practices have their own boards. Putting the number on your site and profile gives Google and the customer something to verify."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the neighborhoods and suburbs you actually work, photos, and posts. This is what wins the map."),
    ("Neighborhood and suburb pages", "One page for each place you want to win, written for that place. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Illinois and trade ones."),
    ("Review generation", "A follow-up that asks every finished customer at the right moment, and keeps asking after the winter rush ends."),
    ("Monthly reporting", "Where you rank on the grid, neighborhood by neighborhood, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Chicago and its suburbs",
  "areas": ["Lincoln Park","Lakeview","Wicker Park","Bucktown","Logan Square","West Loop","River North","Pilsen","Bridgeport","Hyde Park","Bronzeville","Andersonville","Rogers Park","Portage Park","Jefferson Park","Beverly","Evanston","Oak Park","Naperville","Schaumburg"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your neighborhood or suburb is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego"],

  "faq": [
    ("Do you need to be in Chicago to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Chicago campaigns remotely and the work is the same."),
    ("Can one profile cover the city and the suburbs?", "No single listing reaches all of Chicagoland. You win the area around your address first, then reach further with neighborhood and suburb pages as the profile gets stronger."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some neighborhoods move sooner than others, and we tell you which yours is before you commit."),
    ("We are in the suburbs and want customers in the city too. Can we reach them?", "Yes, in steps. The towns around your address come first. The city neighborhoods closest to you come next, each with its own page. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("Winter is our busy season. When should we start?", "Before it. Spring or summer is best, so the profile and pages have months to settle before the first cold snap. Starting later still helps, mostly with the winter after."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Chicago you can win.",
  "cta_p": "We map where you rank across the city and the suburbs you serve, show you which neighborhoods are winnable now, and tell you what it takes.",
}

SAN_ANTONIO = {
  "slug": "local-seo-san-antonio",
  "city": "San Antonio",
  "short": "San Antonio",
  "region": "the San Antonio area",
  "title": "Local SEO Agency in San Antonio | LocalScaling",
  "meta": "Local SEO for San Antonio service businesses. We get contractors, clinics, and practices into the Google map pack and the search results under it, from Stone Oak to Southtown and out to New Braunfels. Starting at $1,500/mo.",
  "eyebrow": "Serving San Antonio and the towns around it",
  "h1": "Local SEO agency in San Antonio",
  "lede": "We get local service businesses into the map pack and the search results under it, in the San Antonio neighborhoods and nearby towns their customers search from. The city keeps growing outward past its loops, and people search by the part of town they live in.",

  "why_eyebrow": "Why San Antonio is different",
  "why_h2": "Small cities inside a big one",
  "why_paragraphs": [
    "San Antonio has small cities inside it. Alamo Heights, Olmos Park, Terrell Hills, Castle Hills, Leon Valley, and Windcrest each sit within the larger city with their own names, and the people who live there search with those names. An AC company in Leon Valley will not show on the map for a homeowner in Windcrest, and a physical therapy clinic in Stone Oak will not show for a family in Southtown, however strong the profile.",
    ("pull", "Every new subdivision past 1604 is one more place name someone will type into Google."),
    "The city keeps spreading. Loop 410 and Loop 1604 ring it, and much of the newer building sits past 1604, out toward Alamo Ranch, Helotes, and Stone Oak. Up I-35 the suburbs run northeast through Live Oak, Universal City, and Schertz toward New Braunfels, and Boerne sits to the northwest in the Hill Country. Each one searches by its own name.",
    "Summers are long and hot, and an air conditioner that quits in July is an emergency. Heavy rain can flood low water crossings in a few hours. Google decides who shows up on those days from what your profile and site looked like before them.",
    "San Antonio is a military city. Joint Base San Antonio covers Fort Sam Houston, Lackland, and Randolph, and families arrive all year with no plumber, no vet, and no accountant here yet. They find one by searching the neighborhood they just moved into.",
  ],

  "search_example": "ac repair Stone Oak",
  "pack_rows": [("Your business", "Air conditioning contractor · 0.9 mi"), ("Another company", "HVAC contractor · 1.8 mi"), ("Another company", "Air conditioning repair service · 2.7 mi")],
  "organic_rows": [("AC repair and replacement in Stone Oak", "yourbusiness.com"), ("AC repair in Stone Oak", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in San Antonio searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood or town they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how San Antonio searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the city and the towns you serve, from Helotes over to Converse. A search from your own office says little about the rest. The plan is built on the grid."),
    ("We build a page for each neighborhood and town", "Nobody in Boerne searches for an electrician in San Antonio. They type Boerne, and a family in Alamo Heights types Alamo Heights. Your site and profile are built around the names people actually use."),
    ("We are ready before the heat", "For cooling, plumbing, pest control, and anyone else the summer keeps busy, the profile, the pages, and the review push are in place by spring. The calls you get in July come from work done months before."),
    ("We put your license where people can check it", "In Texas, air conditioning and refrigeration contractors are licensed by the Texas Department of Licensing and Regulation, and anyone can look a license up on its site. Clinics and practices have their own state boards. Putting the number on your site and profile gives Google and the customer something to verify."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the parts of town you actually work, photos, and posts. This is what wins the map."),
    ("Neighborhood and town pages", "One page for each place you want to win, written for that place. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Texas and trade ones."),
    ("Review generation", "A follow-up that asks every finished customer at the right moment, in English or Spanish."),
    ("Monthly reporting", "Where you rank on the grid, area by area, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across San Antonio and nearby towns",
  "areas": ["Alamo Heights","Olmos Park","Terrell Hills","Monte Vista","Tobin Hill","Southtown","King William","Dignowity Hill","Medical Center","Stone Oak","Shavano Park","Leon Valley","Helotes","Alamo Ranch","Windcrest","Live Oak","Universal City","Schertz","Boerne","New Braunfels"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your part of town is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago"],

  "faq": [
    ("Do you need to be in San Antonio to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run San Antonio campaigns remotely and the work is the same."),
    ("Can one profile cover the whole city?", "No single listing reaches from Helotes to Schertz. You win the area around your address first, then reach further with neighborhood and town pages as the profile gets stronger."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of town move sooner than others, and we tell you which yours is before you commit."),
    ("We are in Alamo Heights. Should our pages say Alamo Heights or San Antonio?", "Both. People who live there search by the small city's name, and people nearby search for San Antonio. Your profile uses your real address, and your site gets a page for each name you want to win."),
    ("Our customers stretch from the city up to New Braunfels. Where do we start?", "Where you are. The neighborhoods around your address come first, then the towns along the way, each with its own page. A second listing up the highway needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of San Antonio you can win.",
  "cta_p": "We map where you rank across the city and the towns you serve, show you which areas are winnable now, and tell you what it takes.",
}

AUSTIN = {
  "slug": "local-seo-austin",
  "city": "Austin",
  "short": "Austin",
  "region": "the Austin area",
  "title": "Local SEO Agency in Austin | LocalScaling",
  "meta": "Local SEO for Austin service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Hyde Park to Circle C and up to Round Rock. Starting at $1,500/mo.",
  "eyebrow": "Serving Austin and the Hill Country towns around it",
  "h1": "Local SEO agency in Austin",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Austin neighborhoods and nearby towns their customers search from. New people arrive here all the time, and they find every service they need by searching the name of the place they just moved to.",

  "why_eyebrow": "Why Austin is different",
  "why_h2": "A city full of people with no one to call yet",
  "why_paragraphs": [
    "Austin keeps filling with people who just got here. They have no family dentist, no electrician, and no lawyer they trust, and nobody to ask. So they search, and they read the reviews harder than someone who grew up here would. The businesses they find in their first year are often the ones they keep.",
    ("pull", "Someone who moved to Leander last month types Leander. They do not type Austin."),
    "The growth runs along I-35. North of the city it reaches Pflugerville, Round Rock, and Georgetown, south it reaches Buda and Kyle, and west it climbs into the Hill Country toward Lakeway and Bee Cave. Each of those towns is its own search. A law firm in Round Rock will not show on the map for a family in Kyle, and an electrician near Mueller will not show for a homeowner in Circle C, however strong the profile.",
    "Inside the city the river splits it. Locals talk about north and south of the river, and the older central neighborhoods like Hyde Park, Travis Heights, and Tarrytown have very different homes and needs from the new subdivisions at the edges. A page for each part of town lets you speak to the people who live there.",
    "The weather adds its own rushes. Summers are long and hot, heavy rain can flood creeks fast, and a rare hard freeze can send the whole city looking for help at once. Google decides who shows up on those days from what your profile and site looked like before them.",
  ],

  "search_example": "family lawyer Round Rock",
  "pack_rows": [("Your firm", "Family law attorney · 0.8 mi"), ("Another firm", "Family law attorney · 1.9 mi"), ("Another firm", "Law firm · 3.2 mi")],
  "organic_rows": [("Divorce and custody lawyer in Round Rock", "yourfirm.com"), ("Family lawyers in Round Rock", "a directory"), ("Another firm", "anotherfirm.com")],
  "both_intro": "When someone in the Austin area searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood or town they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how Austin searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the city and the towns you serve, from Cedar Park down to Buda. A search from your own desk tells you very little about the rest. The plan is built on the grid."),
    ("We build a page for each neighborhood and town", "Nobody in Georgetown searches for a dentist in Austin. They type Georgetown, and a family in Travis Heights types Travis Heights. Your site and profile are built around the names people actually use."),
    ("We write for the newcomer", "Someone new to town reads more before they call. Your pages answer what they would have asked a neighbor: who you are, what you do, the areas you cover, and what working with you is like. Your reviews do the rest."),
    ("We put your license where people can check it", "In Texas, electricians and electrical contractors are licensed by the Texas Department of Licensing and Regulation, and anyone can search a license on its site. Health, legal, and financial practices answer to their own state bodies. A number on your site and profile gives Google and the customer something to verify."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the parts of town you really work, photos, and posts. This is what wins the map."),
    ("Neighborhood and town pages", "One page for each place you want to win, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Texas and industry ones."),
    ("Review generation", "A follow-up that asks every happy customer at the right moment, so new arrivals have plenty of recent reviews to read."),
    ("Monthly reporting", "Where you rank on the grid, area by area, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Austin and nearby towns",
  "areas": ["Hyde Park","Clarksville","Tarrytown","Travis Heights","Bouldin Creek","Zilker","Mueller","Allandale","Crestview","Circle C Ranch","West Lake Hills","Round Rock","Cedar Park","Leander","Georgetown","Pflugerville","Lakeway","Bee Cave","Kyle","Buda"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your part of town is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio"],

  "faq": [
    ("Do you need to be in Austin to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Austin campaigns remotely and the work is the same."),
    ("Can one profile cover Austin, Round Rock, and Kyle?", "No single listing reaches that far. You win the area around your address first, then reach further with town pages as the profile gets stronger."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of town move sooner than others, and we tell you which yours is before you commit."),
    ("Our office is in Cedar Park. Should our pages say Cedar Park or Austin?", "Both, each on its own page. People who live there search for Cedar Park, and people further in search for Austin. Your profile keeps your real address, and your site gets a page for each name you want to win."),
    ("We are south of the river and a lot of our customers are north. Is that a problem?", "Your service area and a page for each part of town cover the places you go. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Austin you can win.",
  "cta_p": "We map where you rank across the city and the towns you serve, show you which areas are winnable now, and tell you what it takes.",
}

JACKSONVILLE = {
  "slug": "local-seo-jacksonville",
  "city": "Jacksonville",
  "short": "Jacksonville",
  "region": "the Jacksonville area",
  "title": "Local SEO Agency in Jacksonville | LocalScaling",
  "meta": "Local SEO for Jacksonville service businesses. We get contractors, clinics, and agencies into the Google map pack and the search results under it, from Riverside to the Beaches and down to Mandarin. Starting at $1,500/mo.",
  "eyebrow": "Serving Jacksonville, the Beaches, and the towns around them",
  "h1": "Local SEO agency in Jacksonville",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Jacksonville neighborhoods and nearby towns their customers search from. The city covers a huge area, and people here search by the side of the river they live on and the name of their neighborhood.",

  "why_eyebrow": "Why Jacksonville is different",
  "why_h2": "One city spread across a whole county",
  "why_paragraphs": [
    "Jacksonville and Duval County merged into one government decades ago, so the city reaches from the farmland out west to the Atlantic. On paper it is one place. In search it is dozens. A family in Mandarin types Mandarin, and a homeowner in Arlington types Arlington. An insurance agency in Riverside will not show on the map for someone in Oceanway, however strong the profile.",
    ("pull", "Someone in Neptune Beach types Neptune Beach. Jacksonville is the place over the bridge."),
    "The St. Johns River runs through the middle, and the bridges decide where people are willing to drive. Locals sort the city into the Northside, the Westside, the Southside, Arlington, and the Beaches. Atlantic Beach, Neptune Beach, and Jacksonville Beach are their own cities, and Ponte Vedra Beach and Nocatee to the south sit in St. Johns County. Orange Park and Fleming Island to the southwest are in Clay County. Each one searches by its own name.",
    "Every hurricane season, people here watch the forecast and start making calls. Roofers, tree crews, insurance agents, and restoration companies all get busy around a storm, and so does anyone who fixes what water and wind leave behind. Google decides who shows up on those days from what your profile and site looked like before them.",
  ],

  "search_example": "home insurance agent Mandarin",
  "pack_rows": [("Your agency", "Insurance agency · 0.7 mi"), ("Another agency", "Insurance agency · 1.8 mi"), ("Another agency", "Insurance broker · 3.0 mi")],
  "organic_rows": [("Home and flood insurance in Mandarin", "youragency.com"), ("Insurance agents in Mandarin", "a directory"), ("Another agency", "anotheragency.com")],
  "both_intro": "When someone in the Jacksonville area searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood or town they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how Jacksonville searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the city and the towns you serve, from Fernandina Beach down to Nocatee. A search from your own office tells you very little about the other side of the river. The plan is built on the grid."),
    ("We build a page for each neighborhood and town", "Nobody in Fleming Island searches for a dentist in Jacksonville. They type Fleming Island, and a family in San Marco types San Marco. Your site and profile are built around the names people actually use."),
    ("We treat the Beaches as their own market", "The beach cities sit across the Intracoastal from the rest of town, and people there search close to home. If you want that work, it gets its own pages, its own reviews from beach customers, and its own spot on the grid."),
    ("We are ready before storm season", "For roofing, tree work, insurance, restoration, and anyone else a storm keeps busy, the profile, the pages, and the review push are in place by late spring. The calls that come in with a storm go to the businesses Google already trusts."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the parts of town you really cover, photos, and posts. This is what wins the map."),
    ("Neighborhood and town pages", "One page for each place you want to win, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Florida and industry ones."),
    ("Review generation", "A follow-up that asks every happy customer at the right moment, so each part of town has recent reviews from its own people."),
    ("Monthly reporting", "Where you rank on the grid, area by area, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Jacksonville and nearby towns",
  "areas": ["Riverside","Avondale","Ortega","San Marco","San Jose","Springfield","Murray Hill","Mandarin","Arlington","Southside","Deerwood","Baymeadows","Oceanway","Atlantic Beach","Neptune Beach","Jacksonville Beach","Ponte Vedra Beach","Nocatee","Orange Park","Fleming Island"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your part of town is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin"],

  "faq": [
    ("Do you need to be in Jacksonville to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Jacksonville campaigns remotely and the work is the same."),
    ("Can one profile cover the whole city and the Beaches?", "No single listing reaches from Oceanway to Ponte Vedra Beach. You win the area around your address first, then reach further with neighborhood and town pages as the profile gets stronger."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of town move sooner than others, and we tell you which yours is before you commit."),
    ("Our office is on the Westside and we want Southside customers. Is the river a problem?", "It makes the map harder, since Google weighs distance. Pages for the Southside neighborhoods you cover, a service area that includes them, and reviews from customers there are how you reach across. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("We are in Orange Park. Should our pages say Orange Park or Jacksonville?", "Both, each on its own page. People who live there search for Orange Park, and people across the county line search for Jacksonville. Your profile keeps your real address, and your site gets a page for each name you want to win."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Jacksonville you can win.",
  "cta_p": "We map where you rank across the city, the Beaches, and the towns you serve, show you which areas are winnable now, and tell you what it takes.",
}

FORT_WORTH = {
  "slug": "local-seo-fort-worth",
  "city": "Fort Worth",
  "short": "Fort Worth",
  "region": "Tarrant County and the towns around it",
  "title": "Local SEO Agency in Fort Worth | LocalScaling",
  "meta": "Local SEO for Fort Worth service businesses. We get contractors, clinics, and law firms into the Google map pack and the search results under it, from Fairmount to Keller and out to Weatherford. Starting at $1,500/mo.",
  "eyebrow": "Serving Fort Worth, the Mid-Cities, and Tarrant County",
  "h1": "Local SEO agency in Fort Worth",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Fort Worth neighborhoods and nearby towns their customers search from. Fort Worth is half of DFW on a map, and in the search bar it behaves like its own region.",

  "why_eyebrow": "Why Fort Worth is different",
  "why_h2": "The west side of the Metroplex searches on its own",
  "why_paragraphs": [
    "People here say Fort Worth, and they mean it. Most of the city sits in Tarrant County, with its own courts, its own suburbs, and its own sense of where home ends. Someone in Benbrook looking for a contractor wants one close by, and a company across the county in Mesquite rarely shows up for them on the map.",
    ("pull", "A family in Keller types Keller. Fort Worth is where they drive for a night out at the Stockyards."),
    "Between the two big cities sit the Mid-Cities: Hurst, Euless, Bedford, and their neighbors. People there search by their own town name, and the map can pull in businesses from either direction. A clinic in North Richland Hills will not show for a patient in Mansfield, however strong the profile, and a firm near Sundance Square will not show for someone in Southlake.",
    "The growth keeps pushing outward. North along I-35W toward Alliance and Saginaw, south toward Burleson, southwest toward Benbrook, and west into Parker County toward Weatherford. New neighborhoods fill with families who have no plumber, dentist, or lawyer yet, and they find one by searching the name of the place they just moved to.",
    "The ground matters too. North Texas clay swells when it rains and shrinks in a dry summer, so foundations, driveways, and sprinkler lines all take a beating, and the busy weeks for those trades follow the weather. Google decides who shows up in those weeks from what your profile and site looked like before them.",
  ],

  "search_example": "foundation repair Keller",
  "pack_rows": [("Your business", "Foundation repair service · 0.9 mi"), ("Another company", "Foundation repair service · 2.1 mi"), ("Another company", "Contractor · 3.4 mi")],
  "organic_rows": [("Foundation repair in Keller, free inspection", "yourbusiness.com"), ("Foundation repair companies in Keller", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in the Fort Worth area searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood or town they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how Fort Worth searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Fort Worth and the towns you serve, from Saginaw down to Burleson. A search from your own office tells you very little about the next town over. The plan is built on the grid."),
    ("We build a page for each neighborhood and town", "Nobody in Southlake searches for a dentist in Fort Worth. They type Southlake, and a family in Ryan Place types Ryan Place. Your site and profile are built around the names people actually use."),
    ("We pick a side of the Metroplex", "Most businesses here should win the Fort Worth side first. If you also want Dallas work, it gets its own plan once the west side is holding, because one profile cannot stretch across both."),
    ("We put your license where people can check it", "In Texas, electricians and air conditioning contractors are licensed by the Texas Department of Licensing and Regulation, and anyone can look a license up on its site. Lawyers, clinics, and other practices answer to their own state bodies. A number on your site and profile gives Google and the customer something to verify."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the towns you really work, photos, and posts. This is what wins the map."),
    ("Neighborhood and town pages", "One page for each place you want to win, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Texas and industry ones."),
    ("Review generation", "A follow-up that asks every happy customer at the right moment, so each town you serve has recent reviews from its own people."),
    ("Monthly reporting", "Where you rank on the grid, town by town, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Fort Worth and nearby towns",
  "areas": ["Near Southside","Fairmount","Ryan Place","Arlington Heights","Rivercrest","Tanglewood","Wedgwood","Stockyards","Alliance","Saginaw","Keller","Southlake","North Richland Hills","Hurst","Euless","Bedford","Benbrook","Burleson","Mansfield","Weatherford"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your part of town is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville"],

  "faq": [
    ("Do you need to be in Fort Worth to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Fort Worth campaigns remotely and the work is the same."),
    ("Can one profile cover Fort Worth and Dallas?", "No single listing reaches across the whole Metroplex. You win the area around your address first, then reach further with town pages as the profile gets stronger. Dallas is usually a separate push."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some towns move sooner than others, and we tell you which yours is before you commit."),
    ("We are in the Mid-Cities. Should our pages say Fort Worth or our town?", "Both, each on its own page. People nearby search for Bedford or Euless, and people further out search for Fort Worth. Your profile keeps your real address, and your site gets a page for each name you want to win."),
    ("Our shop is in Fort Worth and a lot of our work is out in Parker County. Is that a problem?", "Your service area and a page for each town you drive to cover it. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Fort Worth you can win.",
  "cta_p": "We map where you rank across Fort Worth and the towns you serve, show you which areas are winnable now, and tell you what it takes.",
}

CHARLOTTE = {
  "slug": "local-seo-charlotte",
  "city": "Charlotte",
  "short": "Charlotte",
  "region": "Mecklenburg County and the towns around it",
  "title": "Local SEO Agency in Charlotte | LocalScaling",
  "meta": "Local SEO for Charlotte service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from South End to Huntersville and across the line to Fort Mill. Starting at $1,500/mo.",
  "eyebrow": "Serving Charlotte, Lake Norman, and both sides of the state line",
  "h1": "Local SEO agency in Charlotte",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Charlotte neighborhoods and nearby towns their customers search from. The metro spills into two states and four directions, and people here search by the name of the place they live.",

  "why_eyebrow": "Why Charlotte is different",
  "why_h2": "A metro that sits on a state line",
  "why_paragraphs": [
    "Charlotte grew fast, and most of that growth landed outside the old city. Locals call downtown Uptown, and the neighborhoods around it each have their own name and their own crowd. A family in Myers Park and a young couple in NoDa live ten minutes apart and search for different businesses.",
    ("pull", "Someone in Fort Mill types Fort Mill. Charlotte is the city across the line where they work."),
    "Head south on I-77 and you are in South Carolina within half an hour. Fort Mill, Tega Cay, and Rock Hill sit in York County, and Indian Land sits in Lancaster County. People there shop in Charlotte and search close to home. The map pays no attention to the state line, and the searcher still types their own town.",
    "To the north, the towns around Lake Norman have filled in with families: Huntersville, Cornelius, Davidson, and Mooresville. To the east sit Matthews and Mint Hill, and Concord is up past the speedway. I-485 loops around the city, and plenty of people treat it as the line they will not cross for a service call. A roofing company in Steele Creek rarely shows on the map for a homeowner in Cornelius, however strong the profile.",
  ],

  "search_example": "AC repair Huntersville",
  "pack_rows": [("Your business", "HVAC contractor · 0.8 mi"), ("Another company", "Air conditioning contractor · 2.0 mi"), ("Another company", "HVAC contractor · 3.3 mi")],
  "organic_rows": [("AC repair in Huntersville, same day service", "yourbusiness.com"), ("HVAC companies in Huntersville", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in the Charlotte area searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood or town they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how Charlotte searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Charlotte and the towns you serve, from Mooresville down to Rock Hill. A search from your own office tells you very little about the other side of the loop. The plan is built on the grid."),
    ("We build a page for each neighborhood and town", "Nobody in Matthews searches for an accountant in Charlotte. They type Matthews, and someone in Dilworth types Dilworth. Your site and profile are built around the names people actually use."),
    ("We plan for both sides of the state line", "If you work in Fort Mill or Indian Land, those towns get their own pages and their own reviews from customers there. Your listings match on the North Carolina and South Carolina directories alike, so Google sees one business on both sides."),
    ("We treat Lake Norman as its own market", "The lake towns sit far enough north that a Charlotte address reads as a drive. If you want that work, it gets its own pages, its own reviews, and its own spot on the grid."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the towns you really cover, photos, and posts. This is what wins the map."),
    ("Neighborhood and town pages", "One page for each place you want to win, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, in both Carolinas and in your industry."),
    ("Review generation", "A follow-up that asks every happy customer at the right moment, so each town you serve has recent reviews from its own people."),
    ("Monthly reporting", "Where you rank on the grid, town by town, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Charlotte and nearby towns",
  "areas": ["Uptown","South End","NoDa","Plaza Midwood","Dilworth","Myers Park","SouthPark","Ballantyne","University City","Steele Creek","Matthews","Mint Hill","Huntersville","Cornelius","Mooresville","Concord","Gastonia","Fort Mill","Indian Land","Rock Hill"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your part of town is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth"],

  "faq": [
    ("Do you need to be in Charlotte to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Charlotte campaigns remotely and the work is the same."),
    ("We are in Charlotte and want customers in Fort Mill and Rock Hill. Does the state line matter?", "Google ignores it. Distance still matters, so you reach across with a page for each South Carolina town you serve, a service area that includes them, and reviews from customers there."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of town move sooner than others, and we tell you which yours is before you commit."),
    ("Can one profile cover the whole metro?", "No single listing reaches from Mooresville to Rock Hill. You win the area around your address first, then reach further with town pages as the profile gets stronger. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("We are in Huntersville. Should our pages say Huntersville or Charlotte?", "Both, each on its own page. People nearby search for Huntersville or Lake Norman, and people further south search for Charlotte. Your profile keeps your real address, and your site gets a page for each name you want to win."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Charlotte you can win.",
  "cta_p": "We map where you rank across Charlotte, Lake Norman, and the towns over the state line, show you which areas are winnable now, and tell you what it takes.",
}

COLUMBUS = {
  "slug": "local-seo-columbus",
  "city": "Columbus",
  "short": "Columbus",
  "region": "Central Ohio and the suburbs around it",
  "title": "Local SEO Agency in Columbus | LocalScaling",
  "meta": "Local SEO for Columbus service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from German Village to Dublin and out to New Albany. Starting at $1,500/mo.",
  "eyebrow": "Serving Columbus, the suburbs, and Central Ohio",
  "h1": "Local SEO agency in Columbus",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Columbus neighborhoods and suburbs their customers search from. Central Ohio is a ring of separate towns around one big city, and people here search by the one they call home.",

  "why_eyebrow": "Why Columbus is different",
  "why_h2": "A city stitched together from a lot of names",
  "why_paragraphs": [
    "Columbus grew by taking in land around it, so the city line wanders. A Columbus mailing address can sit in a township, or right beside a suburb with its own city hall and its own schools. People here know which side they live on, and they search by that name.",
    ("pull", "A family in Westerville types Westerville. Columbus is where they go for a game at the Horseshoe."),
    "Inside the city, the neighborhoods carry their own names too. Short North, German Village, Clintonville, Victorian Village, and the University District around Ohio State each have their own crowd. The campus blocks turn over with every school year, and the people moving in need a dentist, a mechanic, and a landlord who answers the phone.",
    "I-270 loops the city, and locals call it the Outerbelt. Plenty of people treat it as the edge of how far they will look. Dublin and Hilliard sit to the northwest, Westerville and Gahanna to the northeast, Grove City to the south, and Pickerington to the east. The growth keeps pushing north into Delaware County toward Powell and Delaware, and northeast past New Albany. A clinic in Grove City rarely shows on the map for a patient in Powell, however strong the profile.",
    "The weather sets the busy weeks for a lot of trades. Central Ohio winters freeze and thaw, spring rain finds every weak basement wall, and summers run humid. Furnaces, sump pumps, roofs, and gutters all get their rush, and Google decides who shows up in it from what your profile and site looked like before it started.",
  ],

  "search_example": "family dentist Worthington",
  "pack_rows": [("Your practice", "Dentist · 0.7 mi"), ("Another practice", "Dentist · 1.8 mi"), ("Another practice", "Cosmetic dentist · 3.0 mi")],
  "organic_rows": [("Family dentist in Worthington, new patients welcome", "yourpractice.com"), ("Dentists in Worthington", "a directory"), ("Another practice", "anotherpractice.com")],
  "both_intro": "When someone in the Columbus area searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the neighborhood or suburb they are searching from. A business that holds a spot in both, in that place, gets the call.",

  "how_h2": "Built around how Columbus searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Columbus and the suburbs you serve, from Powell down to Grove City. A search from your own office tells you very little about the other side of the Outerbelt. The plan is built on the grid."),
    ("We build a page for each neighborhood and suburb", "Nobody in Bexley searches for an accountant in Columbus. They type Bexley, and someone in Clintonville types Clintonville. Your site and profile are built around the names people actually use."),
    ("We treat each suburb as its own market", "Dublin, Upper Arlington, and Gahanna are their own cities with their own identity, and people there expect a business that knows the place. Each suburb you want gets its own page, its own reviews from customers there, and its own spot on the grid."),
    ("We plan for the growing edges", "New neighborhoods keep filling in up toward Delaware County and out past New Albany. Families there arrive with no list of who to call, and they search the name of the place they just moved to. If you want that work, we build for it before your competitors do."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the suburbs you really cover, photos, and posts. This is what wins the map."),
    ("Neighborhood and suburb pages", "One page for each place you want to win, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone the same on every directory Google compares, including the Ohio and industry ones."),
    ("Review generation", "A follow-up that asks every happy customer at the right moment, so each suburb you serve has recent reviews from its own people."),
    ("Monthly reporting", "Where you rank on the grid, suburb by suburb, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Columbus and nearby suburbs",
  "areas": ["Short North","German Village","Clintonville","Victorian Village","Italian Village","Olde Towne East","Franklinton","Brewery District","University District","Polaris","Upper Arlington","Bexley","Grandview Heights","Worthington","Dublin","Hilliard","Westerville","Gahanna","New Albany","Grove City"],
  "areas_note": "This list is where we start. Your own reach decides the plan, so if your part of town is missing, ask and we will tell you straight whether it is winnable.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte"],

  "faq": [
    ("Do you need to be in Columbus to rank my business here?", "No. What Google weighs is your location, your profile, your reviews, and your site. We run Columbus campaigns remotely and the work is the same."),
    ("Our mailing address says Columbus but we are in a township. What goes on the profile?", "Your real street address, exactly as the post office has it. Your pages then name the area the way locals say it, so people searching for your township or the suburb next door still find you."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some suburbs move sooner than others, and we tell you which yours is before you commit."),
    ("Can one profile cover the whole Outerbelt and beyond?", "No single listing reaches from Delaware to Grove City. You win the area around your address first, then reach further with suburb pages as the profile gets stronger. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("We are in Dublin. Should our pages say Dublin or Columbus?", "Both, each on its own page. People nearby search for Dublin, and people further out search for Columbus. Your profile keeps your real address, and your site gets a page for each name you want to win."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Columbus you can win.",
  "cta_p": "We map where you rank across Columbus and the suburbs you serve, show you which areas are winnable now, and tell you what it takes.",
}

INDIANAPOLIS = {
  "slug": "local-seo-indianapolis",
  "city": "Indianapolis",
  "short": "Indianapolis",
  "region": "Marion County and the counties around it",
  "title": "Local SEO Agency in Indianapolis | LocalScaling",
  "meta": "Local SEO for Indianapolis service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Broad Ripple to Greenwood and up through Carmel and Fishers. Starting at $1,500/mo.",
  "eyebrow": "Serving Indianapolis and the cities around it",
  "h1": "Local SEO agency in Indianapolis",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Indianapolis neighborhoods and suburbs their customers search from. One city name covers nearly a whole county here, so the names people type are often much smaller than the one on their mail.",

  "why_eyebrow": "Why Indianapolis is different",
  "why_h2": "One city name stretched across a county",
  "why_paragraphs": [
    "Indianapolis merged with most of Marion County in 1970, under a plan called Unigov. Since then the word Indianapolis has covered old neighborhoods, former towns, and miles of subdivisions. Plenty of people with an Indianapolis address will tell you they live in Nora, Castleton, or Irvington, and that is what they type.",
    ("pull", "The mail says Indianapolis. The search says Nora."),
    "A few places inside the county kept their own government: Lawrence, Beech Grove, Southport, and Speedway. Speedway is a separate town with Indianapolis on every side. People there use those names, and a page that only says Indianapolis gives them little reason to think you work there.",
    "Past the county line, the suburbs run in every direction. Carmel, Fishers, Noblesville, and Westfield sit in Hamilton County to the north, and Geist wraps around the reservoir on the northeast side. Zionsville is to the northwest, Brownsburg and Avon to the west, and Greenwood to the south. I-465 loops the city, and a lot of people think of a service call as inside the loop or outside it. A vet in Greenwood rarely shows on the map for a pet owner in Westfield, however strong the profile.",
  ],

  "search_example": "veterinarian Broad Ripple",
  "pack_rows": [("Your clinic", "Veterinarian · 0.6 mi"), ("Another clinic", "Animal hospital · 1.7 mi"), ("Another clinic", "Veterinarian · 2.9 mi")],
  "organic_rows": [("Veterinarian in Broad Ripple, new clients welcome", "yourclinic.com"), ("Vets in Broad Ripple", "a directory"), ("Another clinic", "anotherclinic.com")],
  "both_intro": "When someone around Indianapolis searches for what you do, Google shows the map first and the regular results under it, and both shift with the part of town they are searching from. A business that holds a spot in both, for that part of town, gets the call.",

  "how_h2": "Built around how Indianapolis searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Marion County and the suburbs you serve, from Westfield down to Greenwood. A search from your own desk says very little about the far side of I-465. The grid decides the plan."),
    ("We build a page for each place people name", "A homeowner in Irvington looking for a painter types Irvington, and someone in Meridian-Kessler types Meridian-Kessler. A page that only says Indianapolis misses both of them. Your site and profile use the names locals use."),
    ("We sort out the address question", "Many businesses here have an Indianapolis address and serve people who call the area something else. Your profile keeps your real address, exactly as the post office has it. Your pages name Lawrence, Speedway, Beech Grove, and the rest the way people there say them."),
    ("We treat Hamilton County as its own market", "Carmel, Fishers, Noblesville, and Westfield are separate cities, and people there tend to look close to home first. If you want that work, each one gets its own page, its own reviews from customers there, and its own spot on the grid."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, the services people look for, a service area that matches where you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and city pages", "A page for each part of town and each suburb you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Indiana and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from day one, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Indianapolis and nearby cities",
  "areas": ["Broad Ripple","Fountain Square","Irvington","Meridian-Kessler","Butler-Tarkington","Mass Ave","Garfield Park","Nora","Castleton","Geist","Lawrence","Speedway","Beech Grove","Southport","Carmel","Fishers","Noblesville","Westfield","Zionsville","Greenwood"],
  "areas_note": "We start with these. Don't see your part of town? Ask, and we will tell you honestly whether it makes sense for your business.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus"],

  "faq": [
    ("You are not based in Indianapolis. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we sit. We run the work remotely and report to you each month."),
    ("We are in Lawrence, but our customers are all over the county. What should our pages say?", "Say Lawrence on one page and each other area you serve on its own page. Your profile keeps your real address. Distance still counts on the map, so the nearby areas tend to come first."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some areas take longer than a quieter part of town, and we tell you what to expect before you commit."),
    ("Can one profile cover Marion County and the suburbs?", "One profile will not reach from Noblesville to Greenwood on the map. You win around your address first, and pages for each area reach further as the profile gets stronger. A second listing needs a real staffed office. A virtual office or a mailbox can get the profile suspended."),
    ("Can a small shop compete with national brands here?", "Often, yes, close to your address. Distance counts on the map, and a national brand cannot sit in every neighborhood. Your pages and your reviews from local customers can cover the places a national site treats as a line on a list."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Indianapolis you can win.",
  "cta_p": "We map where you rank from Marion County out through the suburbs you serve, point out the areas within reach today, and tell you what the rest would take.",
}

SAN_JOSE = {
  "slug": "local-seo-san-jose",
  "city": "San Jose",
  "short": "San Jose",
  "region": "Santa Clara County and the South Bay",
  "title": "Local SEO Agency in San Jose | LocalScaling",
  "meta": "Local SEO for San Jose service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Willow Glen to Berryessa and out to Campbell and Milpitas. Starting at $1,500/mo.",
  "eyebrow": "Serving San Jose and the South Bay",
  "h1": "Local SEO agency in San Jose",
  "lede": "We get local service businesses into the map pack and the search results under it, in the San Jose neighborhoods and nearby cities their customers search from. The cities of the valley run into each other with no gap between them, and people here still search by the one they live in.",

  "why_eyebrow": "Why San Jose is different",
  "why_h2": "A dozen cities with no space between them",
  "why_paragraphs": [
    "San Jose is the biggest city in the valley, and it shares its edges with Santa Clara, Campbell, Milpitas, Cupertino, and Los Gatos. You can drive from one into the next without seeing a sign. The people who live there know exactly where the line is. A homeowner in Campbell types Campbell, and a family in Cupertino types Cupertino.",
    ("pull", "On a map the valley looks like one long city. In the search box it is a list of names."),
    "Inside San Jose the neighborhoods carry their own names too. Willow Glen and the Rose Garden sit west of downtown, Berryessa and Alum Rock are on the east side, and Evergreen and Almaden Valley climb toward the hills. The city is wide, and traffic on 101, 280, and 87 makes a short trip on the map feel long, so most people pick someone close. A physical therapist in Evergreen rarely shows on the map for a patient in North San Jose, however strong the profile.",
    "A lot of households here speak a language other than English at home, and plenty of people search in Spanish, Vietnamese, Chinese, or Tagalog. A business that can serve them in their language should say so where they look first.",
  ],

  "search_example": "CPA Willow Glen",
  "pack_rows": [("Your firm", "Certified public accountant · 0.5 mi"), ("Another firm", "Tax preparation service · 1.6 mi"), ("Another firm", "Accountant · 2.7 mi")],
  "organic_rows": [("CPA and tax help in Willow Glen", "yourfirm.com"), ("Accountants in Willow Glen", "a directory"), ("Another firm", "anotherfirm.com")],
  "both_intro": "When someone in San Jose or a nearby city searches for what you do, Google shows the map first and the regular results under it, and both are drawn around the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how San Jose searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across San Jose and the cities you serve, from Milpitas down to Almaden Valley. A search from your own office says very little about the other side of 101. The plan starts from the grid."),
    ("We build a page for each neighborhood and city", "Nobody in Willow Glen searches for an accountant in the South Bay. They type Willow Glen, and someone in Berryessa types Berryessa. Your site and profile are built around the names people actually use."),
    ("We treat each neighboring city as its own market", "Santa Clara, Campbell, Milpitas, and Los Gatos have their own city halls and their own identity, even where the streets run straight through. Each one you want gets its own page, its own reviews from customers there, and its own spot on the grid."),
    ("We write for the languages your customers use", "If your team serves people in Spanish, Vietnamese, Chinese, or Tagalog, we say so on your profile and your pages, so people searching in that language know they can call. We only add a language someone on your team really speaks."),
  ],

  "included": [
    ("Google Business Profile", "The right categories, the services people search for, a service area drawn around the places you really cover, photos, and posts. This is what wins the map."),
    ("Neighborhood and city pages", "One page for each place you want to win, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "Your name, address, and phone number the same on every directory Google compares, including the California and trade ones."),
    ("Review generation", "A follow-up that asks each happy customer at the right moment, so every area you serve has recent reviews from its own people."),
    ("Monthly reporting", "Where you rank on the grid, area by area, how that moved, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for every area and every service. Every client gets one."),
  ],

  "areas_h2": "Areas we work across San Jose and nearby cities",
  "areas": ["Downtown San Jose","Willow Glen","Rose Garden","Japantown","Naglee Park","Almaden Valley","Cambrian","Blossom Valley","Evergreen","Silver Creek","Berryessa","Alum Rock","North San Jose","West San Jose","Santa Clara","Campbell","Milpitas","Los Gatos","Sunnyvale","Morgan Hill"],
  "areas_note": "These are where we usually start. If your part of the valley is missing, ask and we will tell you plainly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis"],

  "faq": [
    ("Do you need to be in San Jose to rank my business here?", "No. Google weighs your location, your profile, your reviews, and your site, and none of those depend on where we work from. We run San Jose campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of the valley move faster than others, and we tell you which before you commit."),
    ("Can one profile cover San Jose and the whole valley?", "No single listing reaches from Milpitas to Morgan Hill. You win the area around your address first, then reach further with area pages as the profile gets stronger. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("We are in Campbell. Should our pages say Campbell or San Jose?", "Both, each on its own page. People nearby search for Campbell, and people further out search for San Jose. Your profile keeps your real address, and your site gets a page for each name you want to win."),
    ("Should we have pages in Spanish or Vietnamese?", "Only if someone on your team can serve customers in that language. If they can, a page in that language reaches the people who search in it, and your profile can tell them they are welcome to call."),
    ("What does it cost?", "Campaigns start at $1,500 a month, flat, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of San Jose you can win.",
  "cta_p": "We map where you rank across San Jose and the cities around it, show you which areas are winnable now, and tell you what it takes.",
}

SEATTLE = {
  "slug": "local-seo-seattle",
  "city": "Seattle",
  "short": "Seattle",
  "region": "King County and the Puget Sound area",
  "title": "Local SEO Agency in Seattle | LocalScaling",
  "meta": "Local SEO for Seattle service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Ballard to West Seattle and across the lake to Bellevue and Kirkland. Starting at $1,500/mo.",
  "eyebrow": "Serving Seattle and the Eastside",
  "h1": "Local SEO agency in Seattle",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Seattle neighborhoods and nearby cities their customers search from. Water and hills cut this city into pieces, and people here pick someone on their own side of the bridge.",

  "why_eyebrow": "Why Seattle is different",
  "why_h2": "A city split up by water",
  "why_paragraphs": [
    "Seattle sits between Puget Sound and Lake Washington, and the Ship Canal cuts across the city from Ballard to Lake Union. A trip from Ballard to Beacon Hill can mean a bridge, a hill, and a lot of traffic. People know that, so they look for someone close and on the same side of the water.",
    ("pull", "Two miles on the map can be a long drive here. People search like they know it."),
    "The neighborhoods carry their own names and their own loyalty. Someone in Fremont types Fremont, and a family in West Seattle types West Seattle. A page that only says Seattle gives either of them little reason to think you work on their street.",
    "Across Lake Washington, the Eastside is its own market. Bellevue, Redmond, and Kirkland have their own downtowns, and getting across the lake means one of a few busy bridges. A business in Ballard rarely shows on the map for a homeowner in Bellevue, however strong the profile. South of the city, Renton and Burien work the same way.",
  ],

  "search_example": "physical therapy Ballard",
  "pack_rows": [("Your clinic", "Physical therapy clinic · 0.6 mi"), ("Another clinic", "Physical therapist · 1.5 mi"), ("Another clinic", "Physical therapy clinic · 2.8 mi")],
  "organic_rows": [("Physical therapy in Ballard, evening visits", "yourclinic.com"), ("Physical therapists in Ballard", "a directory"), ("Another clinic", "anotherclinic.com")],
  "both_intro": "When someone in Seattle searches for what you do, Google shows the map first and the regular results under it, and both change with the neighborhood they are searching from. A business that holds a spot in both, for that neighborhood, gets the call.",

  "how_h2": "Built around how Seattle searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Seattle and the cities you serve, from Shoreline down to Renton. A search from your own office says very little about the far side of the Ship Canal. The plan comes from the grid."),
    ("We build a page for each neighborhood people name", "A homeowner on Queen Anne looking for an electrician types Queen Anne, and someone in Columbia City types Columbia City. Your site and profile use the names people here actually say."),
    ("We plan around the water", "Bridges and hills decide how far your customers will look. We start with the neighborhoods on your side of the water and reach across once those are won, so the effort goes where the calls are."),
    ("We treat the Eastside as its own market", "Bellevue, Redmond, Kirkland, and Issaquah have their own centers, and people there tend to look close to home. If you want that work, each city gets its own page, its own reviews from customers there, and its own spot on the grid."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, the services people look for, a service area drawn around where you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and city pages", "A page for each neighborhood and nearby city you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Washington and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, neighborhood by neighborhood, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Seattle and nearby cities",
  "areas": ["Ballard","Fremont","Capitol Hill","Queen Anne","Wallingford","Green Lake","Greenwood","Magnolia","University District","Northgate","West Seattle","Beacon Hill","Columbia City","Georgetown","Bellevue","Redmond","Kirkland","Issaquah","Renton","Shoreline"],
  "areas_note": "These are a starting point. If your neighborhood or city is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose"],

  "faq": [
    ("You are not in Seattle. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we work. We run Seattle campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some neighborhoods move faster than others, and we tell you which before you commit."),
    ("We are in Bellevue. Can we show up for customers in Seattle?", "In the results under the map, yes, with good pages for the Seattle neighborhoods you serve. On the map, distance counts, and the lake adds to it, so the Eastside comes first. A second listing in Seattle needs a real staffed office."),
    ("Can one profile cover the whole metro?", "No single listing reaches from Shoreline to Renton and over to Issaquah. You win the area around your address first, then reach further with neighborhood and city pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("Every address here says Seattle. Do neighborhood pages still help?", "Yes. Many people search with the neighborhood name when they want someone close. Your profile keeps your real address, and your pages name the neighborhoods the way locals say them."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Seattle you can win.",
  "cta_p": "We map where you rank across Seattle and the cities around it, show you which neighborhoods are within reach now, and tell you what the rest would take.",
}

DENVER = {
  "slug": "local-seo-denver",
  "city": "Denver",
  "short": "Denver",
  "region": "the Denver metro and the Front Range",
  "title": "Local SEO Agency in Denver | LocalScaling",
  "meta": "Local SEO for Denver service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Highland to Washington Park and out to Aurora, Lakewood, and Highlands Ranch. Starting at $1,500/mo.",
  "eyebrow": "Serving Denver and the metro",
  "h1": "Local SEO agency in Denver",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Denver neighborhoods and suburbs their customers search from. The metro keeps spreading north, south, and east along the highways, and people here look for someone close to home.",

  "why_eyebrow": "Why Denver is different",
  "why_h2": "One city ringed by a dozen suburbs",
  "why_paragraphs": [
    "Denver is a city and a county at once, and the suburbs around it sit in several other counties. Aurora to the east is a big city of its own. Lakewood and Arvada run west toward the foothills, Westminster and Thornton spread north, and Littleton, Centennial, and Highlands Ranch fill in the south side.",
    ("pull", "On the map it reads as one metro. In the search box it is a list of town names."),
    "Inside the city, the neighborhoods carry their own names. Someone in Highland types Highland, and a family near Washington Park types Wash Park. A page that only says Denver gives either of them little reason to think you work on their street.",
    "Distance matters more than it looks. Traffic on I-25, I-70, and C-470 makes a short trip on the map feel long, so most people pick someone on their side of town. A law office in Cherry Creek rarely shows on the map for a client in Arvada, however strong the profile.",
  ],

  "search_example": "estate planning attorney Cherry Creek",
  "pack_rows": [("Your firm", "Estate planning attorney · 0.4 mi"), ("Another firm", "Attorney · 1.7 mi"), ("Another firm", "Estate planning attorney · 2.9 mi")],
  "organic_rows": [("Wills and trusts in Cherry Creek", "yourfirm.com"), ("Estate planning lawyers in Denver", "a directory"), ("Another firm", "anotherfirm.com")],
  "both_intro": "When someone in Denver or a nearby suburb searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how Denver searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Denver and the suburbs you serve, from Thornton down to Highlands Ranch. A search from your own office says very little about the other side of I-25. The plan comes from the grid."),
    ("We build a page for each neighborhood people name", "A homeowner in Park Hill looking for a landscaper types Park Hill, and someone in Sloan's Lake types Sloan's Lake. Your site and profile use the names people here actually say."),
    ("We treat each suburb as its own market", "Aurora, Lakewood, Arvada, and Littleton have their own downtowns and their own identity. Each one you want gets its own page, its own reviews from customers there, and its own spot on the grid."),
    ("We plan around the highways", "I-25, I-70, and C-470 decide how far your customers will look. We start with the areas closest to you and reach further once those are won, so the effort goes where the calls are."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, the services people look for, a service area drawn around where you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and suburb pages", "A page for each neighborhood and suburb you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Colorado and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Denver and nearby suburbs",
  "areas": ["LoDo","RiNo","Capitol Hill","Highland","Cherry Creek","Washington Park","Baker","Park Hill","Central Park","Sloan's Lake","Berkeley","University Park","Lowry","Green Valley Ranch","Aurora","Lakewood","Arvada","Westminster","Littleton","Highlands Ranch"],
  "areas_note": "These are a starting point. If your neighborhood or suburb is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle"],

  "faq": [
    ("You are not in Denver. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we work. We run Denver campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some neighborhoods and suburbs move faster than others, and we tell you which before you commit."),
    ("We are in Lakewood. Should our pages say Lakewood or Denver?", "Both, each on its own page. People nearby search for Lakewood, and people further out search for Denver. Your profile keeps your real address, and your site gets a page for each name you want to win."),
    ("Can one profile cover the whole metro?", "No single listing reaches from Thornton to Highlands Ranch and out to Aurora. You win the area around your address first, then reach further with neighborhood and suburb pages as the profile gets stronger. A second listing needs a real staffed office, and a virtual office or a mailbox can get the whole profile suspended."),
    ("How many reviews do we need?", "There is no set number. In each area you need more recent reviews than the businesses showing above you, from people who live there, and a steady flow does more than a burst."),
    ("We also work in Boulder and the mountain towns. Can you help there?", "Yes, with pages for each town you really serve. On the map, distance from your address still counts, so the areas closest to you come first and the far ones lean on your pages and reviews."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Denver you can win.",
  "cta_p": "We map where you rank across Denver and the suburbs around it, show you which areas are within reach now, and tell you what the rest would take.",
}

NASHVILLE = {
  "slug": "local-seo-nashville",
  "city": "Nashville",
  "short": "Nashville",
  "region": "Davidson County and Middle Tennessee",
  "title": "Local SEO Agency in Nashville | LocalScaling",
  "meta": "Local SEO for Nashville service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from East Nashville to Green Hills and out to Franklin, Hendersonville, and Murfreesboro. Starting at $1,500/mo.",
  "eyebrow": "Serving Nashville and Middle Tennessee",
  "h1": "Local SEO agency in Nashville",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Nashville neighborhoods and nearby cities their customers search from. The city keeps growing in every direction, and people here look for someone on their side of the river and close to home.",

  "why_eyebrow": "Why Nashville is different",
  "why_h2": "One metro government, many places people name",
  "why_paragraphs": [
    "Nashville and Davidson County share one metro government, so places like Antioch, Bellevue, Donelson, and Madison are part of the city even though people name them on their own. A Nashville address can sit a long drive from downtown, and customers know it.",
    ("pull", "Every address says Nashville. People still search by the name of their part of town."),
    "The Cumberland River runs between downtown and East Nashville, and the interstates split the rest. I-40, I-24, and I-65 meet near downtown, and a short trip on the map can take a long time at rush hour. Most people pick someone on their side of town.",
    "Past the county line, the suburbs are markets of their own. Franklin and Brentwood are in Williamson County, Hendersonville is up in Sumner County, and Murfreesboro and Smyrna are down I-24 in Rutherford County. A business in Green Hills rarely shows on the map for a homeowner in Hendersonville, however strong the profile.",
  ],

  "search_example": "electrician East Nashville",
  "pack_rows": [("Your company", "Electrician · 0.7 mi"), ("Another company", "Electrician · 1.9 mi"), ("Another company", "Electrical installation service · 3.1 mi")],
  "organic_rows": [("Electrician in East Nashville, panel upgrades and rewiring", "yourcompany.com"), ("Electricians in Nashville", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in Nashville or a nearby city searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how Nashville searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Nashville and the cities you serve, from Hendersonville down to Murfreesboro. A search from your own office says very little about the other side of the river. The plan comes from the grid."),
    ("We build a page for each part of town people name", "A homeowner in Sylvan Park looking for a roofer types Sylvan Park, and someone in Donelson types Donelson. Your site and profile use the names people here actually say."),
    ("We plan around the river and the interstates", "The Cumberland and the three interstates decide how far your customers will look. We start with the areas on your side of town and reach further once those are won, so the effort goes where the calls are."),
    ("We treat each suburb as its own market", "Franklin, Brentwood, Hendersonville, Mt. Juliet, and Murfreesboro have their own downtowns and their own loyalty. Each one you want gets its own page, its own reviews from customers there, and its own spot on the grid."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, the services people look for, a service area drawn around where you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and suburb pages", "A page for each part of town and each nearby city you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Tennessee and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Nashville and nearby cities",
  "areas": ["East Nashville","The Gulch","Germantown","12South","Sylvan Park","The Nations","Green Hills","Hillsboro Village","Inglewood","Donelson","Hermitage","Antioch","Bellevue","Madison","Brentwood","Franklin","Hendersonville","Mt. Juliet","Murfreesboro","Smyrna"],
  "areas_note": "These are a starting point. If your neighborhood or city is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle", "local-seo-denver"],

  "faq": [
    ("You are not in Nashville. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we work. We run Nashville campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of town move faster than others, and we tell you which before you commit."),
    ("Our address says Nashville but we are out in Antioch. What should our pages say?", "Both names, each where it fits. People close by search for Antioch, and people further out search for Nashville. Your profile keeps your real address, and your site gets a page for each place you want to win."),
    ("We are in Franklin. Can we show up for customers in Nashville?", "In the results under the map, yes, with good pages for the Nashville neighborhoods you serve. On the map, distance counts, so Williamson County comes first. A second listing in Nashville needs a real staffed office."),
    ("Why do we show on the map in one part of town and not another?", "The map changes with where the searcher is standing, and the business closest to them with a strong profile usually wins. That is why we check your rank from a grid of points and plan area by area."),
    ("Can one profile cover the whole metro?", "No single listing reaches from Hendersonville to Murfreesboro and out to Bellevue. You win the area around your address first, then reach further with neighborhood and suburb pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("Does all the tourist traffic matter for a service business?", "Very little. Visitors search for food and music. The people who need a roofer, a dentist, or an accountant live here, and the plan is built around where they live."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Nashville you can win.",
  "cta_p": "We map where you rank across Nashville and the cities around it, show you which areas are within reach now, and tell you what the rest would take.",
}

LAS_VEGAS = {
  "slug": "local-seo-las-vegas",
  "city": "Las Vegas",
  "short": "Vegas",
  "region": "the Las Vegas Valley",
  "title": "Local SEO Agency in Las Vegas | LocalScaling",
  "meta": "Local SEO for Las Vegas service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Summerlin to Mountain's Edge and out to Henderson, North Las Vegas, and Boulder City. Starting at $1,500/mo.",
  "eyebrow": "Serving Las Vegas and the valley",
  "h1": "Local SEO agency in Las Vegas",
  "lede": "We get local service businesses into the map pack and the search results under it, in the parts of the valley their customers search from. The valley keeps filling in toward the mountains on every side, and people here look for someone close to home.",

  "why_eyebrow": "Why Las Vegas is different",
  "why_h2": "One address on the envelope, several cities on the map",
  "why_paragraphs": [
    "Much of what people call Las Vegas sits outside the city limits. Paradise, Spring Valley, Enterprise, and Sunrise Manor are unincorporated parts of Clark County, and they still use Las Vegas mailing addresses. Most of the Strip is in Paradise. Henderson, North Las Vegas, and Boulder City are cities of their own.",
    ("pull", "Every envelope says Las Vegas. People still search by the name of their part of the valley."),
    "The master planned communities carry their own names, and people use them. A family in Summerlin types Summerlin, and someone in Mountain's Edge types Mountain's Edge. A page that only says Las Vegas gives either of them little reason to think you work on their street.",
    "The freeways split the valley. I-15 runs north and south past the Strip, US 95 cuts across toward Henderson and the northwest, and the 215 loops around the south and west sides. A short trip on the map can feel long at rush hour, so most people pick someone on their side of the valley.",
  ],

  "search_example": "dentist Green Valley",
  "pack_rows": [("Your practice", "Dentist · 0.6 mi"), ("Another practice", "Dentist · 1.8 mi"), ("Another practice", "Cosmetic dentist · 2.7 mi")],
  "organic_rows": [("Family dentist in Green Valley, Henderson", "yourpractice.com"), ("Dentists in Henderson", "a directory"), ("Another practice", "anotherpractice.com")],
  "both_intro": "When someone in Las Vegas or a nearby city searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how the valley searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the valley, from Centennial Hills down to Inspirada. A search from your own office says very little about the other side of I-15. The plan comes from the grid."),
    ("We build a page for each community people name", "A homeowner in Mountain's Edge looking for AC repair types Mountain's Edge, and someone in The Lakes types The Lakes. Your site and profile use the names people here actually say."),
    ("We treat Henderson and North Las Vegas as their own markets", "They are separate cities with their own downtowns and their own loyalty. Each one you want gets its own page, its own reviews from customers there, and its own spot on the grid."),
    ("We plan around the freeways", "I-15, US 95, and the 215 decide how far your customers will look. We start with the areas closest to you and reach further once those are won, so the effort goes where the calls are."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, the services people look for, a service area drawn around where you really go, real photos, and regular posts. This is what wins the map."),
    ("Community and city pages", "A page for each community and nearby city you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Nevada and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across the Las Vegas Valley",
  "areas": ["Downtown","Arts District","Summerlin","Centennial Hills","Skye Canyon","The Lakes","Peccole Ranch","Spring Valley","Enterprise","Mountain's Edge","Southern Highlands","Paradise","Sunrise Manor","Henderson","Green Valley","Anthem","Inspirada","North Las Vegas","Aliante","Boulder City"],
  "areas_note": "These are a starting point. If your community or city is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle", "local-seo-denver", "local-seo-nashville"],

  "faq": [
    ("You are not in Las Vegas. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we work. We run Las Vegas campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of the valley move faster than others, and we tell you which before you commit."),
    ("Our address says Las Vegas but we are in Spring Valley. What should our pages say?", "Both names, each where it fits. People close by search for Spring Valley, and people further out search for Las Vegas. Your profile keeps your real address, and your site gets a page for each place you want to win."),
    ("We are in Henderson. Can we show up for customers in Summerlin?", "In the results under the map, yes, with good pages for the Summerlin communities you serve. On the map, distance counts, so Henderson and the areas near you come first. A second listing across the valley needs a real staffed office."),
    ("Do we need to reach tourists?", "For most service businesses, no. Visitors search for shows and restaurants. The people who need AC repair, a dentist, or a family lawyer live here, and the plan is built around where they live."),
    ("Can one profile cover the whole valley?", "No single listing reaches from Aliante to Inspirada and out to Summerlin. You win the area around your address first, then reach further with community and city pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of the valley you can win.",
  "cta_p": "We map where you rank across Las Vegas and the cities around it, show you which areas are within reach now, and tell you what the rest would take.",
}

ATLANTA = {
  "slug": "local-seo-atlanta",
  "city": "Atlanta",
  "short": "Atlanta",
  "region": "metro Atlanta",
  "title": "Local SEO Agency in Atlanta | LocalScaling",
  "meta": "Local SEO for Atlanta service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Buckhead to Grant Park and out to Decatur, Marietta, Sandy Springs, and Alpharetta. Starting at $1,500/mo.",
  "eyebrow": "Serving Atlanta and the metro",
  "h1": "Local SEO agency in Atlanta",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Atlanta neighborhoods and nearby cities their customers search from. People here sort the metro by inside or outside the Perimeter, then by the name of their part of town.",

  "why_eyebrow": "Why Atlanta is different",
  "why_h2": "Inside the Perimeter, outside it, and the names in between",
  "why_paragraphs": [
    "I-285 loops around the city, and locals call it the Perimeter. People say ITP and OTP, inside and outside it, and they mean it. A customer in Virginia-Highland and a customer in Alpharetta both say they live in Atlanta, and they rarely look for the same business.",
    ("pull", "Many addresses say Atlanta. The people behind them search for Brookhaven, Dunwoody, or Sandy Springs."),
    "Inside the city, people name their neighborhood. Someone in Kirkwood types Kirkwood, and someone in Buckhead types Buckhead. Just past the city line, places like Sandy Springs, Brookhaven, and Dunwoody are cities of their own, and many of their mailing addresses still say Atlanta.",
    "The highways decide how far people will look. I-75 and I-85 merge into the Downtown Connector through the middle of the city, and GA 400 runs north toward Sandy Springs, Roswell, and Alpharetta. A short trip on the map can take a long time at rush hour, so most people pick someone close.",
  ],

  "search_example": "accountant Buckhead",
  "pack_rows": [("Your firm", "Accountant · 0.8 mi"), ("Another firm", "Accountant · 1.7 mi"), ("Another firm", "Tax preparation service · 2.9 mi")],
  "organic_rows": [("CPA firm in Buckhead, tax and bookkeeping", "yourfirm.com"), ("Accountants in Atlanta", "a directory"), ("Another firm", "anotherfirm.com")],
  "both_intro": "When someone in Atlanta or a nearby city searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how Atlanta searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across Atlanta and the cities you serve, from Alpharetta down to East Atlanta. A search from your own office says very little about the other side of the Connector. The plan comes from the grid."),
    ("We build a page for each part of town people name", "A homeowner in Grant Park looking for a roofer types Grant Park, and someone in Smyrna types Smyrna. Your site and profile use the names people here actually say."),
    ("We plan around the Perimeter and the highways", "I-285, the Connector, and GA 400 decide how far your customers will look. We start with the areas on your side of the Perimeter and reach further once those are won, so the effort goes where the calls are."),
    ("We treat each suburb as its own market", "Decatur, Marietta, Sandy Springs, Roswell, and Alpharetta have their own downtowns and their own loyalty. Each one you want gets its own page, its own reviews from customers there, and its own spot on the grid."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, the services people look for, a service area drawn around where you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and city pages", "A page for each part of town and each nearby city you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Georgia and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Atlanta and nearby cities",
  "areas": ["Buckhead","Midtown","Downtown","Old Fourth Ward","Inman Park","Virginia-Highland","Grant Park","East Atlanta","Kirkwood","West Midtown","West End","Brookhaven","Sandy Springs","Dunwoody","Decatur","Smyrna","Marietta","Roswell","Alpharetta","Peachtree Corners"],
  "areas_note": "These are a starting point. If your neighborhood or city is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle", "local-seo-denver", "local-seo-nashville", "local-seo-las-vegas"],

  "faq": [
    ("You are not in Atlanta. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we work. We run Atlanta campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of the metro move faster than others, and we tell you which before you commit."),
    ("Our address says Atlanta but we are in Brookhaven. What should our pages say?", "Both names, each where it fits. People close by search for Brookhaven, and people further out search for Atlanta. Your profile keeps your real address, and your site gets a page for each place you want to win."),
    ("We are OTP in Marietta. Can we show up for customers inside the Perimeter?", "In the results under the map, yes, with good pages for the neighborhoods you serve. On the map, distance counts, so Cobb County comes first. A second listing inside the Perimeter needs a real staffed office."),
    ("Why do we show on the map in Midtown and not in Buckhead?", "The map changes with where the searcher is standing, and the business closest to them with a strong profile usually wins. That is why we check your rank from a grid of points and plan area by area."),
    ("Can one profile cover the whole metro?", "No single listing reaches from Alpharetta to East Atlanta and out to Marietta. You win the area around your address first, then reach further with neighborhood and city pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Atlanta you can win.",
  "cta_p": "We map where you rank across Atlanta and the cities around it, show you which areas are within reach now, and tell you what the rest would take.",
}

MIAMI = {
  "slug": "local-seo-miami",
  "city": "Miami",
  "short": "Miami",
  "region": "Miami-Dade County",
  "title": "Local SEO Agency in Miami | LocalScaling",
  "meta": "Local SEO for Miami service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from Brickell to Little Havana and out to Coral Gables, Doral, Hialeah, and Kendall. Starting at $1,500/mo.",
  "eyebrow": "Serving Miami and Miami-Dade",
  "h1": "Local SEO agency in Miami",
  "lede": "We get local service businesses into the map pack and the search results under it, in the Miami neighborhoods and nearby cities their customers search from. People here search by the name of their part of the county, and many of them search in Spanish.",

  "why_eyebrow": "Why Miami is different",
  "why_h2": "One county, dozens of place names, and two languages",
  "why_paragraphs": [
    "The City of Miami covers a small part of Miami-Dade County. Coral Gables, Doral, Hialeah, Miami Beach, and Homestead are cities of their own. Kendall and Westchester are unincorporated parts of the county with no city government, and their mailing addresses still say Miami.",
    ("pull", "Many envelopes say Miami. The people behind them search for Kendall, Doral, or the Gables."),
    "Spanish is spoken in homes and businesses across the county, and people search in it. A homeowner in Hialeah may type electricista cerca de mi before they ever type electrician. A business that serves customers in Spanish needs pages in Spanish too.",
    "The highways and the bay decide how far people will look. I-95 runs north and south along the east side, the Palmetto Expressway curves through the west, and the Dolphin Expressway runs west from downtown past the airport. Miami Beach sits across the causeways. A short trip on the map can take a long time at rush hour, so most people pick someone close.",
  ],

  "search_example": "AC repair Kendall",
  "pack_rows": [("Your company", "Air conditioning repair service · 0.7 mi"), ("Another company", "HVAC contractor · 1.9 mi"), ("Another company", "Air conditioning contractor · 2.6 mi")],
  "organic_rows": [("AC repair and maintenance in Kendall", "yourcompany.com"), ("AC repair in Miami", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in Miami or a nearby city searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how Miami-Dade searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the county, from Aventura down to Cutler Bay. A search from your own office says very little about the other side of the Palmetto. The plan comes from the grid."),
    ("We build a page for each place people name", "A homeowner in Pinecrest looking for a roofer types Pinecrest, and someone in Wynwood types Wynwood. Your site and profile use the names people here actually say."),
    ("We build Spanish pages when you serve in Spanish", "If your team speaks Spanish with customers, your main services get pages in Spanish too, so a search in Spanish finds you as easily as one in English."),
    ("We treat each city as its own market", "Coral Gables, Doral, Hialeah, and Miami Beach have their own downtowns and their own loyalty. Each one you want gets its own page, its own reviews from customers there, and its own spot on the grid."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, the services people search for, a service area drawn around where you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and city pages", "A page for each neighborhood and nearby city you want, in English and in Spanish where you serve in both. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Florida and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Miami-Dade",
  "areas": ["Brickell","Downtown","Wynwood","Edgewater","Little Havana","Coconut Grove","Little Haiti","Allapattah","Coral Gables","Miami Beach","Doral","Hialeah","Miami Lakes","Westchester","Kendall","Pinecrest","Palmetto Bay","Cutler Bay","Aventura","Homestead"],
  "areas_note": "These are a starting point. If your neighborhood or city is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle", "local-seo-denver", "local-seo-nashville", "local-seo-las-vegas", "local-seo-atlanta"],

  "faq": [
    ("You are not in Miami. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we sit. We run Miami campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of the county move faster than others, and we tell you which before you commit."),
    ("Our address says Miami but we are in Kendall. What should our pages say?", "Both names, each where it fits. People nearby search for Kendall, and people further out search for Miami. Your profile keeps your real address, and your site gets a page for each place you want to win."),
    ("Should our site be in Spanish too?", "If your team serves customers in Spanish, yes. The services you want most get their own Spanish pages, written the way people here say things. If nobody on the team speaks Spanish, leave it out so no one calls expecting it."),
    ("We are in Doral. Can we show up for customers in Miami Beach?", "In the results under the map, yes, with good pages for the places you serve across the causeways. On the map, distance counts, so Doral and the areas near you come first. A second listing on the beach needs a real staffed office."),
    ("Can one profile cover the whole county?", "No single listing reaches from Aventura to Homestead and out to Miami Beach. You win the area around your address first, then reach further with neighborhood and city pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Miami-Dade you can win.",
  "cta_p": "We map where you rank across Miami and the cities around it, show you which areas are within reach now, and tell you what the rest would take.",
}

TAMPA = {
  "slug": "local-seo-tampa",
  "city": "Tampa",
  "short": "Tampa",
  "region": "Hillsborough County",
  "title": "Local SEO Agency in Tampa | LocalScaling",
  "meta": "Local SEO for Tampa service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from South Tampa to Seminole Heights and out to Brandon, Riverview, Carrollwood, and Wesley Chapel. Starting at $1,500/mo.",
  "eyebrow": "Serving Tampa and Hillsborough County",
  "h1": "Local SEO agency in Tampa",
  "lede": "We get local service businesses into the map pack and the search results under it, in the parts of Tampa and Hillsborough County where their customers live. People here say Tampa Bay when they talk about the region. When they need someone at the house, they search much closer to home.",

  "why_eyebrow": "Why Tampa is different",
  "why_h2": "Tampa Bay is one region and several separate markets",
  "why_paragraphs": [
    "Tampa sits on one side of the bay. St. Petersburg and Clearwater sit on the other, in Pinellas County. Three roads cross the water between them: the Gandy Bridge, the Howard Frankland Bridge, and the Courtney Campbell Causeway. A business can call itself a Tampa Bay company and still be a stranger on the map across the bridge.",
    ("pull", "Tampa Bay looks good on the truck. The customer types Brandon, Westchase, or South Tampa."),
    "Hillsborough County has only three cities: Tampa, Temple Terrace, and Plant City. Brandon, Riverview, Carrollwood, Westchase, and Town 'n' Country are communities outside all three. Each has a name people use every day, and that name is what goes in the search bar.",
    "The city itself splits too. South Tampa runs down the peninsula, Seminole Heights sits north of downtown, and New Tampa is far enough out that it borders Wesley Chapel in Pasco County. A tree service that shows up well in Hyde Park can be missing from the map in New Tampa, and both searches happen inside the same city.",
    "Storm season adds its own rush. When a hurricane is in the Gulf, people start looking for tree crews, roofers, and insurance agents, and after it passes they look for help with the cleanup. The businesses that show up that week did the work on their profile and site long before it.",
  ],

  "search_example": "tree service Seminole Heights",
  "pack_rows": [("Your company", "Tree service · 0.8 mi"), ("Another company", "Tree service · 1.5 mi"), ("Another company", "Tree service · 2.7 mi")],
  "organic_rows": [("Tree trimming and removal in Seminole Heights", "yourcompany.com"), ("Tree services in Tampa", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in Tampa or a nearby community searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how Tampa searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the county, from New Tampa down to Riverview. A search from your own office says very little about the other end of the county. The plan comes from the grid."),
    ("We pick your side of the bay", "Hillsborough and Pinellas get planned as two markets. We win the side your office is on first. If you work both, the other side gets its own pages and a longer runway."),
    ("We build a page for each community people name", "A family in Riverview looking for a pediatric dentist types Riverview, and a homeowner on Davis Islands types Davis Islands. Your site and profile use the names people here actually say."),
    ("We get storm pages up before the season", "If your trade gets calls around a hurricane, the pages for that work go live months ahead, so Google has time to find them before anyone needs them."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, each service listed, a service area that matches where your crews or patients really are, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and community pages", "A page for each part of Tampa and each nearby community you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Florida and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Tampa and nearby communities",
  "areas": ["Downtown","Channel District","Ybor City","Hyde Park","South Tampa","Davis Islands","Palma Ceia","Westshore","West Tampa","Tampa Heights","Seminole Heights","New Tampa","Temple Terrace","Carrollwood","Westchase","Town 'n' Country","Brandon","Riverview","Plant City","Wesley Chapel"],
  "areas_note": "These are a starting point. If your neighborhood or community is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle", "local-seo-denver", "local-seo-nashville", "local-seo-las-vegas", "local-seo-atlanta", "local-seo-miami"],

  "faq": [
    ("You are not in Tampa. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we sit. We run Tampa campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of the county move faster than others, and we tell you which before you commit."),
    ("Should our site say Tampa or Tampa Bay?", "Both can appear, and neither does the whole job. People looking for someone nearby type the city or their own community, so those names go on the pages that need to rank. Tampa Bay works fine as a description of the region you cover."),
    ("We are in Tampa. Can we show up for customers in St. Petersburg?", "In the results under the map, yes, with good pages for the places you serve over there. On the map, distance counts, so your side of the bay comes first. A second listing in Pinellas needs a real staffed office."),
    ("We are in Brandon. Do we need a Tampa page?", "Usually, if you work in the city. Your Brandon page comes first, because that is where your profile is strongest. Then we add pages for the parts of Tampa you want, starting with the closest."),
    ("Can one profile cover the whole county?", "No single listing reaches from New Tampa to Riverview and out to Plant City. You win the area around your address first, then reach further with neighborhood and community pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Tampa you can win.",
  "cta_p": "We map where you rank across Tampa and the communities around it, show you which areas are within reach now, and tell you what the rest would take.",
}

ORLANDO = {
  "slug": "local-seo-orlando",
  "city": "Orlando",
  "short": "Orlando",
  "region": "Orange County",
  "title": "Local SEO Agency in Orlando | LocalScaling",
  "meta": "Local SEO for Orlando service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from College Park to Lake Nona and out to Winter Park, Dr. Phillips, Kissimmee, and Lake Mary. Starting at $1,500/mo.",
  "eyebrow": "Serving Orlando and Central Florida",
  "h1": "Local SEO agency in Orlando",
  "lede": "We get local service businesses into the map pack and the search results under it, in the parts of Central Florida where their customers live. Most of those customers live outside the City of Orlando, and they search by the name of their own town or neighborhood.",

  "why_eyebrow": "Why Orlando is different",
  "why_h2": "A small city in the middle of a big metro",
  "why_paragraphs": [
    "The City of Orlando is one piece of a metro that spreads across Orange, Seminole, Osceola, and Lake counties. Winter Park, Kissimmee, Sanford, and Apopka are cities of their own. Dr. Phillips and Pine Hills are unincorporated, and plenty of addresses there still say Orlando.",
    ("pull", "The address says Orlando. The customer types Dr. Phillips, Lake Nona, or Winter Park."),
    "The theme parks and International Drive bring in a huge number of visitors, and most of their searches have nothing to do with a plumber or a dentist. The people who call a local service business live here and search from home. We build for them.",
    "I-4 cuts through the middle, and toll roads carry the rest: the 408 runs east and west across the city, the 417 swings around the east side, and the 429 runs up the west side. People here think in drive time. A company across I-4 at rush hour feels far away, so most people pick someone close.",
    "Spanish is common across Central Florida, and around Kissimmee and the rest of Osceola County you hear it everywhere. A family there may search in Spanish first. If your team serves customers in Spanish, your pages should too.",
  ],

  "search_example": "pest control Lake Nona",
  "pack_rows": [("Your company", "Pest control service · 0.9 mi"), ("Another company", "Pest control service · 1.8 mi"), ("Another company", "Pest control service · 3.0 mi")],
  "organic_rows": [("Pest control and termite treatment in Lake Nona", "yourcompany.com"), ("Pest control in Orlando", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in Orlando or a nearby town searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how Central Florida searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the metro, from Sanford down to Kissimmee. A search from your own office says very little about the far side of I-4. The plan comes from the grid."),
    ("We build a page for each place people name", "A homeowner in Baldwin Park looking for an electrician types Baldwin Park, and a family in Oviedo types Oviedo. Your site and profile use the names people here actually say."),
    ("We plan each county as its own market", "Seminole, Osceola, and the west side of Orange County each have their own towns and their own habits. We win the area around your office first, then add the next county with its own pages and reviews."),
    ("We build Spanish pages when you serve in Spanish", "If your team speaks Spanish with customers, your main services get pages in Spanish too, so a search in Spanish finds you as easily as one in English."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, each service listed, a service area that matches where you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and town pages", "A page for each part of Orlando and each nearby town you want, in English and in Spanish where you serve in both. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Florida and trade ones."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Orlando and nearby towns",
  "areas": ["Downtown Orlando","Thornton Park","Lake Eola Heights","College Park","Audubon Park","Baldwin Park","Mills 50","Delaney Park","MetroWest","Lake Nona","Winter Park","Maitland","Dr. Phillips","Windermere","Winter Garden","Apopka","Altamonte Springs","Lake Mary","Oviedo","Kissimmee"],
  "areas_note": "These are a starting point. If your neighborhood or town is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle", "local-seo-denver", "local-seo-nashville", "local-seo-las-vegas", "local-seo-atlanta", "local-seo-miami", "local-seo-tampa"],

  "faq": [
    ("You are not in Orlando. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we sit. We run Orlando campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of the metro move faster than others, and we tell you which before you commit."),
    ("Our address says Orlando but we are in Dr. Phillips. What should our pages say?", "Both names, each where it fits. People nearby search for Dr. Phillips, and people further out search for Orlando. Your profile keeps your real address, and your site gets a page for each place you want to win."),
    ("Do tourists matter for a business like ours?", "Rarely. Visitors search for places to eat and things to do. Your customers are the people who live here, so the pages, the reviews, and the grid all point at them."),
    ("We are in Kissimmee. Can we show up for customers in Orlando?", "In the results under the map, yes, with good pages for the parts of Orlando you serve. On the map, distance counts, so Kissimmee and the areas near you come first. A second listing up north needs a real staffed office."),
    ("Can one profile cover the whole metro?", "No single listing reaches from Sanford to Kissimmee and out to Winter Garden. You win the area around your address first, then reach further with neighborhood and town pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Orlando you can win.",
  "cta_p": "We map where you rank across Orlando and the towns around it, show you which areas are within reach now, and tell you what the rest would take.",
}

PORTLAND = {
  "slug": "local-seo-portland",
  "city": "Portland",
  "short": "Portland",
  "region": "the Portland metro",
  "title": "Local SEO Agency in Portland, Oregon | LocalScaling",
  "meta": "Local SEO for Portland, Oregon service businesses. We get contractors, clinics, and firms into the Google map pack and the search results under it, from St. Johns to Sellwood and out to Beaverton, Gresham, Lake Oswego, and Vancouver. Starting at $1,500/mo.",
  "eyebrow": "Serving Portland and the metro",
  "h1": "Local SEO agency in Portland",
  "lede": "We get local service businesses into the map pack and the search results under it, in the parts of Portland, Oregon where their customers live. People here know their city by its sections and its neighborhoods, and they search the same way.",

  "why_eyebrow": "Why Portland is different",
  "why_h2": "Six sections, two rivers, and a state line",
  "why_paragraphs": [
    "The Willamette River splits Portland into east and west, and Burnside Street splits it into north and south. Every address carries its section: North, Northeast, Northwest, South, Southeast, or Southwest. Locals use those letters all day. A profile or a page that skips them reads like it came from somewhere else.",
    ("pull", "Ask someone here where they live and you hear Southeast, St. Johns, or Sellwood long before you hear Portland."),
    "The hills west of downtown add another divide. Beaverton, Hillsboro, and Tigard sit past them in Washington County, with their own offices, clinics, and shops. Milwaukie, Oregon City, and most of Lake Oswego are in Clackamas County to the south. Families there rarely need to cross town for a dentist or an accountant.",
    "East of 82nd Avenue the city keeps going for miles, through areas that mostly joined Portland in the 1980s and 1990s, until it meets Gresham. Plenty of campaigns stop at the close-in neighborhoods and forget this side has homes, families, and searches of its own.",
    "Then there is Vancouver, just over the Columbia River and in another state. It shares a metro with Portland, and people cross the bridges every day for work. A search for someone to come to the house still tends to stay on its own side.",
  ],

  "search_example": "house painter Sellwood",
  "pack_rows": [("Your company", "Painter · 0.7 mi"), ("Another company", "Painter · 1.6 mi"), ("Another company", "Painter · 2.5 mi")],
  "organic_rows": [("Interior and exterior painting in Sellwood", "yourcompany.com"), ("House painters in Portland", "a directory"), ("Another company", "anothercompany.com")],
  "both_intro": "When someone in Portland or a nearby city searches for what you do, Google shows the map first and the regular results under it, and both change with the place they are searching from. A business that holds a spot in both, for that place, gets the call.",

  "how_h2": "Built around how Portland searches",
  "how": [
    ("We measure your real reach first", "We check where your profile ranks from a grid of points across the metro, from St. Johns down to Oregon City. A search from your own office says very little about the other side of the river. The plan comes from the grid."),
    ("We build a page for each place people name", "A couple in Montavilla looking for a family lawyer types Montavilla or Southeast Portland, and a homeowner in Tigard types Tigard. Your site and profile use the names people here actually say."),
    ("We plan each side of the hills on its own", "The west side suburbs and the east side neighborhoods are separate markets. We win the side your office is on first, then add the other with its own pages and its own reviews."),
    ("We show your CCB number where Oregon wants it", "Oregon asks contractors to put their Construction Contractors Board number in their advertising, websites included. If you are a contractor, yours goes on every page we build, where a careful homeowner will look for it."),
  ],

  "included": [
    ("Google Business Profile", "Categories that fit your work, each service listed, a service area drawn around the places you really go, real photos, and regular posts. This is what wins the map."),
    ("Neighborhood and city pages", "A page for each part of Portland and each nearby city you want, written for the people who live there. These are what put you in the results under the map."),
    ("Listings that match", "One name, address, and phone number on every directory Google compares, from the national ones to the Oregon and trade ones, with the section letters the same on each."),
    ("Review generation", "A request sent at the right moment after each job or visit, so every area you serve collects recent reviews from people who live there."),
    ("Monthly reporting", "Your rank on the grid, area by area, what changed since last month, and how many people called."),
    ("Your website", "Built for local search from the start, with a page for each service and each place you work. Every client gets one."),
  ],

  "areas_h2": "Areas we work across Portland and nearby cities",
  "areas": ["Pearl District","Northwest District","St. Johns","Kenton","Alberta Arts District","Irvington","Hollywood","Laurelhurst","Hawthorne","Montavilla","Woodstock","Sellwood-Moreland","Lents","Multnomah Village","Hillsdale","Beaverton","Hillsboro","Tigard","Lake Oswego","Gresham"],
  "areas_note": "These are a starting point. If your neighborhood or city is missing, ask and we will tell you honestly whether it is within reach.",
  "more_cities": ["local-seo-los-angeles", "local-seo-houston", "local-seo-phoenix", "local-seo-dallas", "local-seo-san-diego", "local-seo-chicago", "local-seo-san-antonio", "local-seo-austin", "local-seo-jacksonville", "local-seo-fort-worth", "local-seo-charlotte", "local-seo-columbus", "local-seo-indianapolis", "local-seo-san-jose", "local-seo-seattle", "local-seo-denver", "local-seo-nashville", "local-seo-las-vegas", "local-seo-atlanta", "local-seo-miami", "local-seo-tampa", "local-seo-orlando"],

  "faq": [
    ("You are not in Portland. Does that matter?", "No. Google looks at your location, your profile, your reviews, and your site, and none of those depend on where we sit. We run Portland campaigns remotely and report to you every month."),
    ("How long until I see results?", "Usually three to six months to start seeing big results. Some parts of the metro move faster than others, and we tell you which before you commit."),
    ("Should our pages say Southeast Portland or name the neighborhood?", "Both, where people use both. Some searches name the section and some name Woodstock or Lents. One good page can carry the section in its opening lines and the neighborhood in its title, and the grid shows which one brings the calls."),
    ("We are in Portland. Can we show up for customers in Vancouver?", "In the results under the map, yes, with good pages for the work you do there. On the map, distance counts, so your side of the Columbia comes first. A second listing needs a real staffed office in Vancouver. If your trade is licensed, check what Washington asks for before you go after that work."),
    ("We are in Beaverton. Do we need a Portland page?", "Only if you want work in the city. Your Beaverton page comes first, because that is where your profile is strongest. After that we usually add the closest west side areas, then the parts of Portland you ask for."),
    ("Can one profile cover the whole metro?", "No single listing reaches from Hillsboro to Gresham and down to Oregon City. You win the area around your address first, then reach further with neighborhood and city pages as the profile gets stronger. A virtual office or a mailbox can get the whole profile suspended."),
    ("What does it cost?", "Campaigns start at $1,500 a month, with no setup fee. Month to month."),
  ],

  "cta_h": "Find out which parts of Portland you can win.",
  "cta_p": "We map where you rank across Portland and the cities around it, show you which areas are within reach now, and tell you what the rest would take.",
}

PAGES = [LOS_ANGELES, HOUSTON, PHOENIX, DALLAS, SAN_DIEGO, CHICAGO, SAN_ANTONIO, AUSTIN, JACKSONVILLE, FORT_WORTH, CHARLOTTE, COLUMBUS, INDIANAPOLIS, SAN_JOSE, SEATTLE, DENVER, NASHVILLE, LAS_VEGAS, ATLANTA, MIAMI, TAMPA, ORLANDO, PORTLAND]
