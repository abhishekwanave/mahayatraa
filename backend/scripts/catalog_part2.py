"""Curated Maharashtra destinations catalog (Part 2: Religious, Wildlife, Waterfalls, Historical, Cities - 36 entries)."""

DESTINATIONS_PART_2 = [
    # --- RELIGIOUS PLACES (10) ---
    {
        "id": "dest-shirdi",
        "name": "Shirdi Sai Baba Temple",
        "category_id": "cat-religious-places",
        "district": "Ahilyanagar",
        "region": "Western Maharashtra",
        "nearest_hub": "Nashik",
        "approx_hub_distance_km": 90,
        "tagline": "Revered pilgrimage town dedicated to Shri Sai Baba of Shirdi",
        "overview": "Located in Rahata taluka of Ahilyanagar district, Shirdi is one of India's most visited spiritual centres, housing the Samadhi Mandir, Dwarkamai, and Chavadi.",
        "history_summary": "Sacred to followers across faiths since Shri Sai Baba lived here in the late 19th and early 20th centuries until 1918.",
        "cultural_significance": "Managed by the Shri Saibaba Sansthan Trust, offering structured darshan passes, Sai Prasadalaya community meals, and Dixit Wada Museum.",
        "attractions": [
            {"name": "Samadhi Mandir & Gurusthan", "activity_type": "religious_visit", "recommended_hours": 1.5, "description": "Main sanctum housing Sai Baba's marble statue and sacred neem tree."},
            {"name": "Dwarkamai & Chavadi", "activity_type": "religious_visit", "recommended_hours": 1.0, "description": "Historic mosque-residence and ceremonial resting site."},
            {"name": "Lendi Baug & Dixit Wada Museum", "activity_type": "cultural_visit", "recommended_hours": 1.0, "description": "Peaceful gardens and preserved personal artefacts."}
        ],
        "facilities": ["Sansthan Bhakta Niwas", "Sai Prasadalaya", "Cloakrooms & Shoe Counters", "Shirdi Airport & Railhead"],
        "local_info": {
            "nearest_railhead": "Sainagar Shirdi / Kopargaon",
            "nearest_airport": "Shirdi International Airport (Kakadi)",
            "local_transport": "Direct trains, MSRTC buses, and flights connect Shirdi with Mumbai, Pune, and Nashik.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Pre-book online darshan and aarti slots via the official Sansthan portal on weekends and Thursdays."],
        "restrictions": ["Mobile phones and cameras are prohibited inside the Samadhi Mandir complex."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to March",
        "seasonal_guidance": {
            "summer": "Hot daytime queues; opt for early morning or evening darshan.",
            "monsoon": "Pleasant rains across the Rahata plains.",
            "winter": "Comfortable temperatures for temple walks."
        },
        "festivals": ["Ram Navami", "Guru Purnima", "Vijayadashami (Punyatithi)"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "General darshan is free; optional paid priority darshan/aarti passes are issued by Shri Saibaba Sansthan Trust."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["pilgrimage", "sai-baba", "shirdi", "ahilyanagar"]
    },
    {
        "id": "dest-trimbakeshwar",
        "name": "Trimbakeshwar Jyotirlinga Temple",
        "category_id": "cat-religious-places",
        "district": "Nashik",
        "region": "North Maharashtra",
        "nearest_hub": "Nashik",
        "approx_hub_distance_km": 28,
        "tagline": "Sacred Jyotirlinga at the foot of Brahmagiri Hill, origin of the Godavari River",
        "overview": "Situated 28 km west of Nashik at the base of Brahmagiri Mountain, Trimbakeshwar is one of the twelve revered Jyotirlingas of India.",
        "history_summary": "The present black-basalt Hemadpanthi-style stone temple was rebuilt in the mid-18th century by Nanasaheb Peshwa.",
        "cultural_significance": "Uniquely features a three-faced linga representing Brahma, Vishnu, and Mahesh, alongside Kushavarta Kund and the Brahmagiri origin trek.",
        "attractions": [
            {"name": "Trimbakeshwar Jyotirlinga Sanctum", "activity_type": "religious_visit", "recommended_hours": 1.5, "description": "Intricately carved black-stone temple complex and Kushavarta Tirtha."},
            {"name": "Brahmagiri Hill & Godavari Origin", "activity_type": "trekking", "recommended_hours": 2.5, "description": "Stepped sacred hill ascent overlooking misty Sahyadri ridges."}
        ],
        "facilities": ["Temple Darshan Queues", "Parking", "Local Lodges & Eateries", "Cloakrooms"],
        "local_info": {
            "nearest_railhead": "Nashik Road",
            "nearest_airport": "Nashik Airport (Ozar)",
            "local_transport": "Frequent city buses and cabs from Nashik CBS (~45 minutes).",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Visit early morning on weekdays to avoid multi-hour darshan queues.", "Keep belongings safe around monkeys on Brahmagiri steps."],
        "restrictions": ["Strict dress code applies for inner sanctum entry; cameras and phones prohibited inside temple."],
        "best_months": [7, 8, 9, 10, 11, 12, 1, 2],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Warm climbs on Brahmagiri after 9 AM.",
            "monsoon": "Spectacular mist and waterfalls cascading down Brahmagiri cliffs.",
            "winter": "Crisp weather for pilgrimage and hill climbs."
        },
        "festivals": ["Maha Shivaratri", "Shravan Mondays", "Simhastha Kumbh Mela (12-year cycle)"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "General temple darshan is open; optional VIP/special darshan passes managed by the temple trust."
        },
        "source_ids": ["src-maharashtra-tourism", "src-asi-monuments"],
        "tags": ["jyotirlinga", "godavari-origin", "nashik", "pilgrimage"]
    },
    {
        "id": "dest-bhimashankar",
        "name": "Bhimashankar Jyotirlinga Temple",
        "category_id": "cat-religious-places",
        "district": "Pune",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 110,
        "tagline": "Forest-clad Jyotirlinga shrine amidst the Bhimashankar Wildlife Sanctuary",
        "overview": "Nestled in the Sahyadri hills at the source of the Bhima River, Bhimashankar combines one of India's twelve Jyotirlingas with dense evergreen biodiversity.",
        "history_summary": "The Nagara-style stone shrine features 18th-century Maratha additions including Nana Phadnavis's bell tower.",
        "cultural_significance": "Surrounded by sacred groves (Devrai) inside Bhimashankar Wildlife Sanctuary, habitat of the Maharashtra State Animal—the Indian Giant Squirrel (Shekru).",
        "attractions": [
            {"name": "Bhimashankar Jyotirlinga Mandir", "activity_type": "religious_visit", "recommended_hours": 1.5, "description": "Carved black-stone shrine set in misty forest hills."},
            {"name": "Gupt Bhimashankar & Hanuman Lake", "activity_type": "nature_walk", "recommended_hours": 1.5, "description": "Forested trail showcasing origin streams and wildlife habitat."}
        ],
        "facilities": ["Temple Parking", "Sanctuary Rest Houses", "Local Vegetarian Eateries"],
        "local_info": {
            "nearest_railhead": "Karjat (trek route) / Pune Junction (road route)",
            "nearest_airport": "Pune International Airport",
            "local_transport": "MSRTC buses operate from Pune (Shivajinagar) via Manchar; trekkers ascend from Khandas near Karjat.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Look quietly into high tree canopies along Gupt Bhimashankar trail for sightings of the Shekru (Malabar Giant Squirrel)."],
        "restrictions": ["Plastic-free wildlife sanctuary zone; avoid loud noise inside the forest."],
        "best_months": [7, 8, 9, 10, 11, 12, 1, 2],
        "peak_season": "August to February",
        "seasonal_guidance": {
            "summer": "Shaded forest keeps mornings mild.",
            "monsoon": "Dense fog and heavy rains; watch for slippery forest paths.",
            "winter": "Clear cool trails ideal for temple and sanctuary walks."
        },
        "festivals": ["Maha Shivaratri", "Shravan Month"],
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Temple darshan is open; Maharashtra Forest Department sanctuary entry toll applies at the forest checkpost."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mahaforest-sanctuaries"],
        "tags": ["jyotirlinga", "shekru", "wildlife-sanctuary", "pune"]
    },
    {
        "id": "dest-grishneshwar",
        "name": "Grishneshwar Jyotirlinga Temple",
        "category_id": "cat-religious-places",
        "district": "Chhatrapati Sambhajinagar",
        "region": "Marathwada",
        "nearest_hub": "Chhatrapati Sambhajinagar",
        "approx_hub_distance_km": 30,
        "tagline": "Twelfth Jyotirlinga shrine adjacent to Ellora Caves rebuilt by Ahilyabai Holkar",
        "overview": "Located in Verul village barely a kilometre from Ellora Caves, Grishneshwar (Ghrishneshwar) is the twelfth Jyotirlinga of Lord Shiva.",
        "history_summary": "Destroyed in medieval conflicts and reconstructed in red basalt in the 18th century by Queen Ahilyabai Holkar of Indore.",
        "cultural_significance": "Admired for Maratha-style shikhara brickwork, carved Dashavatara stone panels, and spiritual continuity beside Ellora.",
        "attractions": [
            {"name": "Grishneshwar Main Temple", "activity_type": "religious_visit", "recommended_hours": 1.0, "description": "Red-stone temple complex with carved pillars and Nandi mandapa."},
            {"name": "Verul Village & Shivalaya Tirtha", "activity_type": "cultural_visit", "recommended_hours": 0.5, "description": "Sacred stepped tank near the temple courtyard."}
        ],
        "facilities": ["Parking", "Shoe & Locker Counters", "Eateries near Ellora"],
        "local_info": {
            "nearest_railhead": "Chhatrapati Sambhajinagar",
            "nearest_airport": "Chhatrapati Sambhajinagar Airport",
            "local_transport": "Walking/auto distance from Ellora Caves entrance.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Visit right before or after Ellora Caves; remember Ellora is closed Tuesdays while Grishneshwar stays open daily."],
        "restrictions": ["Traditional attire rules apply for men entering the inner garbhagriha."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to March",
        "seasonal_guidance": {
            "summer": "Warm afternoon stone floors; wear socks or visit early.",
            "monsoon": "Pleasant rains around Verul hills.",
            "winter": "Ideal sightseeing weather."
        },
        "festivals": ["Maha Shivaratri"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open temple entry; shoe-stand and parking carry nominal local fees."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["jyotirlinga", "verul", "ahilyabai-holkar", "ellora"]
    },
    {
        "id": "dest-parli-vaijnath",
        "name": "Parli Vaijnath Jyotirlinga Temple",
        "category_id": "cat-religious-places",
        "district": "Beed",
        "region": "Marathwada",
        "nearest_hub": "Chhatrapati Sambhajinagar",
        "approx_hub_distance_km": 195,
        "tagline": "Elevated stone Jyotirlinga shrine in Beed district rebuilt by Ahilyabai Holkar",
        "overview": "Perched on a gentle hillock in Parli Vaijnath (Beed district), this revered Jyotirlinga shrine is uniquely associated with medicinal herbs in local tradition.",
        "history_summary": "Renovated in the 18th century by Punyashlok Ahilyabai Holkar with sturdy stone fortifications and a grand eastern staircase.",
        "cultural_significance": "Unusual among Jyotirlingas because devotees are traditionally permitted to touch the linga during scheduled darshan periods.",
        "attractions": [
            {"name": "Vaijnath Jyotirlinga Temple Complex", "activity_type": "religious_visit", "recommended_hours": 1.25, "description": "Fortified hilltop stone shrine accessed via broad steps."},
            {"name": "Ambajogai Yogeshwari Temple (Regional Circuit)", "activity_type": "religious_visit", "recommended_hours": 1.0, "description": "Historic Shakti shrine ~25 km away in Beed district."}
        ],
        "facilities": ["Bhakta Niwas", "Parking", "Temple Market"],
        "local_info": {
            "nearest_railhead": "Parli Vaijnath",
            "nearest_airport": "Nanded / Chhatrapati Sambhajinagar / Latur",
            "local_transport": "Direct railhead at Parli Vaijnath connects Hyderabad, Pune, and Mumbai routes.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Check daily abhisheka and garbhagriha darshan timings at the temple notice board."],
        "restrictions": ["Phones and photography restricted inside the sanctum."],
        "best_months": [10, 11, 12, 1, 2],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Dry Marathwada heat; visit early morning.",
            "monsoon": "Pleasant green hills around Parli.",
            "winter": "Comfortable pilgrimage weather."
        },
        "festivals": ["Maha Shivaratri", "Vaikuntha Chaturdashi"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open temple darshan; check trust counter for optional special puja receipts."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["jyotirlinga", "marathwada", "beed", "pilgrimage"]
    },
    {
        "id": "dest-aundha-nagnath",
        "name": "Aundha Nagnath Jyotirlinga Temple",
        "category_id": "cat-religious-places",
        "district": "Hingoli",
        "region": "Marathwada",
        "nearest_hub": "Chhatrapati Sambhajinagar",
        "approx_hub_distance_km": 210,
        "tagline": "Ancient Hemadpanthi-sculpted Jyotirlinga temple linked with Saint Namdev in Hingoli",
        "overview": "Located in Aundha Nagnath (Hingoli district), this richly sculpted shrine is celebrated as the eighth Jyotirlinga and a centre of Warkari bhakti history.",
        "history_summary": "Attributed to the Yadava/Hemadpanthi period (13th century) with exquisite exterior carvings and a later brick superstructure.",
        "cultural_significance": "Famed in Marathi saint literature as the site where the temple miraculously turned for Sant Namdev, with Nandi positioned behind the shrine.",
        "attractions": [
            {"name": "Aundha Nagnath Hemadpanthi Temple", "activity_type": "religious_visit", "recommended_hours": 1.25, "description": "Intricately carved stone plinths, underground sanctum steps, and Sant Namdev shrine."}
        ],
        "facilities": ["Temple Complex Parking", "Local Guesthouses", "Eateries"],
        "local_info": {
            "nearest_railhead": "Hingoli Deccan / Parbhani",
            "nearest_airport": "Nanded Airport",
            "local_transport": "25 km from Hingoli town by MSRTC bus or cab.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Combine Aundha Nagnath with Parli Vaijnath and Grishneshwar on a Marathwada Jyotirlinga circuit."],
        "restrictions": ["Descend carefully down the narrow stone steps into the underground garbhagriha."],
        "best_months": [10, 11, 12, 1, 2],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Hot plains; morning darshan advised.",
            "monsoon": "Lush agrarian countryside.",
            "winter": "Cool pleasant daytime weather."
        },
        "festivals": ["Maha Shivaratri"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open temple entry; local trust manages optional special puja passes."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mahaarch-conservation"],
        "tags": ["jyotirlinga", "hemadpanthi", "hingoli", "sant-namdev"]
    },
    {
        "id": "dest-pandharpur",
        "name": "Pandharpur Vitthal Rukmini Temple",
        "category_id": "cat-religious-places",
        "district": "Solapur",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 210,
        "tagline": "Spiritual capital of Maharashtra's Warkari Bhakti movement on the Chandrabhaga River",
        "overview": "Situated on the banks of the Chandrabhaga (Bhima) River in Solapur district, Pandharpur is Maharashtra's most revered pilgrimage city dedicated to Lord Vitthal and Goddess Rukmini.",
        "history_summary": "Sung by Sant Dnyaneshwar, Sant Tukaram, Sant Namdev, and Sant Eknath for over seven centuries, forming the culmination of the annual Wari foot pilgrimage.",
        "cultural_significance": "Witnesses lakhs of devotees singing abhangs during Ashadi and Kartiki Ekadashi along the river ghats and temple pradakshina.",
        "attractions": [
            {"name": "Shri Vitthal Rukmini Mandir", "activity_type": "religious_visit", "recommended_hours": 1.5, "description": "Historic temple complex at the heart of Pandharpur."},
            {"name": "Chandrabhaga River Ghats & Pundalik Temple", "activity_type": "cultural_visit", "recommended_hours": 1.0, "description": "Scenic riverside steps and shrines along the Bhima river."}
        ],
        "facilities": ["Bhakta Niwas Complexes", "Prasad Counters", "Railway & Bus Terminus"],
        "local_info": {
            "nearest_railhead": "Pandharpur",
            "nearest_airport": "Solapur / Pune",
            "local_transport": "Direct trains and frequent MSRTC buses from Pune and Solapur.",
            "languages": ["Marathi", "Hindi", "Kannada"]
        },
        "travel_tips": ["Check official temple trust portal for online darshan booking, especially around Ekadashi days."],
        "restrictions": ["Massive pilgrim crowds gather during Ashadi (June–July) and Kartiki (Oct–Nov) Ekadashi; plan accommodation far ahead."],
        "best_months": [10, 11, 12, 1, 2],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Dry Solapur heat; visit dawn or evening.",
            "monsoon": "High river water and vibrant Ashadi Wari spirit.",
            "winter": "Comfortable temperatures along the ghats."
        },
        "festivals": ["Ashadi Ekadashi", "Kartiki Ekadashi", "Maghi & Chaitra Ekadashi"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Darshan is free; online time-slot registration is handled via Shri Vitthal Rukmini Mandir Samiti."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["warkari", "vitthal", "solapur", "pilgrimage"]
    },
    {
        "id": "dest-tuljapur",
        "name": "Tuljapur Tulja Bhavani Temple",
        "category_id": "cat-religious-places",
        "district": "Dharashiv",
        "region": "Marathwada",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 290,
        "tagline": "Revered Shakti Peetha and Kuladaivat shrine perched on Bala Ghat hills",
        "overview": "Located in Dharashiv (Osmanabad) district, Tulja Bhavani Temple is one of Maharashtra's major Shakti Peethas and the family deity of Chhatrapati Shivaji Maharaj.",
        "history_summary": "Dating back centuries with Maratha-era additions, the temple stands within a fortified hillside enclosure descending through majestic stone gates.",
        "cultural_significance": "Deeply woven into Maratha ethos—tradition holds Goddess Tulja Bhavani blessed Chhatrapati Shivaji Maharaj with the Bhavani sword.",
        "attractions": [
            {"name": "Tulja Bhavani Temple & Kallol Tirtha", "activity_type": "religious_visit", "recommended_hours": 1.5, "description": "Stepped hillside sanctum, sacred water tanks, and historic stone arches."},
            {"name": "Ghatshil Viewpoint", "activity_type": "scenic_viewpoint", "recommended_hours": 0.5, "description": "Hillside terrace overlooking the Bala Ghat valley."}
        ],
        "facilities": ["Temple Trust Stays", "Parking", "Prasad & Flower Markets"],
        "local_info": {
            "nearest_railhead": "Solapur",
            "nearest_airport": "Kalaburagi / Pune",
            "local_transport": "45 km northeast of Solapur by frequent MSRTC buses and cabs.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Avoid Tuesdays, Fridays, and Navratri peak hours if seeking shorter queues."],
        "restrictions": ["Cameras and bags must be deposited at cloakrooms before entering the sanctum."],
        "best_months": [10, 11, 12, 1, 2],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Very warm afternoons in Marathwada.",
            "monsoon": "Breezy hills.",
            "winter": "Pleasant cool weather for darshan."
        },
        "festivals": ["Sharadiya Navratri", "Chaitra Navratri"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "General darshan is free; optional paid passes managed by the Temple Sansthan."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["shakti-peetha", "tulja-bhavani", "dharashiv", "pilgrimage"]
    },
    {
        "id": "dest-kolhapur-mahalaxmi",
        "name": "Mahalaxmi (Ambabai) Temple, Kolhapur",
        "category_id": "cat-religious-places",
        "district": "Kolhapur",
        "region": "Western Maharashtra",
        "nearest_hub": "Kolhapur",
        "approx_hub_distance_km": 3,
        "tagline": "7th-century Chalukya-era Shakti Peetha famed for black-stone carvings and Kiranotsav",
        "overview": "Standing in the historic heart of Kolhapur, Shri Mahalaxmi (Ambabai) Temple is one of India's most architecturally significant Shakti Peethas.",
        "history_summary": "Originally built in the 7th century under Chalukya rule and expanded by the Shilahara and Yadava dynasties in classic Hemadpanthi black-stone masonry.",
        "cultural_significance": "Celebrated for the bi-annual Kiranotsav phenomenon when rays of the setting sun illuminate the deity inside the sanctum through precisely aligned openings.",
        "attractions": [
            {"name": "Mahalaxmi Temple & Garud Mandap", "activity_type": "religious_visit", "recommended_hours": 1.25, "description": "Carved five-spired stone temple and wooden assembly hall."},
            {"name": "Rankala Lake Promenade (Nearby)", "activity_type": "leisure_visit", "recommended_hours": 1.0, "description": "Popular historic lakeside walkway in Kolhapur."}
        ],
        "facilities": ["City Parking", "Cloakrooms", "Kolhapuri Footwear & Food Markets"],
        "local_info": {
            "nearest_railhead": "Kolhapur (CSMT)",
            "nearest_airport": "Kolhapur Airport",
            "local_transport": "Located in central Kolhapur city; 10 minutes by auto from the railway station.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Follow temple complex heritage etiquette and combine with New Palace Museum and Panhala Fort."],
        "restrictions": ["Photography inside the main sanctum is prohibited."],
        "best_months": [9, 10, 11, 12, 1, 2],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Warm afternoons; visit morning or evening.",
            "monsoon": "Lush surroundings and cool showers.",
            "winter": "Pleasant evenings around Rankala Lake."
        },
        "festivals": ["Kiranotsav (January/November)", "Navratri"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open temple entry managed by Paschim Maharashtra Devasthan Samiti."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mahaarch-conservation"],
        "tags": ["shakti-peetha", "kolhapur", "chalukya", "kiranotsav"]
    },
    {
        "id": "dest-jejuri",
        "name": "Jejuri Khandoba Temple",
        "category_id": "cat-religious-places",
        "district": "Pune",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 48,
        "tagline": "Hilltop Maratha-era fort-temple renowned for golden turmeric traditions",
        "overview": "Sitting atop a low stone hillock southeast of Pune, Jejuri Gad is the foremost shrine of Lord Khandoba (Malhari Martand), beloved kuladaivat across Maharashtra.",
        "history_summary": "Fortified with deepmals (stone lamp pillars), Nagarkhana gates, and expansive stone steps built under Peshwa and Holkar patronage.",
        "cultural_significance": "Famed for vibrant showers of bhandara (turmeric powder) celebrating the temple chant 'Yelkot Yelkot Jai Malhar!'",
        "attractions": [
            {"name": "Jejuri Gad Temple & Deepmal Pillars", "activity_type": "religious_visit", "recommended_hours": 1.25, "description": "Fortified hilltop temple courtyard lined with dozens of stone lamp towers."},
            {"name": "Kadepathar Ancient Temple", "activity_type": "religious_visit", "recommended_hours": 1.0, "description": "Quieter hilltop original shrine further up the ridge."}
        ],
        "facilities": ["Base Parking", "Stepped Ascent (~200 steps)", "Local Eateries"],
        "local_info": {
            "nearest_railhead": "Jejuri",
            "nearest_airport": "Pune International Airport",
            "local_transport": "1.5 hours from Pune via Saswad on Pune–Phaltan highway.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Carry wet wipes or wear older clothes if visiting during Sunday or Somvati Amavasya turmeric celebrations."],
        "restrictions": ["Palanquin/festival days draw very dense crowds."],
        "best_months": [10, 11, 12, 1, 2],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Exposed stone courtyard gets warm by midday.",
            "monsoon": "Breezy green Purandar hills.",
            "winter": "Crisp cool mornings."
        },
        "festivals": ["Champa Shashti", "Somvati Amavasya"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open temple entry; local parking fees apply at the hill base."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["khandoba", "pune", "bhandara", "deepmal"]
    },

    # --- WILDLIFE AND NATURE (9) ---
    {
        "id": "dest-tadoba-andhari",
        "name": "Tadoba-Andhari Tiger Reserve",
        "category_id": "cat-wildlife-nature",
        "district": "Chandrapur",
        "region": "Vidarbha",
        "nearest_hub": "Nagpur",
        "approx_hub_distance_km": 140,
        "tagline": "Maharashtra's oldest and largest national park, famed for Bengal tiger safaris",
        "overview": "Spanning Chandrapur district in Vidarbha, Tadoba-Andhari Tiger Reserve (TATR) combines Tadoba National Park and Andhari Wildlife Sanctuary across dry deciduous teak forests and Tadoba Lake.",
        "history_summary": "Tadoba National Park was notified in 1955 and integrated with Andhari Sanctuary in 1995 as a premier Project Tiger reserve.",
        "cultural_significance": "Renowned across India for high Bengal tiger sighting probability, sloth bears, dholes (wild dogs), gaurs, and diverse wetland birds around Irai and Tadoba lakes.",
        "attractions": [
            {"name": "Core Zone Jungle Safari (Moharli / Kolara / Navegaon)", "activity_type": "wildlife_safari", "recommended_hours": 3.5, "description": "Guided open-gypsy wildlife drives into core forest ranges."},
            {"name": "Buffer Zone Safari & Butterfly Garden", "activity_type": "wildlife_safari", "recommended_hours": 3.0, "description": "Agarzari, Devada-Adegaon, and Madnapur buffer wildlife corridors."}
        ],
        "facilities": ["MTDC Tadoba Moharli", "Eco-Resorts", "Official Safari Gates", "Forest Guides"],
        "local_info": {
            "nearest_railhead": "Chandrapur / Nagpur",
            "nearest_airport": "Dr. Babasaheb Ambedkar International Airport, Nagpur",
            "local_transport": "2.5–3 hours drive south from Nagpur to Moharli or Kolara entry gates.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Book core and buffer gypsy permits months in advance strictly through the official Maharashtra Forest Department portal."],
        "restrictions": ["Core zones close during monsoon (July–September). Carry original matching photo ID for gate entry."],
        "best_months": [11, 12, 1, 2, 3, 4, 5],
        "peak_season": "November to May",
        "seasonal_guidance": {
            "summer": "Dry deciduous canopy opens up around waterholes, peaking wildlife visibility despite 40°C+ heat.",
            "monsoon": "Core zones closed (July–September); limited buffer zones may open per forest rules.",
            "winter": "Pleasant cool morning safaris and lush forest scenery."
        },
        "entry_fee": {
            "fee_policy": "permit_required_variable",
            "verification_status": "unverified",
            "notes": "Safari permit, gypsy hire, and guide charges vary by core/buffer gate, weekday/weekend, and nationality on mytadoba.mahaforest.gov.in."
        },
        "source_ids": ["src-mahaforest-np", "src-maharashtra-tourism", "src-mtdc"],
        "tags": ["tiger-reserve", "safari", "vidarbha", "chandrapur"],
        "verified_image": {
            "title": "Tadoba-Andhari Tiger Reserve forest landscape",
            "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Taroba_national_park.jpg?width=900",
            "source_url": "https://commons.wikimedia.org/wiki/File:Taroba_national_park.jpg",
            "attribution": "Wikimedia Commons contributors",
            "license": "CC BY-SA",
            "category_id": "imgcat-wildlife"
        }
    },
    {
        "id": "dest-pench-tiger-reserve",
        "name": "Pench Tiger Reserve (Maharashtra)",
        "category_id": "cat-wildlife-nature",
        "district": "Nagpur",
        "region": "Vidarbha",
        "nearest_hub": "Nagpur",
        "approx_hub_distance_km": 75,
        "tagline": "Satpura foothills tiger reserve along the Pench River north of Nagpur",
        "overview": "Spread across the southern Satpura foothills of Nagpur district bordering Madhya Pradesh, Maharashtra's Pench Tiger Reserve is rich in teak forests, Totladoh reservoir, and thriving big cats.",
        "history_summary": "Notified as a national park in 1975 and declared a Tiger Reserve in 1999, forming part of the central Indian landscape that inspired Rudyard Kipling's Jungle Book.",
        "cultural_significance": "Features popular gates such as Sillari, Khursapar, Chorbahuli, and Kolitmara alongside community-run ecotourism.",
        "attractions": [
            {"name": "Sillari / Khursapar Gypsy Safari", "activity_type": "wildlife_safari", "recommended_hours": 3.5, "description": "Morning or afternoon safari tracking tigers, leopards, and wild dogs."},
            {"name": "Totladoh Dam Backwaters View", "activity_type": "nature_walk", "recommended_hours": 1.0, "description": "Scenic forest reservoir bordering the Madhya Pradesh state line."}
        ],
        "facilities": ["MTDC Sillari / Pench Resorts", "Safari Gates", "Nature Guides"],
        "local_info": {
            "nearest_railhead": "Nagpur Junction",
            "nearest_airport": "Nagpur Airport",
            "local_transport": "1.5 hours north of Nagpur via NH-44 towards Ramtek/Sillari.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Sillari and Khursapar gates offer easy day-trip connectivity from Nagpur city."],
        "restrictions": ["Core gates close during monsoon months (July–September); strictly follow forest timings."],
        "best_months": [10, 11, 12, 1, 2, 3, 4, 5],
        "peak_season": "November to May",
        "seasonal_guidance": {
            "summer": "High wildlife activity around streams and waterholes.",
            "monsoon": "Core zones closed.",
            "winter": "Crisp forest mornings; pack warm jackets for open jeeps."
        },
        "entry_fee": {
            "fee_policy": "permit_required_variable",
            "verification_status": "unverified",
            "notes": "Verify official Maharashtra Forest Department safari permit, vehicle, and guide tariffs before booking."
        },
        "source_ids": ["src-mahaforest-np", "src-maharashtra-tourism", "src-mtdc"],
        "tags": ["tiger-reserve", "nagpur", "satpura", "safari"]
    },
    {
        "id": "dest-melghat-tiger-reserve",
        "name": "Melghat Tiger Reserve & Gugamal",
        "category_id": "cat-wildlife-nature",
        "district": "Amravati",
        "region": "Vidarbha",
        "nearest_hub": "Nagpur",
        "approx_hub_distance_km": 225,
        "tagline": "Rugged Satpura tiger landscape incorporating Gugamal National Park and Sipna valleys",
        "overview": "Declared among India's original nine Project Tiger reserves in 1973–74, Melghat encompasses Gugamal National Park and rugged forested gorges across the Gawilgarh hills.",
        "history_summary": "Home to Korku tribal heritage, deep Tapti-basin ravines, and diverse Satpura wildlife including tigers, leopards, sloth bears, and the rare Forest Owlet.",
        "cultural_significance": "Managed through key ecotourism hubs at Semadoh, Kolkas, and Shahanur beside Chikhaldara and Narnala Fort.",
        "attractions": [
            {"name": "Semadoh & Kolkas Safari Circuits", "activity_type": "wildlife_safari", "recommended_hours": 3.5, "description": "Deep valley drives through bamboo and teak forests."},
            {"name": "Narnala Fort Forest Zone (Shahanur)", "activity_type": "heritage_sightseeing", "recommended_hours": 2.0, "description": "Ancient forest-enveloped Satpura fort complex."}
        ],
        "facilities": ["Forest Rest Houses at Semadoh/Kolkas", "Nature Interpretation Centre"],
        "local_info": {
            "nearest_railhead": "Amravati / Akola",
            "nearest_airport": "Nagpur Airport",
            "local_transport": "Accessible via Paratwada (from Amravati) or Akot (for Shahanur gate).",
            "languages": ["Marathi", "Hindi", "Korku"]
        },
        "travel_tips": ["Combine Semadoh/Kolkas forest stays with Chikhaldara hill station."],
        "restrictions": ["Night driving through core forest roads is strictly prohibited."],
        "best_months": [11, 12, 1, 2, 3, 4],
        "peak_season": "November to April",
        "seasonal_guidance": {
            "summer": "Dry ravines; high afternoon temperatures.",
            "monsoon": "Core sanctuary closed; spectacular Satpura greenery from Chikhaldara.",
            "winter": "Cold early mornings in deep valleys."
        },
        "entry_fee": {
            "fee_policy": "permit_required_variable",
            "verification_status": "unverified",
            "notes": "Forest entry and safari permits are issued via Maharashtra Forest Department gates at Semadoh/Shahanur."
        },
        "source_ids": ["src-mahaforest-np", "src-mahaforest-sanctuaries"],
        "tags": ["tiger-reserve", "gugamal", "satpura", "vidarbha"]
    },
    {
        "id": "dest-nawegaon-nagzira",
        "name": "Nawegaon-Nagzira Tiger Reserve",
        "category_id": "cat-wildlife-nature",
        "district": "Gondia",
        "region": "Vidarbha",
        "nearest_hub": "Nagpur",
        "approx_hub_distance_km": 125,
        "tagline": "Biodiverse eastern Vidarbha tiger corridor linking Nawegaon lake and Nagzira forests",
        "overview": "Spanning Bhandara and Gondia districts, Nawegaon-Nagzira Tiger Reserve (NNTR) blends picturesque wetland lakes with dense southern tropical dry deciduous woods.",
        "history_summary": "Combined Nawegaon National Park and Nagzira Wildlife Sanctuary into Maharashtra's fifth tiger reserve in 2013.",
        "cultural_significance": "Renowned for vibrant birdlife around Nawegaon Bandh lake, sloth bears, leopards, Indian bison, and tigers.",
        "attractions": [
            {"name": "Nagzira Gate Safari (Pitezari / Chorkhamara)", "activity_type": "wildlife_safari", "recommended_hours": 3.5, "description": "Quiet, uncrowded forest safaris through bamboo and mixed teak."},
            {"name": "Nawegaon Bandh Lake & Watchtower", "activity_type": "nature_walk", "recommended_hours": 1.5, "description": "Historic 18th-century lake and winter migratory waterfowl viewpoint."}
        ],
        "facilities": ["MTDC Nawegaon Bandh", "Pitezari Eco-Homestays", "Safari Booking Gates"],
        "local_info": {
            "nearest_railhead": "Gondia / Bhandara Road",
            "nearest_airport": "Nagpur Airport",
            "local_transport": "2–2.5 hours east of Nagpur via NH-53 (Sakoli).",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Ideal choice for travellers seeking calmer, less crowded safaris than Tadoba."],
        "restrictions": ["Core gates close during the monsoon breeding season (July–September)."],
        "best_months": [11, 12, 1, 2, 3, 4],
        "peak_season": "November to April",
        "seasonal_guidance": {
            "summer": "Good predator sightings near forest waterholes.",
            "monsoon": "Core safaris closed.",
            "winter": "Migratory birds flock to Nawegaon Bandh lake."
        },
        "entry_fee": {
            "fee_policy": "permit_required_variable",
            "verification_status": "unverified",
            "notes": "Verify core/buffer safari permit fees and vehicle rates through Maharashtra Forest Department."
        },
        "source_ids": ["src-mahaforest-np", "src-mahaforest-sanctuaries", "src-mtdc"],
        "tags": ["tiger-reserve", "gondia", "birdwatching", "vidarbha"]
    },
    {
        "id": "dest-sanjay-gandhi-np",
        "name": "Sanjay Gandhi National Park",
        "category_id": "cat-wildlife-nature",
        "district": "Mumbai Suburban",
        "region": "Konkan",
        "nearest_hub": "Mumbai",
        "approx_hub_distance_km": 30,
        "tagline": "Rare metropolitan national park protecting forests, leopards, and lakes inside Mumbai",
        "overview": "Covering over 87 sq km within Mumbai Suburban and Thane districts, Sanjay Gandhi National Park (SGNP) is one of the world's few national parks inside a major metropolis.",
        "history_summary": "Originally Krishnagiri National Park and renamed Borivali/Sanjay Gandhi National Park, safeguarding Tulsi and Vihar lakes and ancient Kanheri Caves.",
        "cultural_significance": "Provides crucial urban forest biodiversity, nature trails (Shilonda, Malad trail), butterfly garden, and boating on Krishnagiri lake.",
        "attractions": [
            {"name": "Shilonda & Nature Interpretation Trails", "activity_type": "nature_walk", "recommended_hours": 2.0, "description": "Guided forest walks along streams and seasonal monsoon flora."},
            {"name": "Gandhi Tekdi & Tulsi Lake Area", "activity_type": "scenic_viewpoint", "recommended_hours": 1.0, "description": "Hilltop memorial overlooking the forest canopy."},
            {"name": "Krishnagiri Upavan Boating & Butterfly Park", "activity_type": "leisure_visit", "recommended_hours": 1.25, "description": "Family picnic area and native butterfly garden."}
        ],
        "facilities": ["Borivali Main Gate", "Cycle Rentals", "Eco-Shuttle Buses", "Nature Information Centre"],
        "local_info": {
            "nearest_railhead": "Borivali (Western Railway)",
            "nearest_airport": "Mumbai Airport",
            "local_transport": "10 minutes walk or auto from Borivali East railway station.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Rent bicycles early morning at the gate for a refreshing ride up to Kanheri base."],
        "restrictions": ["Park closed on Mondays (verify gate schedule); single-use plastic strictly banned."],
        "best_months": [7, 8, 9, 10, 11, 12, 1, 2],
        "peak_season": "July to February",
        "seasonal_guidance": {
            "summer": "Warm after 10 AM; visit between 7:30 AM and 10 AM.",
            "monsoon": "Lush green canopy, Karvi flowers (in bloom years), and flowing streams.",
            "winter": "Pleasant morning walks and birding."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Maharashtra Forest Department entry ticket applies at Borivali/Yeoor gates; shuttle, cycle, and Kanheri Cave fees are separate."
        },
        "source_ids": ["src-mahaforest-np", "src-maharashtra-tourism"],
        "tags": ["mumbai", "urban-forest", "national-park", "cycling"]
    },
    {
        "id": "dest-chandoli-np",
        "name": "Chandoli National Park",
        "category_id": "cat-wildlife-nature",
        "district": "Sangli",
        "region": "Western Maharashtra",
        "nearest_hub": "Kolhapur",
        "approx_hub_distance_km": 85,
        "tagline": "UNESCO Western Ghats biodiversity park and southern sector of Sahyadri Tiger Reserve",
        "overview": "Spanning the junction of Sangli, Satara, Kolhapur, and Ratnagiri districts around Vasant Sagar (Warna) reservoir, Chandoli protects dense Sahyadri semi-evergreen forests.",
        "history_summary": "Declared a sanctuary in 1985, upgraded to National Park in 2004, and united with Koyna Sanctuary in 2008 as Sahyadri Tiger Reserve.",
        "cultural_significance": "Recognized under UNESCO's Western Ghats serial World Heritage property alongside historic Prachitgad and Bhairavgad hill forts inside the reserve.",
        "attractions": [
            {"name": "Warna Dam (Vasant Sagar) & Forest Watchpoints", "activity_type": "nature_walk", "recommended_hours": 2.0, "description": "Expansive forest reservoir flanked by steep Sahyadri crests."},
            {"name": "Zolambi Sada & Prachitgad Approach", "activity_type": "wildlife_safari", "recommended_hours": 3.0, "description": "Laterite plateau grasslands and forest trails."}
        ],
        "facilities": ["Forest Department Checkpost at Chandoli", "Limited Eco-Stays"],
        "local_info": {
            "nearest_railhead": "Sangli / Kolhapur / Karad",
            "nearest_airport": "Kolhapur Airport",
            "local_transport": "Accessible via Islampur–Shirala–Chandoli Dam road (~75 km from Kolhapur).",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Prior permission from the Forest Range Office is mandatory before entering reserve trails."],
        "restrictions": ["Closed during peak monsoon rains; strict wildlife reserve regulations apply."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Dry forest plateaus; warm afternoons.",
            "monsoon": "Park closes due to extreme rainfall (>3,000 mm).",
            "winter": "Clear Sahyadri vistas and cool mornings."
        },
        "entry_fee": {
            "fee_policy": "permit_required_variable",
            "verification_status": "unverified",
            "notes": "Requires Sahyadri Tiger Reserve / Chandoli forest department permit; verify current gate tariff."
        },
        "source_ids": ["src-mahaforest-np", "src-unesco-westernghats"],
        "tags": ["unesco-western-ghats", "national-park", "sahyadri", "sangli"]
    },
    {
        "id": "dest-radhanagari-wls",
        "name": "Radhanagari Wildlife Sanctuary (Dajipur)",
        "category_id": "cat-wildlife-nature",
        "district": "Kolhapur",
        "region": "Western Maharashtra",
        "nearest_hub": "Kolhapur",
        "approx_hub_distance_km": 75,
        "tagline": "Maharashtra's first wildlife sanctuary, famed as the home of the Indian Bison (Gaur)",
        "overview": "Located at the southern end of the Sahyadri hills near Dajipur, Radhanagari is a UNESCO-listed Western Ghats cluster safeguarding evergreen forests and massive Indian Bison herds.",
        "history_summary": "Notified in 1958 by Rajarshi Shahu Maharaj's erstwhile Kolhapur state conservation legacy as Maharashtra's earliest wildlife sanctuary.",
        "cultural_significance": "Adjacent to Radhanagari Dam (Laxmi Sagar) built in 1909, offering birding, butterfly walks, and guided Dajipur jungle trails.",
        "attractions": [
            {"name": "Dajipur Bison Sanctuary Trail", "activity_type": "wildlife_safari", "recommended_hours": 3.0, "description": "Forest department guided vehicle/walk route along Savrai Sada plateau."},
            {"name": "Radhanagari Dam Backwaters", "activity_type": "scenic_viewpoint", "recommended_hours": 1.0, "description": "Historic stone masonry dam surrounded by forested hills."}
        ],
        "facilities": ["MTDC Dajipur Resort", "Forest Checkpost", "Local Homestays"],
        "local_info": {
            "nearest_railhead": "Kolhapur (CSMT)",
            "nearest_airport": "Kolhapur Airport",
            "local_transport": "2 hours southwest of Kolhapur on the Kolhapur–Phonda Ghat–Konkan highway.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Early morning safari slots offer the best chance of spotting Indian Gaur herds on open laterite plateaus."],
        "restrictions": ["Core sanctuary closes during heavy monsoon months."],
        "best_months": [11, 12, 1, 2, 3, 4],
        "peak_season": "November to March",
        "seasonal_guidance": {
            "summer": "Warm afternoons; wildlife gathers near water sources.",
            "monsoon": "Heavy Sahyadri rains and leeches; sanctuary closes.",
            "winter": "Crisp forest air and rich birdlife."
        },
        "entry_fee": {
            "fee_policy": "permit_required_variable",
            "verification_status": "unverified",
            "notes": "Forest department entry and vehicle/guide fees apply at Dajipur gate."
        },
        "source_ids": ["src-mahaforest-sanctuaries", "src-unesco-westernghats", "src-mtdc"],
        "tags": ["indian-bison", "gaur", "kolhapur", "unesco-western-ghats"]
    },
    {
        "id": "dest-bhigwan-bird-sanctuary",
        "name": "Bhigwan Bird Sanctuary (Ujani Backwaters)",
        "category_id": "cat-wildlife-nature",
        "district": "Pune",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 105,
        "tagline": "Renowned wetland backwaters hosting Greater Flamingos and migratory winter birds",
        "overview": "Spread across the shallow backwaters of Ujani Dam near Diksal and Kumbhargaon on the Pune–Solapur highway, Bhigwan is celebrated as a premier birdwatching haven.",
        "history_summary": "Emerged organically after the construction of Ujani Dam on the Bhima River created nutrient-rich mudflats attracting thousands of winter migrants.",
        "cultural_significance": "Locally guided non-motorised country boats allow quiet observation of Greater Flamingos, painted storks, bar-headed geese, and ospreys.",
        "attractions": [
            {"name": "Kumbhargaon & Diksal Boat Birding", "activity_type": "birdwatching", "recommended_hours": 2.5, "description": "Dawn or sunset rowboat ride into shallow flamingo mudflats."},
            {"name": "Ujani Wetland Shoreline", "activity_type": "nature_walk", "recommended_hours": 1.0, "description": "Grassland edge frequented by harriers, larks, and waders."}
        ],
        "facilities": ["Community Eco-Homestays (Kumbhargaon)", "Local Boatmen & Bird Guides"],
        "local_info": {
            "nearest_railhead": "Bhigwan / Daund",
            "nearest_airport": "Pune International Airport",
            "local_transport": "2 hours east of Pune directly along NH-65 (Pune–Solapur highway).",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Schedule boat rides for 6:30 AM sunrise or 4:30 PM golden hour and carry binoculars/telephoto lenses."],
        "restrictions": ["Do not use loud boat engines or disturb nesting/feeding flocks."],
        "best_months": [12, 1, 2, 3],
        "peak_season": "December to March",
        "seasonal_guidance": {
            "summer": "Receding water exposes mudflats; hot after 9 AM.",
            "monsoon": "High water levels; fewer migratory waders.",
            "winter": "Peak flamingo and migratory waterfowl season."
        },
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open wetland banks; local boat hire and bird-guide fees are paid directly to community operators."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["flamingos", "birdwatching", "wetland", "pune-solapur"]
    },
    {
        "id": "dest-kaas-plateau",
        "name": "Kaas Plateau of Flowers",
        "category_id": "cat-wildlife-nature",
        "district": "Satara",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 140,
        "tagline": "UNESCO World Heritage volcanic laterite plateau blooming with 850+ seasonal wildflower species",
        "overview": "Situated 25 km west of Satara at 1,200 metres elevation, the Kaas Pathar (Plateau of Flowers) transforms into a vibrant natural carpet of endemic wildflowers each post-monsoon.",
        "history_summary": "Designated part of the UNESCO Western Ghats World Heritage site in 2012 and managed by the Joint Forest Management Committee with strict visitor quotas.",
        "cultural_significance": "Supports rare carnivorous plants (Drosera), endemic orchids, Smithia, and Utricularia alongside scenic Kaas Lake.",
        "attractions": [
            {"name": "Kaas Floral Plateau Walkways", "activity_type": "nature_walk", "recommended_hours": 2.0, "description": "Guided boardwalks and fenced trails across blooming meadows."},
            {"name": "Kaas Lake & Kumudini Lake", "activity_type": "scenic_viewpoint", "recommended_hours": 1.0, "description": "Picturesque Sahyadri lakes bordering the plateau."}
        ],
        "facilities": ["Controlled Slot Entry Gate", "Eco-Shuttle Buses", "Local Village Eateries"],
        "local_info": {
            "nearest_railhead": "Satara",
            "nearest_airport": "Pune International Airport",
            "local_transport": "25 km from Satara city via Yavateshwar road.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Pre-book timed entry slots online during September–October peak bloom; pair with Vajrai Waterfall nearby."],
        "restrictions": ["Strictly prohibited to step off designated trails or pluck wildflowers; daily visitor cap enforced during bloom."],
        "best_months": [8, 9, 10],
        "peak_season": "Late August to October",
        "seasonal_guidance": {
            "summer": "Dry dormant brown plateau.",
            "monsoon": "Early blooms start mid-August; peak carpets appear September–early October.",
            "winter": "Quiet scenic plateau without flowers."
        },
        "festivals": ["Kaas Wildflower Bloom Season (September–October)"],
        "entry_fee": {
            "fee_policy": "permit_required_variable",
            "verification_status": "unverified",
            "notes": "Timed online entry slot fee enforced by Kaas Plateau management during bloom season; verify current slot fee on official booking portal."
        },
        "source_ids": ["src-unesco-westernghats", "src-maharashtra-tourism", "src-mahaforest-sanctuaries"],
        "tags": ["unesco-western-ghats", "wildflowers", "satara", "seasonal-bloom"]
    },

    # --- WATERFALLS (6) ---
    {
        "id": "dest-thoseghar-waterfall",
        "name": "Thoseghar Waterfall",
        "category_id": "cat-waterfalls",
        "district": "Satara",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 135,
        "tagline": "Series of towering Satara monsoon cascades plunging into a lush Konkan-edge gorge",
        "overview": "Located 24 km from Satara near Chalkewadi windmill plateau, Thoseghar features multiple cascading drops—the tallest plunging nearly 200 metres into a deep misty canyon.",
        "history_summary": "Protected with paved viewing decks managed by the local village forest committee to ensure safe monsoon viewing.",
        "cultural_significance": "Often combined with the dramatic Chalkewadi wind farm plateau and Sajjangad Fort on a Satara monsoon circuit.",
        "attractions": [
            {"name": "Thoseghar Viewing Platform", "activity_type": "waterfall_visit", "recommended_hours": 1.25, "description": "Fenced stone walkways overlooking twin and main gorge cascades."},
            {"name": "Chalkewadi Windmill Plateau", "activity_type": "scenic_viewpoint", "recommended_hours": 1.0, "description": "Misty highland plateau lined with wind turbines."}
        ],
        "facilities": ["Paid Parking", "Viewing Decks", "Local Tea & Corn Stalls"],
        "local_info": {
            "nearest_railhead": "Satara",
            "nearest_airport": "Pune International Airport",
            "local_transport": "Accessible via Satara–Sajjangad–Thoseghar road (~45 mins from Satara).",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Carry raincoats rather than umbrellas due to strong valley gusts."],
        "restrictions": ["Entering the gorge pool below is strictly prohibited; stay inside safety railings."],
        "best_months": [7, 8, 9, 10],
        "peak_season": "July to October",
        "seasonal_guidance": {
            "summer": "Dry waterfall bed.",
            "monsoon": "Roaring peak flow with dramatic canyon mist.",
            "winter": "Mild residual trickle until November."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Nominal local forest/gram panchayat entry and parking fee collected at the gate."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["waterfall", "monsoon", "satara", "sahyadri"]
    },
    {
        "id": "dest-vajrai-waterfall",
        "name": "Vajrai (Bhambavli) Waterfall",
        "category_id": "cat-waterfalls",
        "district": "Satara",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 145,
        "tagline": "One of India's tallest three-tiered waterfalls plunging down Sahyadri cliffs near Kaas",
        "overview": "Near Bhambavli village beside Kaas Plateau, the Urmodi River plunges down three dramatic basalt ledges in a total drop exceeding 500 metres.",
        "history_summary": "A perennial-fed Sahyadri escarpment cascade flowing strongest from July through November.",
        "cultural_significance": "Celebrated for lush cliff views accessible via a short forest walk from Bhambavli village.",
        "attractions": [
            {"name": "Bhambavli Vajrai Viewpoint Trail", "activity_type": "waterfall_visit", "recommended_hours": 1.5, "description": "Short forest trail facing the soaring three-tier cascade."}
        ],
        "facilities": ["Village Parking", "Local Guides & Stalls"],
        "local_info": {
            "nearest_railhead": "Satara",
            "nearest_airport": "Pune International Airport",
            "local_transport": "27 km west of Satara, just 5 km past Kaas Plateau.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Wear sturdy grip shoes as the forest trail gets muddy during heavy monsoon."],
        "restrictions": ["Avoid crossing slippery streams during flash floods."],
        "best_months": [7, 8, 9, 10, 11],
        "peak_season": "July to October",
        "seasonal_guidance": {
            "summer": "Minimal water flow.",
            "monsoon": "Spectacular roaring white column amidst mist.",
            "winter": "Gentle clear flow through November."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Local village conservation/parking fee collected at Bhambavli entry."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["tallest-waterfall", "satara", "kaas", "monsoon"]
    },
    {
        "id": "dest-randha-falls",
        "name": "Randha Falls",
        "category_id": "cat-waterfalls",
        "district": "Ahilyanagar",
        "region": "Western Maharashtra",
        "nearest_hub": "Nashik",
        "approx_hub_distance_km": 68,
        "tagline": "Dramatic 170-foot Pravara River plunge near Bhandardara",
        "overview": "Formed where the Pravara River leaps 170 feet into a basalt gorge near Shendi/Bhandardara, Randha Falls is one of the region's grandest river cascades.",
        "history_summary": "Situated downstream of Arthur Lake and Wilson Dam, powering a small hydroelectric station below the falls.",
        "cultural_significance": "Surrounded by a sacred temple enclosure overlooking the roaring mist spray.",
        "attractions": [
            {"name": "Randha Falls Gorge Overlook", "activity_type": "waterfall_visit", "recommended_hours": 1.0, "description": "Fenced viewpoints right above the roaring Pravara gorge."}
        ],
        "facilities": ["Parking", "Local Snack Stalls", "Protective Railings"],
        "local_info": {
            "nearest_railhead": "Igatpuri",
            "nearest_airport": "Nashik / Shirdi",
            "local_transport": "10 km east of Bhandardara (Shendi) on the Rajur road.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Visit alongside Umbrella Falls and Wilson Dam on a single Bhandardara loop."],
        "restrictions": ["Stay strictly behind safety barricades along the slippery cliff edge."],
        "best_months": [7, 8, 9, 10, 11],
        "peak_season": "July to October",
        "seasonal_guidance": {
            "summer": "Low dam release flow.",
            "monsoon": "Massive surging river volume and spray.",
            "winter": "Steady scenic flow until December."
        },
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open viewpoint; local parking fees apply."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mtdc"],
        "tags": ["waterfall", "bhandardara", "pravara-river", "monsoon"]
    },
    {
        "id": "dest-dabhosa-waterfall",
        "name": "Dabhosa Waterfall",
        "category_id": "cat-waterfalls",
        "district": "Palghar",
        "region": "Konkan",
        "nearest_hub": "Mumbai",
        "approx_hub_distance_km": 155,
        "tagline": "Perennial 300-foot crater-rim waterfall amidst Jawhar's forested hills",
        "overview": "Located 18 km from Jawhar in Palghar district, Dabhosa Waterfall plunges roughly 300 feet down a crescent basalt amphitheatre on the Lendi River.",
        "history_summary": "A prized ecotourism spot in the tribal Sahyadri belt, maintaining moderate flow even well into winter.",
        "cultural_significance": "Popular for scenic gorge overlooks and licensed adventure activities like valley crossing and kayaking in calmer months.",
        "attractions": [
            {"name": "Dabhosa Waterfall Gorge View & Pool Descent", "activity_type": "waterfall_visit", "recommended_hours": 1.5, "description": "Stepped viewpoints facing the semicircular cliff cascade."}
        ],
        "facilities": ["Adventure Resort Nearby", "Parking", "Local Stalls"],
        "local_info": {
            "nearest_railhead": "Igatpuri / Dahanu Road",
            "nearest_airport": "Mumbai Airport",
            "local_transport": "18 km northeast of Jawhar along the Jawhar–Silvassa/Nashik road.",
            "languages": ["Marathi", "Warli", "Hindi"]
        },
        "travel_tips": ["The paved viewpoint is accessible even for families, while the lower pool requires a steep climb."],
        "restrictions": ["Do not enter deep plunge pools during strong monsoon discharge."],
        "best_months": [7, 8, 9, 10, 11, 12],
        "peak_season": "July to November",
        "seasonal_guidance": {
            "summer": "Light trickle.",
            "monsoon": "Thunderous full-width amphitheatre cascade.",
            "winter": "Clear gentle stream and calm kayaking weather."
        },
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Open viewpoint; adventure sports and resort entry carry operator fees."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["waterfall", "jawhar", "palghar", "monsoon"]
    },
    {
        "id": "dest-lingmala-waterfall",
        "name": "Lingmala Waterfall",
        "category_id": "cat-waterfalls",
        "district": "Satara",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 115,
        "tagline": "Forest-enclosed tiered cascade on the Venna river near Mahabaleshwar",
        "overview": "Situated 6 km east of Mahabaleshwar along the Panchgani road, Lingmala Waterfall drops dramatically into a deep forested gorge.",
        "history_summary": "Protected within a forest reserve enclave featuring paved walkways from the Lingmala gate.",
        "cultural_significance": "Offers both an accessible mini-waterfall stream and a dramatic upper gorge viewpoint overlooking the main 500-foot drop.",
        "attractions": [
            {"name": "Lingmala Upper & Main Gorge Viewpoints", "activity_type": "waterfall_visit", "recommended_hours": 1.5, "description": "Two-level forest trail leading to panoramic waterfall railings."}
        ],
        "facilities": ["Forest Gate Ticket Counter", "Parking", "Paved Trail"],
        "local_info": {
            "nearest_railhead": "Satara / Pune",
            "nearest_airport": "Pune International Airport",
            "local_transport": "Easy 15-minute taxi ride from Mahabaleshwar market.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Visit between July and November when flow is strongest; mornings offer clearest gorge views before fog thickens."],
        "restrictions": ["Swimming is prohibited at the main cliff drop; stay on forest department pathways."],
        "best_months": [7, 8, 9, 10, 11, 12],
        "peak_season": "July to November",
        "seasonal_guidance": {
            "summer": "Often dry by April–May.",
            "monsoon": "Peak flow and rainbow mist in sunshine breaks.",
            "winter": "Moderate scenic trickle until December."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Maharashtra Forest Department entry ticket collected at the Lingmala forest gate."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mahaforest-sanctuaries"],
        "tags": ["waterfall", "mahabaleshwar", "satara", "forest-trail"]
    },
    {
        "id": "dest-kune-falls",
        "name": "Kune Falls",
        "category_id": "cat-waterfalls",
        "district": "Pune",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 68,
        "tagline": "Three-tiered 200-metre Sahyadri waterfall nestled in the Ulhas valley at Khandala",
        "overview": "Dropping smoothly between Lonavala and Khandala against the backdrop of Rajmachi and Duke's Nose cliffs, Kune Falls is among the tallest waterfalls in the Pune–Raigad ghats.",
        "history_summary": "A landmark natural sight visible from the old Mumbai–Pune ghat highway and Kune village approaches.",
        "cultural_significance": "Iconic monsoon visual of the Bhor Ghat region, framed by deep green basalt ridges.",
        "attractions": [
            {"name": "Kune Valley Waterfall Overlook", "activity_type": "waterfall_visit", "recommended_hours": 1.0, "description": "Scenic viewing spots looking across the three-tier cascade."}
        ],
        "facilities": ["Roadside Viewing Areas", "Eateries in Khandala"],
        "local_info": {
            "nearest_railhead": "Khandala / Lonavala",
            "nearest_airport": "Pune International Airport",
            "local_transport": "Located just off the old Khandala–Lonavala road near Kune village.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Check current access permissions at Kune village/resort road before heading down to the stream."],
        "restrictions": ["Do not trespass onto private estate tracks or climb slippery gorge ledges."],
        "best_months": [7, 8, 9, 10],
        "peak_season": "July to September",
        "seasonal_guidance": {
            "summer": "Dry cliff face.",
            "monsoon": "Full three-tiered white cascade through mist.",
            "winter": "Light post-monsoon flow in October."
        },
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Roadside valley views are open; direct trail access depends on local village/safety advisories."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["waterfall", "khandala", "lonavala", "monsoon"]
    },

    # --- HISTORICAL PLACES (6) ---
    {
        "id": "dest-bibi-ka-maqbara",
        "name": "Bibi Ka Maqbara",
        "category_id": "cat-historical-places",
        "district": "Chhatrapati Sambhajinagar",
        "region": "Marathwada",
        "nearest_hub": "Chhatrapati Sambhajinagar",
        "approx_hub_distance_km": 4,
        "tagline": "17th-century Mughal marble-and-stucco mausoleum in Chhatrapati Sambhajinagar",
        "overview": "Built in 1660 CE in memory of Dilras Banu Begum (Rabia-ud-Daurani), Bibi Ka Maqbara is an iconic Charbagh-garden mausoleum celebrated as the 'Taj of the Deccan'.",
        "history_summary": "Commissioned by Prince Azam Shah (son of Aurangzeb) and designed by architect Ata-ullah with engineer Hanspat Rai.",
        "cultural_significance": "Features a marble central tomb platform, four slender corner minarets, hexagonal jali screens, and symmetrical Mughal water channels.",
        "attractions": [
            {"name": "Main Mausoleum & Marble Dome", "activity_type": "heritage_sightseeing", "recommended_hours": 1.25, "description": "Octagonal marble screen enclosure and stucco floral arabesques."},
            {"name": "Charbagh Gardens & ASI Site Museum", "activity_type": "museum_visit", "recommended_hours": 0.75, "description": "Symmetrical reflecting pools and Mughal-era artefacts."}
        ],
        "facilities": ["ASI Ticket Counter", "Parking", "Maintained Lawns", "Restrooms", "Drinking Water"],
        "local_info": {
            "nearest_railhead": "Chhatrapati Sambhajinagar",
            "nearest_airport": "Chhatrapati Sambhajinagar Airport",
            "local_transport": "15 minutes from city centre by auto-rickshaw or cab.",
            "languages": ["Marathi", "Hindi", "Urdu", "English"]
        },
        "travel_tips": ["Visit in late afternoon (4:30–6:30 PM) for golden light on the dome and illuminated reflections until 8 PM."],
        "restrictions": ["Open daily; follow ASI photography and lawn conservation guidelines."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Evening visits (5–8 PM) are comfortable.",
            "monsoon": "Green gardens against cloudy skies.",
            "winter": "Pleasant throughout the day."
        },
        "entry_fee": {
            "fee_policy": "asi_ticketed",
            "verification_status": "verified",
            "indian_adult_inr": 25,
            "foreign_adult_inr": 300,
            "children_under_15": "Free",
            "notes": "ASI monument ticket range INR 20–25 (Indian); verify online e-ticket discount via ASI portal.",
            "applicable_as_of": "2026-11"
        },
        "source_ids": ["src-asi-monuments", "src-maharashtra-tourism"],
        "tags": ["mughal-heritage", "charbagh", "asi-monument", "sambhajinagar"],
        "verified_image": {
            "title": "Bibi Ka Maqbara mausoleum and gardens",
            "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Bibi-ka-maqbara.jpg?width=900",
            "source_url": "https://commons.wikimedia.org/wiki/File:Bibi-ka-maqbara.jpg",
            "attribution": "Wikimedia Commons contributors",
            "license": "CC BY-SA",
            "category_id": "imgcat-heritage"
        }
    },
    {
        "id": "dest-shaniwar-wada",
        "name": "Shaniwar Wada",
        "category_id": "cat-historical-places",
        "district": "Pune",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 3,
        "tagline": "Historic 18th-century fortified palace complex of the Peshwas in old Pune",
        "overview": "Built in 1732 by Peshwa Bajirao I, Shaniwar Wada served as the political seat of the Maratha Confederacy in Pune until 1818.",
        "history_summary": "Though its multi-storeyed timber palace burned in an 1828 fire, its massive fortified stone walls, spike-studded Dilli Darwaja, and lotus-shaped Hazari Karanje fountain remain.",
        "cultural_significance": "Anchored at the heart of Pune's Kasba Peth heritage belt, featuring an evening light-and-sound show narrating Maratha history.",
        "attractions": [
            {"name": "Dilli Darwaja & Palace Plinths", "activity_type": "heritage_sightseeing", "recommended_hours": 1.25, "description": "Iconic 21-foot spiked entrance gate and landscaped courtyard foundations."},
            {"name": "Hazari Karanje & Mastani Darwaja", "activity_type": "heritage_sightseeing", "recommended_hours": 0.75, "description": "16-petal lotus fountain structure and historic gates."}
        ],
        "facilities": ["ASI Ticket Counter", "Parking", "Restrooms", "Light & Sound Amphitheatre"],
        "local_info": {
            "nearest_railhead": "Pune Junction",
            "nearest_airport": "Pune International Airport",
            "local_transport": "Located in central Pune; easily reached via Pune Metro (PMC / Kasba Peth stations) or city buses.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Check evening Light & Sound Show language schedules (Marathi/English) at the ASI counter."],
        "restrictions": ["Standard ASI monument closing at 6:30 PM except Light & Sound ticketed audience."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Warm midday lawns; visit morning or late afternoon.",
            "monsoon": "Lush lawns and pleasant evenings.",
            "winter": "Ideal for walking old Pune's heritage precinct."
        },
        "entry_fee": {
            "fee_policy": "asi_ticketed",
            "verification_status": "verified",
            "indian_adult_inr": 25,
            "foreign_adult_inr": 300,
            "children_under_15": "Free",
            "notes": "ASI daytime entry ticket INR 25 (Indian); evening Light and Sound Show requires a separate ticket.",
            "applicable_as_of": "2026-11"
        },
        "source_ids": ["src-asi-monuments", "src-maharashtra-tourism"],
        "tags": ["peshwa", "pune", "maratha-history", "asi-monument"],
        "verified_image": {
            "title": "Shaniwar Wada Dilli Darwaja facade",
            "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Shaniwarwada.JPG?width=900",
            "source_url": "https://commons.wikimedia.org/wiki/File:Shaniwarwada.JPG",
            "attribution": "Wikimedia Commons contributors",
            "license": "CC BY-SA",
            "category_id": "imgcat-heritage"
        }
    },
    {
        "id": "dest-aga-khan-palace",
        "name": "Aga Khan Palace",
        "category_id": "cat-historical-places",
        "district": "Pune",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 7,
        "tagline": "National memorial to India's freedom movement where Mahatma Gandhi was interned",
        "overview": "Built in 1892 in Yerwada, Pune, Aga Khan Palace stands amidst sprawling manicured lawns as one of India's most poignant monuments of the Quit India Movement.",
        "history_summary": "Served as a prison for Mahatma Gandhi, Kasturba Gandhi, Mahadev Desai, and Sarojini Naidu between 1942 and 1944; houses the samadhis of Kasturba Gandhi and Mahadev Desai.",
        "cultural_significance": "Preserves rare photographs, personal letters, spinning wheels, and rooms maintained by the Gandhi National Memorial Society.",
        "attractions": [
            {"name": "Gandhi National Memorial Museum", "activity_type": "museum_visit", "recommended_hours": 1.25, "description": "Curated photo galleries and preserved living quarters from 1942–44."},
            {"name": "Kasturba Gandhi & Mahadev Desai Samadhis", "activity_type": "heritage_sightseeing", "recommended_hours": 0.5, "description": "Serene marble memorials set inside the palace gardens."}
        ],
        "facilities": ["Ticket Counter", "Garden Lawns", "Bookshop", "Parking", "Restrooms"],
        "local_info": {
            "nearest_railhead": "Pune Junction",
            "nearest_airport": "Pune International Airport",
            "local_transport": "Located on Nagar Road in Kalyani Nagar/Yerwada (~15 mins from Pune Station).",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Allow 1.5 hours to read the chronological photographic exhibition quietly."],
        "restrictions": ["Maintain respectful silence inside the memorial halls and samadhi garden."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Shaded verandas and quiet lawns.",
            "monsoon": "Lush green Italian-arch corridors.",
            "winter": "Pleasant walking weather all day."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "ASI/Memorial Society entry ticket applies at the main gate; verify current tariff on arrival."
        },
        "source_ids": ["src-asi-monuments", "src-maharashtra-tourism"],
        "tags": ["freedom-movement", "mahatma-gandhi", "pune", "memorial"]
    },
    {
        "id": "dest-new-palace-kolhapur",
        "name": "New Palace & Shahu Chhatrapati Museum",
        "category_id": "cat-historical-places",
        "district": "Kolhapur",
        "region": "Western Maharashtra",
        "nearest_hub": "Kolhapur",
        "approx_hub_distance_km": 4,
        "tagline": "Indo-Saracenic black-basalt royal palace celebrating Chhatrapati Shahu Maharaj's legacy",
        "overview": "Completed in 1884 by British architect Charles Mant, the New Palace in Kolhapur houses the Shahaji Chhatrapati Museum on its ground floor.",
        "history_summary": "Residence of the Bhonsle Chhatrapatis of Kolhapur, including the visionary social reformer Rajarshi Chhatrapati Shahu Maharaj.",
        "cultural_significance": "Features a central clock tower, octangular Darbar Hall with stained-glass Maratha portraits, historic royal weaponry, and deer-park gardens.",
        "attractions": [
            {"name": "Shahaji Chhatrapati Museum & Darbar Hall", "activity_type": "museum_visit", "recommended_hours": 1.5, "description": "Royal costumes, historic letters, silverware, and grand stained-glass hall."},
            {"name": "Palace Lawns & Lake", "activity_type": "leisure_visit", "recommended_hours": 0.5, "description": "Tree-lined gardens surrounding the basalt facade."}
        ],
        "facilities": ["Ticket Counter", "Parking", "Restrooms", "Garden Benches"],
        "local_info": {
            "nearest_railhead": "Kolhapur (CSMT)",
            "nearest_airport": "Kolhapur Airport",
            "local_transport": "Located in Kasba Bawda area (~10 mins from Kolhapur railway station).",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Verify weekly closure day (typically Monday) before planning your Kolhapur museum visit."],
        "restrictions": ["Photography inside museum galleries is restricted; upper residential floors are private."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Indoor museum halls stay relatively cool.",
            "monsoon": "Lush palace grounds.",
            "winter": "Ideal sightseeing weather."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Museum trust entry ticket applies at gate; verify current visitor timings and fee on site."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["kolhapur", "palace-museum", "shahu-maharaj", "indo-saracenic"]
    },
    {
        "id": "dest-gateway-of-india",
        "name": "Gateway of India",
        "category_id": "cat-historical-places",
        "district": "Mumbai City",
        "region": "Konkan",
        "nearest_hub": "Mumbai",
        "approx_hub_distance_km": 2,
        "tagline": "Iconic basalt ceremonial waterfront arch at Apollo Bunder overlooking Mumbai Harbour",
        "overview": "Completed in 1924 along the Apollo Bunder promenade in Colaba, the Gateway of India is Mumbai's defining architectural landmark and maritime threshold.",
        "history_summary": "Designed by George Wittet in Indo-Saracenic style blending Gujarati and Mughal motifs, and historically the site where the last British troops departed India in 1948.",
        "cultural_significance": "Anchors South Mumbai's harbourfront beside the Taj Mahal Palace and serves as the ferry departure terminal for Elephanta Caves.",
        "attractions": [
            {"name": "Gateway Arch & Apollo Bunder Plaza", "activity_type": "heritage_sightseeing", "recommended_hours": 1.0, "description": "Carved yellow-basalt arch and waterfront promenade."},
            {"name": "Harbour Ferry Pier", "activity_type": "leisure_visit", "recommended_hours": 0.75, "description": "Departure point for Elephanta Island and short harbour cruises."}
        ],
        "facilities": ["Public Waterfront Plaza", "Security Screening", "Ferry Ticket Counters", "Nearby Colaba Cafés"],
        "local_info": {
            "nearest_railhead": "Churchgate / CSMT Mumbai",
            "nearest_airport": "Mumbai Airport",
            "local_transport": "10 minutes by taxi or BEST bus from CSMT or Churchgate stations.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Visit at sunrise (6:30–8:00 AM) for soft coastal light and fewer crowds."],
        "restrictions": ["Security bag checks apply at plaza entry; drones prohibited."],
        "best_months": [11, 12, 1, 2, 3],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Humid afternoons; pleasant evenings by the sea breeze.",
            "monsoon": "High waves crash along Apollo Bunder seawall.",
            "winter": "Clear blue skies and lively harbour breeze."
        },
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Waterfront monument plaza is open to the public; ferry rides and harbour cruises are ticketed separately."
        },
        "source_ids": ["src-maharashtra-tourism", "src-asi-monuments"],
        "tags": ["mumbai", "indo-saracenic", "waterfront", "landmark"],
        "verified_image": {
            "title": "Gateway of India monument at Apollo Bunder, Mumbai",
            "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Gateway_of_India.jpg?width=900",
            "source_url": "https://commons.wikimedia.org/wiki/File:Gateway_of_India.jpg",
            "attribution": "Wikimedia Commons contributors",
            "license": "CC BY-SA",
            "category_id": "imgcat-heritage"
        }
    },
    {
        "id": "dest-sevagram-ashram",
        "name": "Sevagram Ashram",
        "category_id": "cat-historical-places",
        "district": "Wardha",
        "region": "Vidarbha",
        "nearest_hub": "Nagpur",
        "approx_hub_distance_km": 78,
        "tagline": "Quiet Vidarbha ashram from where Mahatma Gandhi led India's freedom struggle (1936–1948)",
        "overview": "Located 8 km from Wardha town, Sevagram Ashram preserves the simple mud-and-bamboo cottages where Mahatma Gandhi and Kasturba Gandhi lived and worked.",
        "history_summary": "Established in 1936 on land offered by Jamnalal Bajaj; served as the de facto nerve centre of key Congress Working Committee meetings and Nai Talim education.",
        "cultural_significance": "Preserves Bapu Kuti, Ba Kuti, Adi Niwas, the prayer ground, and an exhibition of rare archival letters and photographs.",
        "attractions": [
            {"name": "Bapu Kuti & Ba Kuti Cottages", "activity_type": "heritage_sightseeing", "recommended_hours": 1.25, "description": "Original mud-walled cottages with preserved daily belongings."},
            {"name": "Gandhi Photo Exhibition & Bookshop", "activity_type": "museum_visit", "recommended_hours": 0.75, "description": "Quiet gallery chronicling the Wardha–Sevagram years."}
        ],
        "facilities": ["Ashram Visitor Reception", "Yatri Niwas", "Bookstall", "Shaded Grounds"],
        "local_info": {
            "nearest_railhead": "Wardha Junction / Sevagram",
            "nearest_airport": "Nagpur Airport",
            "local_transport": "15 minutes from Wardha railway station; 1.5 hours southwest of Nagpur.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Join the serene evening multi-faith prayer gathering if your schedule permits."],
        "restrictions": ["Maintain quiet, contemplative decorum throughout the ashram grounds."],
        "best_months": [10, 11, 12, 1, 2],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Very hot Vidarbha summers (42°C+); visit early morning.",
            "monsoon": "Peaceful shaded rain-washed trees.",
            "winter": "Crisp cool mornings ideal for walking the grounds."
        },
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Ashram grounds welcome visitors without commercial admission charges; verify Yatri Niwas stay tariffs with the trust."
        },
        "source_ids": ["src-maharashtra-tourism"],
        "tags": ["mahatma-gandhi", "wardha", "vidarbha", "freedom-heritage"]
    },

    # --- CITIES AND HERITAGE LOCATIONS (5) ---
    {
        "id": "dest-mumbai-heritage",
        "name": "Mumbai South Heritage Precinct",
        "category_id": "cat-cities-heritage",
        "district": "Mumbai City",
        "region": "Konkan",
        "nearest_hub": "Mumbai",
        "approx_hub_distance_km": 1,
        "tagline": "UNESCO Victorian Gothic & Art Deco ensemble, Horniman Circle, CSMT, and Marine Drive",
        "overview": "Fort, Kala Ghoda, and Oval Maidan form one of Asia's most cohesive urban heritage districts, uniting 19th-century Victorian Gothic public buildings with 20th-century Art Deco seafront architecture.",
        "history_summary": "Inscribed by UNESCO in 2018 (WHC #1480) alongside Chhatrapati Shivaji Maharaj Terminus (WHC #945) and world-class institutions like CSMVS museum.",
        "cultural_significance": "Showcases the Bombay High Court, University Rajabai Clock Tower, Marine Drive Art Deco facades, Kala Ghoda arts precinct, and Asiatic Library.",
        "attractions": [
            {"name": "Oval Maidan Heritage Walk (Victorian Gothic & Art Deco)", "activity_type": "heritage_sightseeing", "recommended_hours": 1.5, "description": "Side-by-side promenade showcasing UNESCO-listed 19th and 20th century ensembles."},
            {"name": "Chhatrapati Shivaji Maharaj Vastu Sangrahalaya (CSMVS)", "activity_type": "museum_visit", "recommended_hours": 2.0, "description": "Premier art, archaeology, and natural history museum in Kala Ghoda."},
            {"name": "Marine Drive & Horniman Circle", "activity_type": "leisure_visit", "recommended_hours": 1.5, "description": "Neoclassical circular plaza and iconic Queen's Necklace promenade."}
        ],
        "facilities": ["Mumbai Metro & Suburban Rail", "Museums", "Heritage Walk Guides", "Cafés"],
        "local_info": {
            "nearest_railhead": "CSMT / Churchgate",
            "nearest_airport": "Mumbai Airport",
            "local_transport": "Walkable precinct connected by Churchgate, CSMT, and Mumbai Metro Aqua Line stations.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Walk Oval Maidan in the morning and finish at Marine Drive around sunset."],
        "restrictions": ["Government buildings like High Court and University have restricted interior visitor access."],
        "best_months": [11, 12, 1, 2, 3],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Humid afternoons; schedule museum interiors mid-day.",
            "monsoon": "Heavy downpours along Marine Drive seawall.",
            "winter": "Pleasant walkable weather and Kala Ghoda Arts Festival (typically Feb)."
        },
        "festivals": ["Kala Ghoda Arts Festival (winter)"],
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Open street heritage walks; CSMVS Museum charges a separate published museum admission fee."
        },
        "source_ids": ["src-unesco-mumbai-victorian", "src-maharashtra-tourism", "src-asi-monuments"],
        "tags": ["unesco", "art-deco", "victorian-gothic", "mumbai", "museum"]
    },
    {
        "id": "dest-pune-heritage",
        "name": "Pune Old City & Pataleshwar Heritage Circuit",
        "category_id": "cat-cities-heritage",
        "district": "Pune",
        "region": "Western Maharashtra",
        "nearest_hub": "Pune",
        "approx_hub_distance_km": 2,
        "tagline": "8th-century monolithic Pataleshwar Cave Temple, Lal Mahal, Vishrambaug Wada, and Raja Kelkar Museum",
        "overview": "Beyond Shaniwar Wada, Pune's historic core preserves Rashtrakuta rock-cut shrines, traditional timber-courtyard wadas, and cultural institutions.",
        "history_summary": "Spans over 1,200 years from the 8th-century monolithic Pataleshwar Shiva Cave to Peshwa-era wadas and the 20th-century Raja Dinkar Kelkar folk-art collection.",
        "cultural_significance": "Highlights Pune's living heritage across Kasba Ganpati, Dagdusheth Halwai Temple, Mahatma Phule Mandai, and Parvati Hill.",
        "attractions": [
            {"name": "Pataleshwar Rock-Cut Cave Temple", "activity_type": "heritage_sightseeing", "recommended_hours": 0.75, "description": "8th-century Rashtrakuta monolithic basalt Shiva cave on Jangli Maharaj Road."},
            {"name": "Raja Dinkar Kelkar Museum", "activity_type": "museum_visit", "recommended_hours": 1.5, "description": "Remarkable collection of over 20,000 traditional Indian artefacts and Mastani Mahal."},
            {"name": "Parvati Hill Temples & Peshwa Museum", "activity_type": "heritage_sightseeing", "recommended_hours": 1.25, "description": "108-step hill temple offering panoramic views of Pune."}
        ],
        "facilities": ["Pune Metro", "Museums", "Traditional Eateries", "Parking"],
        "local_info": {
            "nearest_railhead": "Pune Junction / Shivajinagar",
            "nearest_airport": "Pune International Airport",
            "local_transport": "Well connected by Pune Metro (Deccan, Mandai, Kasba Peth) and PMPML buses.",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Explore Pune's Peth areas early morning before mid-day traffic picks up."],
        "restrictions": ["Check individual museum hours (Raja Kelkar Museum typically opens 10 AM–5:30 PM)."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Warm afternoons; visit Parvati Hill at dawn.",
            "monsoon": "Lush Parvati hillside and cool showers.",
            "winter": "Crisp weather ideal for heritage walking."
        },
        "festivals": ["Pune Ganeshotsav (August/September)"],
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Pataleshwar ASI cave and Parvati Hill are open/nominal; Raja Dinkar Kelkar Museum charges an official museum ticket."
        },
        "source_ids": ["src-asi-monuments", "src-maharashtra-tourism", "src-mahaarch-conservation"],
        "tags": ["pune", "pataleshwar", "wadas", "museum", "heritage-walk"]
    },
    {
        "id": "dest-nashik-panchavati",
        "name": "Nashik Panchavati & Godavari Ghats",
        "category_id": "cat-cities-heritage",
        "district": "Nashik",
        "region": "North Maharashtra",
        "nearest_hub": "Nashik",
        "approx_hub_distance_km": 2,
        "tagline": "Ancient riverside ghats, Kalaram black-stone temple, and vineyard-country heritage",
        "overview": "Anchored along the sacred Godavari River at Ramkund and Panchavati, Nashik is simultaneously one of India's four Kumbh Mela cities and a major viticulture hub.",
        "history_summary": "Known in antiquity as Gulshanabad and Panchavati, featuring Peshwa-era ghats, the 1794 black-stone Kalaram Temple, and Sarkarwada.",
        "cultural_significance": "Unites riverside evening aartis at Ramkund, historic banyan groves at Sita Gufaa, and modern wine-estate tourism on the outskirts.",
        "attractions": [
            {"name": "Ramkund & Godavari Aarti Ghats", "activity_type": "cultural_visit", "recommended_hours": 1.25, "description": "Historic bathing ghats and evening river aarti."},
            {"name": "Kalaram Temple & Panchavati Heritage Walk", "activity_type": "religious_visit", "recommended_hours": 1.25, "description": "Iconic 18th-century black-basalt Rama temple and historic lanes."},
            {"name": "Gargoti Mineral Museum (Sinnar) / Coin Museum (Anjaneri)", "activity_type": "museum_visit", "recommended_hours": 1.5, "description": "Renowned regional geological and numismatic collections."}
        ],
        "facilities": ["City Hotels", "Parking", "Guided Heritage Walks", "Eateries"],
        "local_info": {
            "nearest_railhead": "Nashik Road",
            "nearest_airport": "Nashik Airport (Ozar)",
            "local_transport": "Auto-rickshaws and city buses connect Nashik Road station to Panchavati (~25 mins).",
            "languages": ["Marathi", "Hindi", "English"]
        },
        "travel_tips": ["Visit Panchavati in the morning or at sunset for evening Godavari Aarti."],
        "restrictions": ["Keep ghats clean; follow local dress etiquette inside Kalaram Temple."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Dry pleasant evenings despite warm afternoons.",
            "monsoon": "Swollen Godavari river and misty hills.",
            "winter": "Crisp cool mornings and grape harvest season (Jan–Mar)."
        },
        "festivals": ["Simhastha Kumbh Mela (12-year cycle)", "Ram Navami"],
        "entry_fee": {
            "fee_policy": "open_access",
            "verification_status": "unverified",
            "notes": "Ramkund ghats and Kalaram Temple have open access; regional museums/vineyard tours carry separate entry fees."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mahaarch-conservation"],
        "tags": ["nashik", "godavari", "kalaram-temple", "heritage-city"]
    },
    {
        "id": "dest-chhatrapati-sambhajinagar-city",
        "name": "Chhatrapati Sambhajinagar Heritage City",
        "category_id": "cat-cities-heritage",
        "district": "Chhatrapati Sambhajinagar",
        "region": "Marathwada",
        "nearest_hub": "Chhatrapati Sambhajinagar",
        "approx_hub_distance_km": 1,
        "tagline": "City of Gates famed for Panchakki watermill, Aurangabad Caves, and Himroo weaving",
        "overview": "Serving as the cultural gateway to Ajanta and Ellora, Chhatrapati Sambhajinagar preserves medieval stone city gates, ingenious water engineering at Panchakki, and traditional Paithani/Himroo handlooms.",
        "history_summary": "Founded as Khadki by Malik Ambar in 1610 with underground karez water channels (nahars) and fortified gateways such as Bhadkal Gate and Delhi Gate.",
        "cultural_significance": "Home to the 17th-century Panchakki gravity-fed watermill, rock-cut Buddhist Aurangabad Caves on the northern ridge, and Soneri Mahal.",
        "attractions": [
            {"name": "Panchakki (17th-Century Watermill)", "activity_type": "heritage_sightseeing", "recommended_hours": 1.0, "description": "Ingenious subterranean water-channel flour mill and shaded garden."},
            {"name": "Aurangabad Caves (Northern Hills)", "activity_type": "heritage_sightseeing", "recommended_hours": 1.5, "description": "6th–7th century rock-cut Buddhist caves overlooking the city."},
            {"name": "Soneri Mahal & Himroo Weaving Centres", "activity_type": "cultural_visit", "recommended_hours": 1.25, "description": "State archaeology palace museum and historic silk-cotton brocade workshops."}
        ],
        "facilities": ["Airport & Rail Hub", "MTDC Holiday Resort", "Handloom Markets", "Restaurants"],
        "local_info": {
            "nearest_railhead": "Chhatrapati Sambhajinagar",
            "nearest_airport": "Chhatrapati Sambhajinagar Airport",
            "local_transport": "Major regional hub with city buses, autos, and tourist cabs.",
            "languages": ["Marathi", "Hindi", "Urdu", "English"]
        },
        "travel_tips": ["Use the city as your base for day trips to Ellora, Daulatabad, Ajanta, and Lonar."],
        "restrictions": ["Check ASI timings for Aurangabad Caves (sunrise to sunset)."],
        "best_months": [10, 11, 12, 1, 2, 3],
        "peak_season": "October to February",
        "seasonal_guidance": {
            "summer": "Dry heat April–May.",
            "monsoon": "Pleasant rains across surrounding hills.",
            "winter": "Ideal weather for city and monument circuits."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Panchakki, Soneri Mahal, and Aurangabad Caves each carry modest separate monument tickets."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mahaarch-conservation", "src-asi-monuments", "src-mtdc"],
        "tags": ["city-of-gates", "panchakki", "himroo", "marathwada"]
    },
    {
        "id": "dest-lonar-crater",
        "name": "Lonar Crater Lake & Ancient Temples",
        "category_id": "cat-cities-heritage",
        "district": "Buldhana",
        "region": "Vidarbha",
        "nearest_hub": "Chhatrapati Sambhajinagar",
        "approx_hub_distance_km": 140,
        "tagline": "Rare basaltic hypervelocity impact crater lake surrounded by medieval Hemadpanthi temples",
        "overview": "Formed roughly 50,000 years ago by a hypervelocity meteorite impact into Deccan basalt, Lonar Lake is a Ramsar wetland and National Geological Heritage site ringed by ancient temples.",
        "history_summary": "A rare terrestrial analogue studied by geologists worldwide, paired with 6th–12th century Chalukya and Yadava stone shrines including Daitya Sudan Temple.",
        "cultural_significance": "Unites saline-alkaline crater lake ecology, Gomukh spring, Amber Lake, and sculpted stone temple heritage inside a single 1.8-km crater rim.",
        "attractions": [
            {"name": "Crater Rim & Kamalja Devi Descent Trail", "activity_type": "nature_walk", "recommended_hours": 2.0, "description": "Forest rim walk and guided descent down to the alkaline lake shore."},
            {"name": "Daitya Sudan Temple & Gomukh Mandir", "activity_type": "heritage_sightseeing", "recommended_hours": 1.25, "description": "Intricately carved Hemadpanthi Vishnu temple in Lonar town."}
        ],
        "facilities": ["MTDC Lonar Resort", "Forest Checkpost", "Local Guides"],
        "local_info": {
            "nearest_railhead": "Jalna / Malkapur",
            "nearest_airport": "Chhatrapati Sambhajinagar Airport",
            "local_transport": "3 hours east of Chhatrapati Sambhajinagar via Jalna–Sindkhed Raja–Mehkar road.",
            "languages": ["Marathi", "Hindi"]
        },
        "travel_tips": ["Hire a registered local eco-guide at the forest gate before descending into the crater basin."],
        "restrictions": ["Protected Ramsar wetland and wildlife sanctuary; swimming or polluting lake water is prohibited."],
        "best_months": [10, 11, 12, 1, 2],
        "peak_season": "November to February",
        "seasonal_guidance": {
            "summer": "Very warm inside the crater bowl after 9:30 AM.",
            "monsoon": "Lush green crater rim; muddy descent paths.",
            "winter": "Cool weather and migratory birds on the crater lake."
        },
        "entry_fee": {
            "fee_policy": "check_official_portal",
            "verification_status": "unverified",
            "notes": "Maharashtra Forest Department sanctuary entry and local guide charges apply at the crater gate."
        },
        "source_ids": ["src-maharashtra-tourism", "src-mahaforest-sanctuaries", "src-asi-monuments", "src-mtdc"],
        "tags": ["geo-heritage", "meteorite-crater", "ramsar", "buldhana", "hemadpanthi"],
        "verified_image": {
            "title": "Lonar Crater Lake aerial view",
            "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Lonar_Crater_Lake.jpg?width=900",
            "source_url": "https://commons.wikimedia.org/wiki/File:Lonar_Crater_Lake.jpg",
            "attribution": "Wikimedia Commons contributors",
            "license": "CC BY-SA",
            "category_id": "imgcat-landscape"
        }
    }
]
