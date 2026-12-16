"""
Research Agent Module (Agent 1 of 5)
------------------------------------
Responsible for researching tourist destinations in India,
providing destination descriptions, popular attractions,
interesting local spots, best time to visit, and food highlights.

Note: Uses curated local knowledge data (no paid API keys required).
"""

# Curated knowledge base for 10 popular Indian destinations
DESTINATIONS_CATALOG = {
    "Goa": {
        "name": "Goa",
        "state": "Goa",
        "tagline": "Sun-Kissed Beaches, Portuguese Heritage & Vibrant Coastal Life",
        "description": (
            "Goa is India's favourite coastal getaway on the Arabian Sea, famous for "
            "golden beaches, swaying palm groves, centuries-old Portuguese forts and churches, "
            "lively flea markets, and relaxed coastal hospitality."
        ),
        "best_time": "November to February (Pleasant coastal winter)",
        "weather_note": "Warm tropical weather (22°C–32°C in winter, humid monsoon June–Sept).",
        "image": "images/goa.jpg",
        "tags": ["beaches", "relaxation", "adventure", "food"],
        "avg_daily_cost": 3200,
        "highlights": [
            "Water sports at Baga and Calangute",
            "Sunset views from Chapora and Aguada Forts",
            "Peaceful southern shores like Palolem and Agonda",
            "UNESCO-listed Old Goa churches and Latin Quarter",
        ],
        "local_food": ["Goan Fish Curry", "Prawn Balchão", "Bebinca", "Poi Bread & Cafreal"],
        "popular_attractions": [
            {
                "name": "Baga & Calangute Beach",
                "category": "beaches",
                "description": "Lively beaches known for parasailing, jet skiing, and seaside shacks.",
                "entry_fee": 0,
            },
            {
                "name": "Fort Aguada",
                "category": "historical",
                "description": "17th-century Portuguese sea fort with a historic lighthouse and ocean views.",
                "entry_fee": 50,
            },
            {
                "name": "Basilica of Bom Jesus",
                "category": "historical",
                "description": "UNESCO World Heritage church in Old Goa showcasing Baroque architecture.",
                "entry_fee": 0,
            },
            {
                "name": "Dudhsagar Waterfalls",
                "category": "nature",
                "description": "Spectacular four-tiered waterfall nestled in the Bhagwan Mahaveer Sanctuary.",
                "entry_fee": 150,
            },
            {
                "name": "Palolem Beach",
                "category": "relaxation",
                "description": "Scenic crescent-shaped bay in South Goa ideal for kayaking and calm sunsets.",
                "entry_fee": 0,
            },
            {
                "name": "Fontainhas Latin Quarter",
                "category": "historical",
                "description": "Colourful heritage neighbourhood in Panaji with bakeries and art galleries.",
                "entry_fee": 0,
            },
        ],
        "interesting_places": [
            "Divar Island ferry ride & quiet village trails",
            "Anjuna Wednesday Flea Market & Saturday Night Market",
            "Butterfly Beach cove accessible by boat",
            "Salim Ali Bird Sanctuary mangroves",
        ],
    },
    "Hyderabad": {
        "name": "Hyderabad",
        "state": "Telangana",
        "tagline": "City of Pearls, Royal Nizami Heritage & Tech Hub",
        "description": (
            "Hyderabad blends 400 years of Nizami architecture, bustling old-city bazaars, "
            "and iconic Hyderabadi biryani with modern HITEC City, serene lakes, and "
            "world-class film studios."
        ),
        "best_time": "October to March (Cool evenings and pleasant days)",
        "weather_note": "Dry tropical climate (16°C–29°C in winter; hot summers April–May).",
        "image": "images/hyderabad.jpg",
        "tags": ["historical", "food", "relaxation", "adventure"],
        "avg_daily_cost": 2600,
        "highlights": [
            "Iconic Charminar and Laad Bazaar pearl shopping",
            "Acoustic wonders of Golconda Fort",
            "Grandeur of Chowmahalla Palace and Salar Jung Museum",
            "Hussain Sagar Lake boating and Necklace Road",
        ],
        "local_food": ["Hyderabadi Dum Biryani", "Haleem", "Irani Chai & Osmania Biscuits", "Double Ka Meetha"],
        "popular_attractions": [
            {
                "name": "Charminar & Laad Bazaar",
                "category": "historical",
                "description": "16th-century monument with four grand arches surrounded by bangle & pearl markets.",
                "entry_fee": 50,
            },
            {
                "name": "Golconda Fort",
                "category": "historical",
                "description": "Massive medieval hilltop fortress famous for its clapping acoustic pavilion.",
                "entry_fee": 50,
            },
            {
                "name": "Ramoji Film City",
                "category": "adventure",
                "description": "World's largest integrated film studio complex with rides, sets, and live shows.",
                "entry_fee": 1350,
            },
            {
                "name": "Hussain Sagar Lake & Lumbini Park",
                "category": "relaxation",
                "description": "Heart-shaped urban lake featuring a giant Buddha statue and evening laser show.",
                "entry_fee": 60,
            },
            {
                "name": "Salar Jung Museum",
                "category": "historical",
                "description": "One of India's largest art museums housing rare manuscripts, sculptures, and clocks.",
                "entry_fee": 50,
            },
            {
                "name": "KBR National Park & Durgam Cheruvu",
                "category": "nature",
                "description": "Lush urban forest trail and scenic cable-stayed bridge overlooking Jubilee Hills.",
                "entry_fee": 30,
            },
        ],
        "interesting_places": [
            "Qutb Shahi Tombs heritage park",
            "Shilparamam Arts & Crafts Village",
            "Nehru Zoological Park",
            "Chowmahalla Palace vintage car gallery",
        ],
    },
    "Bengaluru": {
        "name": "Bengaluru",
        "state": "Karnataka",
        "tagline": "The Garden City, Craft Coffee Culture & Innovation Capital",
        "description": (
            "Bengaluru offers year-round pleasant weather, sprawling botanical parks, "
            "Victorian-era architecture, vibrant Indiranagar cafes, and easy weekend nature "
            "escapes like Nandi Hills."
        ),
        "best_time": "September to February (Breezy and mild throughout)",
        "weather_note": "Pleasant plateau climate (15°C–28°C most of the year).",
        "image": "images/bengaluru.jpg",
        "tags": ["nature", "relaxation", "food", "adventure"],
        "avg_daily_cost": 2900,
        "highlights": [
            "Glass House & century-old trees at Lalbagh",
            "Morning walks inside Cubbon Park",
            "Royal Tudor-style Bangalore Palace",
            "Sunrise viewpoints at nearby Nandi Hills",
        ],
        "local_food": ["Masala Dosa (CTR/Vidyarthi Bhavan)", "Bisi Bele Bath", "Filter Kaapi", "Idli Vada & Maddur Vada"],
        "popular_attractions": [
            {
                "name": "Lalbagh Botanical Garden",
                "category": "nature",
                "description": "240-acre historic garden famous for its glass house and 3,000-million-year-old rock.",
                "entry_fee": 30,
            },
            {
                "name": "Cubbon Park & Vidhana Soudha",
                "category": "relaxation",
                "description": "Green lung in the city centre bordered by grand granite legislative buildings.",
                "entry_fee": 0,
            },
            {
                "name": "Bangalore Palace",
                "category": "historical",
                "description": "19th-century Wodeyar royal residence inspired by England's Windsor Castle.",
                "entry_fee": 250,
            },
            {
                "name": "Bannerghatta Biological Park",
                "category": "nature",
                "description": "Wildlife sanctuary featuring a butterfly park and guided safari zones.",
                "entry_fee": 350,
            },
            {
                "name": "Nandi Hills Sunrise Point",
                "category": "adventure",
                "description": "Popular hill fortress 60 km from the city offering misty sunrise views above clouds.",
                "entry_fee": 50,
            },
            {
                "name": "VV Puram Food Street & Church Street",
                "category": "food",
                "description": "Iconic street food lane and lively pedestrian boulevard lined with bookstores & cafes.",
                "entry_fee": 0,
            },
        ],
        "interesting_places": [
            "Tipu Sultan's Summer Palace teakwood pavilion",
            "ISKCON Temple & Planetarium",
            "Ulsoor Lake kayaking",
            "HAL Aerospace Museum (great for engineering students!)",
        ],
    },
    "Delhi": {
        "name": "Delhi",
        "state": "Delhi (NCT)",
        "tagline": "Timeless Monuments, Mughal Grandeur & Culinary Capital",
        "description": (
            "India's vibrant capital seamlessly weaves ancient empires and colonial boulevards "
            "with modern metro connectivity, serene gardens, and legendary Old Delhi street food."
        ),
        "best_time": "October to March (Crisp, sunny winter days)",
        "weather_note": "Cool winters (8°C–23°C); hot summers May–June.",
        "image": "images/delhi.jpg",
        "tags": ["historical", "food", "relaxation"],
        "avg_daily_cost": 2800,
        "highlights": [
            "UNESCO monuments: Red Fort, Qutub Minar, Humayun's Tomb",
            "Evening strolls at India Gate & Kartavya Path",
            "Rickshaw ride & street food in Chandni Chowk",
            "Tranquil Lotus Temple & Akshardham architecture",
        ],
        "local_food": ["Chole Bhature", "Paranthe Wali Gali Parathas", "Aloo Chaat", "Butter Chicken & Kebabs"],
        "popular_attractions": [
            {
                "name": "India Gate & Kartavya Path",
                "category": "historical",
                "description": "Iconic 42-metre sandstone war memorial surrounded by lush evening lawns.",
                "entry_fee": 0,
            },
            {
                "name": "Red Fort (Lal Qila)",
                "category": "historical",
                "description": "Grand 17th-century Mughal fortress built in red sandstone along Old Delhi.",
                "entry_fee": 50,
            },
            {
                "name": "Qutub Minar Complex",
                "category": "historical",
                "description": "World's tallest brick minaret surrounded by ancient Indo-Islamic ruins.",
                "entry_fee": 40,
            },
            {
                "name": "Humayun's Tomb & Sunder Nursery",
                "category": "nature",
                "description": "Mughal garden tomb paired with a serene heritage botanical park.",
                "entry_fee": 40,
            },
            {
                "name": "Lotus Temple",
                "category": "relaxation",
                "description": "Award-winning marble lotus-shaped house of worship open to all faiths.",
                "entry_fee": 0,
            },
            {
                "name": "Chandni Chowk & Connaught Place",
                "category": "food",
                "description": "Historic spice markets and circular Georgian colonnades full of eateries.",
                "entry_fee": 0,
            },
        ],
        "interesting_places": [
            "Hauz Khas Village fort ruins & deer park",
            "Swaminarayan Akshardham evening water show",
            "Lodhi Art District murals & Lodhi Gardens",
            "Dilli Haat open-air craft & regional food market",
        ],
    },
    "Manali": {
        "name": "Manali",
        "state": "Himachal Pradesh",
        "tagline": "Snow-Capped Himalayan Peaks, Pine Valleys & Mountain Thrills",
        "description": (
            "Nestled in the Kullu Valley along the Beas River, Manali is a dreamy Himalayan "
            "retreat famous for snowy mountain passes, cedar forests, river rafting, and cosy "
            "Old Manali cafes."
        ),
        "best_time": "October to February (Snow) & March to June (Pleasant summer escape)",
        "weather_note": "Crisp alpine air (-2°C–15°C in winter; 12°C–25°C in summer).",
        "image": "images/manali.jpg",
        "tags": ["adventure", "nature", "relaxation"],
        "avg_daily_cost": 3000,
        "highlights": [
            "Paragliding, zorbing, and snow sports at Solang Valley",
            "Scenic drive through Atal Tunnel to Sissu Waterfall",
            "Ancient cedar forest around Hadimba Devi Temple",
            "Cafe hopping along the Manalsu River in Old Manali",
        ],
        "local_food": ["Himachali Dham", "Siddu", "Trout Fish", "Hot Thukpa & Momos"],
        "popular_attractions": [
            {
                "name": "Solang Valley",
                "category": "adventure",
                "description": "Snow-blanketed adventure hub for paragliding, cable car rides, and skiing.",
                "entry_fee": 100,
            },
            {
                "name": "Atal Tunnel & Sissu Valley",
                "category": "nature",
                "description": "Engineering marvel connecting Manali to Lahaul's dramatic glacial waterfalls.",
                "entry_fee": 0,
            },
            {
                "name": "Hadimba Devi Temple",
                "category": "historical",
                "description": "16th-century pagoda-style wooden temple set amidst towering deodar cedars.",
                "entry_fee": 0,
            },
            {
                "name": "Jogini Waterfall Trek",
                "category": "adventure",
                "description": "Refreshing 3 km pine-forest hike leading to cascading mountain falls.",
                "entry_fee": 0,
            },
            {
                "name": "Old Manali & Mall Road",
                "category": "relaxation",
                "description": "Laid-back wooden bridges, live acoustic cafes, and woollen handicraft stalls.",
                "entry_fee": 0,
            },
            {
                "name": "Vashisht Hot Water Springs",
                "category": "relaxation",
                "description": "Natural geothermal sulphur springs inside an ancient stone temple village.",
                "entry_fee": 0,
            },
        ],
        "interesting_places": [
            "Beas River white-water rafting at Kullu",
            "Naggar Castle heritage art gallery",
            "Van Vihar riverside cedar park",
            "Rohtang Pass snow point (seasonal permit)",
        ],
    },
    "Jaipur": {
        "name": "Jaipur",
        "state": "Rajasthan",
        "tagline": "The Pink City, Hilltop Forts & Royal Rajputana Splendour",
        "description": (
            "Jaipur is a living museum of Rajput royalty, featuring terracotta-pink avenues, "
            "dramatic hilltop fortresses, astronomical observatories, and colourful bazaars."
        ),
        "best_time": "October to March (Cool desert winter)",
        "weather_note": "Semi-arid climate (10°C–26°C in winter; warm days April–June).",
        "image": "images/jaipur.svg",
        "tags": ["historical", "food", "relaxation", "adventure"],
        "avg_daily_cost": 2700,
        "highlights": [
            "Grand courtyards and Sheesh Mahal at Amber Fort",
            "Iconic honeycomb facade of Hawa Mahal",
            "Sunset over the Pink City from Nahargarh Fort",
            "Block-printed textiles and gemstones in Johari Bazaar",
        ],
        "local_food": ["Dal Baati Churma", "Pyaaz Kachori", "Ghewar", "Lassi at Lassiwala"],
        "popular_attractions": [
            {
                "name": "Amber (Amer) Fort",
                "category": "historical",
                "description": "Hilltop sandstone and marble palace overlooking Maota Lake with Mirror Palace.",
                "entry_fee": 100,
            },
            {
                "name": "Hawa Mahal",
                "category": "historical",
                "description": "Five-storey Palace of Winds featuring 953 intricately carved lattice windows.",
                "entry_fee": 50,
            },
            {
                "name": "City Palace & Jantar Mantar",
                "category": "historical",
                "description": "Royal palace courtyards next to UNESCO-listed 18th-century astronomical instruments.",
                "entry_fee": 250,
            },
            {
                "name": "Nahargarh Fort Sunset Point",
                "category": "adventure",
                "description": "Aravalli ridge fort offering panoramic twilight views across Jaipur city.",
                "entry_fee": 50,
            },
            {
                "name": "Jal Mahal (Water Palace)",
                "category": "relaxation",
                "description": "Picturesque palace floating calmly in the middle of Man Sagar Lake.",
                "entry_fee": 0,
            },
            {
                "name": "Patrika Gate & Albert Hall Museum",
                "category": "historical",
                "description": "Vibrant hand-painted archway and Indo-Saracenic state museum.",
                "entry_fee": 50,
            },
        ],
        "interesting_places": [
            "Panna Meena ka Kund geometric stepwell",
            "Chokhi Dhani cultural village dinner",
            "Bapu Bazaar & Johari Bazaar",
            "Galtaji Monkey Temple canyon",
        ],
    },
    "Kerala": {
        "name": "Kerala",
        "state": "Kerala",
        "tagline": "God's Own Country: Emerald Backwaters & Misty Tea Hills",
        "description": (
            "Kerala enchants travellers with tranquil palm-fringed backwaters in Alleppey, "
            "emerald tea estates in Munnar, spice-scented wildlife sanctuaries, and Ayurvedic "
            "wellness."
        ),
        "best_time": "September to March (Lush post-monsoon and pleasant winters)",
        "weather_note": "Tropical coastal & cool hill stations (18°C–30°C).",
        "image": "images/kerala.svg",
        "tags": ["nature", "relaxation", "beaches", "food"],
        "avg_daily_cost": 3100,
        "highlights": [
            "Traditional Kettuvallam houseboat cruise in Alleppey",
            "Rolling tea plantations & waterfalls in Munnar",
            "Historic Chinese fishing nets in Fort Kochi",
            "Periyar Wildlife Sanctuary & Kathakali cultural shows",
        ],
        "local_food": ["Appam & Vegetable Stew", "Kerala Sadya on Banana Leaf", "Puttu & Kadala", "Malabar Parotta"],
        "popular_attractions": [
            {
                "name": "Alleppey Backwaters Cruise",
                "category": "relaxation",
                "description": "Peaceful boat cruise past coconut groves, paddy fields, and lagoon villages.",
                "entry_fee": 600,
            },
            {
                "name": "Munnar Tea Gardens & Eravikulam",
                "category": "nature",
                "description": "Carpeted emerald tea hills and misty shola grasslands in the Western Ghats.",
                "entry_fee": 200,
            },
            {
                "name": "Fort Kochi & Chinese Fishing Nets",
                "category": "historical",
                "description": "Colonial heritage streets, street art murals, and sunset coastal walkways.",
                "entry_fee": 0,
            },
            {
                "name": "Varkala Cliff Beach",
                "category": "beaches",
                "description": "Dramatic red laterite cliffs overlooking golden sands and calm Arabian waves.",
                "entry_fee": 0,
            },
            {
                "name": "Athirappilly Waterfalls",
                "category": "nature",
                "description": "Majestic 80-foot waterfall surrounded by lush rainforest.",
                "entry_fee": 50,
            },
            {
                "name": "Thekkady Spice Plantations",
                "category": "adventure",
                "description": "Guided forest boat safari and aromatic cardamom, pepper, and vanilla trails.",
                "entry_fee": 250,
            },
        ],
        "interesting_places": [
            "Kathakali & Kalaripayattu evening performance",
            "Marari quiet palm beach",
            "Mattupetty Dam boating",
            "Ayurvedic herbal spa rejuvenation",
        ],
    },
    "Ooty": {
        "name": "Ooty",
        "state": "Tamil Nadu",
        "tagline": "Queen of the Nilgiris, Heritage Toy Train & Eucalyptus Mist",
        "description": (
            "Perched high in the Blue Mountains, Ooty charms visitors with UNESCO-listed "
            "mountain railways, sprawling botanical gardens, chocolate factories, and cool "
            "rolling tea estates."
        ),
        "best_time": "October to June (Cool misty hills year-round)",
        "weather_note": "Cool mountain climate (8°C–22°C).",
        "image": "images/ooty.svg",
        "tags": ["nature", "relaxation", "adventure"],
        "avg_daily_cost": 2500,
        "highlights": [
            "UNESCO Nilgiri Mountain Railway toy train ride",
            "Panoramic views from Doddabetta Peak",
            "Boating on misty Ooty Lake & Pykara Waterfalls",
            "Homemade Nilgiri chocolates and aromatic tea estates",
        ],
        "local_food": ["Homemade Ooty Chocolates", "Varkey Biscuit & Nilgiri Tea", "Avial & Appam", "Hot Corn & Pepper Soup"],
        "popular_attractions": [
            {
                "name": "Nilgiri Mountain Railway",
                "category": "adventure",
                "description": "Historic blue toy train winding through tunnels, viaducts, and tea valleys.",
                "entry_fee": 250,
            },
            {
                "name": "Government Botanical Garden",
                "category": "nature",
                "description": "55-acre terraced garden housing exotic ferns, orchids, and a 20-million-year fossil tree.",
                "entry_fee": 50,
            },
            {
                "name": "Doddabetta Peak",
                "category": "nature",
                "description": "Highest point in the Nilgiri Hills (2,637 m) with telescope observatory views.",
                "entry_fee": 20,
            },
            {
                "name": "Ooty Lake & Boat House",
                "category": "relaxation",
                "description": "Serene eucalyptus-lined lake offering paddle and motor boating.",
                "entry_fee": 150,
            },
            {
                "name": "Coonoor & Sim's Park",
                "category": "relaxation",
                "description": "Quiet sister hill town famous for Dolphin's Nose viewpoint and heritage tea.",
                "entry_fee": 40,
            },
            {
                "name": "Pykara Falls & Pine Forest",
                "category": "nature",
                "description": "Scenic riverside picnic spot framed by tall misty pine groves.",
                "entry_fee": 30,
            },
        ],
        "interesting_places": [
            "Tea Factory & Chocolate Museum tour",
            "Rose Garden with 2,000+ varieties",
            "Avalanche Lake emerald meadows",
            "Charring Cross local woollens market",
        ],
    },
    "Mysuru": {
        "name": "Mysuru",
        "state": "Karnataka",
        "tagline": "City of Palaces, Sandalwood Craft & Royal Heritage",
        "description": (
            "Mysuru is renowned for its grand Indo-Saracenic palaces illuminated by nearly "
            "100,000 lights, sacred Chamundi Hill views, musical fountains, silk sarees, and "
            "famous Mysore Pak sweets."
        ),
        "best_time": "October to March (Especially vibrant during Dasara festival)",
        "weather_note": "Mild and pleasant (16°C–29°C).",
        "image": "images/mysuru.svg",
        "tags": ["historical", "relaxation", "nature", "food"],
        "avg_daily_cost": 2300,
        "highlights": [
            "Evening illumination at Mysore Palace",
            "Panoramic city view from Chamundi Hills",
            "Musical fountains at Brindavan Gardens",
            "Aromatic Devaraja Market & sandalwood crafts",
        ],
        "local_food": ["Mysore Pak", "Mysore Masala Dosa", "Chiroti", "Maddur Vada"],
        "popular_attractions": [
            {
                "name": "Mysore Palace (Amba Vilas)",
                "category": "historical",
                "description": "Opulent royal palace featuring stained glass, carved doors, and weekend lights.",
                "entry_fee": 100,
            },
            {
                "name": "Chamundi Hills",
                "category": "nature",
                "description": "Sacred hilltop viewpoint featuring a giant monolithic Nandi statue.",
                "entry_fee": 0,
            },
            {
                "name": "Brindavan Gardens",
                "category": "relaxation",
                "description": "Symmetrical terraced gardens below KRS Dam known for evening fountain shows.",
                "entry_fee": 50,
            },
            {
                "name": "Mysuru Zoo (Sri Chamarajendra)",
                "category": "nature",
                "description": "One of India's oldest and cleanest landscaped zoological gardens.",
                "entry_fee": 100,
            },
            {
                "name": "St. Philomena's Cathedral",
                "category": "historical",
                "description": "Neo-Gothic twin-spired cathedral inspired by Cologne Cathedral.",
                "entry_fee": 0,
            },
            {
                "name": "Karanji Lake & Butterfly Park",
                "category": "relaxation",
                "description": "Peaceful bird aviary and lakeside nature trail in the heart of Mysuru.",
                "entry_fee": 50,
            },
        ],
        "interesting_places": [
            "Devaraja Spice & Flower Market walk",
            "Jaganmohan Palace Art Gallery (Ravi Varma paintings)",
            "Railway Museum vintage locomotives",
            "Srirangapatna river island fort nearby",
        ],
    },
    "Visakhapatnam": {
        "name": "Visakhapatnam",
        "state": "Andhra Pradesh",
        "tagline": "Jewel of the East Coast: Golden Beaches, Hills & Caves",
        "description": (
            "Visakhapatnam (Vizag) uniquely pairs Bay of Bengal beaches and submarine museums "
            "with the lush Eastern Ghats, leading up to misty Araku Valley coffee plantations "
            "and limestone Borra Caves."
        ),
        "best_time": "October to March (Breezy coastal weather & misty Araku)",
        "weather_note": "Coastal tropical (20°C–31°C in winter).",
        "image": "images/visakhapatnam.svg",
        "tags": ["beaches", "nature", "adventure", "relaxation"],
        "avg_daily_cost": 2200,
        "highlights": [
            "Sunrise walk along Ramakrishna (RK) Beach",
            "Cable car ride up to Kailasagiri Hilltop Park",
            "INS Kurusura Submarine Museum right on the shore",
            "Scenic rail/road trip to Borra Caves & Araku Valley",
        ],
        "local_food": ["Bamboo Chicken (Araku)", "Andhra Fish Pulusu", "Pootharekulu", "Muri Mixture by the Beach"],
        "popular_attractions": [
            {
                "name": "RK Beach & Submarine Museum",
                "category": "beaches",
                "description": "Iconic coastal promenade featuring the decommissioned INS Kurusura submarine.",
                "entry_fee": 70,
            },
            {
                "name": "Kailasagiri Hill Park",
                "category": "relaxation",
                "description": "Hilltop garden overlooking the curved coastline, accessible via scenic ropeway.",
                "entry_fee": 100,
            },
            {
                "name": "Rushikonda Beach",
                "category": "beaches",
                "description": "Clean Blue Flag beach ideal for surfing, kayaking, and morning swims.",
                "entry_fee": 0,
            },
            {
                "name": "Borra Caves",
                "category": "adventure",
                "description": "Million-year-old illuminated limestone caves in the Ananthagiri hills.",
                "entry_fee": 80,
            },
            {
                "name": "Araku Valley Coffee Plantations",
                "category": "nature",
                "description": "Misty tribal valley famed for organic coffee estates and tribal museum.",
                "entry_fee": 40,
            },
            {
                "name": "Yarada Beach & Dolphin's Nose",
                "category": "nature",
                "description": "Secluded golden bay framed by lush headlands and a cliffside lighthouse.",
                "entry_fee": 30,
            },
        ],
        "interesting_places": [
            "TU-142 Aircraft Museum opposite RK Beach",
            "Simhachalam hilltop architectural temple",
            "Indira Gandhi Zoological Park coastal forest",
            "Thotlakonda ancient Buddhist hilltop ruins",
        ],
    },
}


class ResearchAgent:
    """
    Agent 1: Research Agent
    Researches a destination and returns curated overview, attractions,
    best time to visit, local foods, and hidden gems.
    """

    def __init__(self, catalog=None):
        self.name = "Research Agent"
        self.catalog = catalog if catalog is not None else DESTINATIONS_CATALOG

    def _find_destination_key(self, destination_name):
        """Case-insensitive match against known Indian destinations."""
        cleaned = (destination_name or "").strip().lower()
        # Handle common aliases
        aliases = {
            "vizag": "Visakhapatnam",
            "bangalore": "Bengaluru",
            "mysore": "Mysuru",
            "new delhi": "Delhi",
            "alleppey": "Kerala",
            "munnar": "Kerala",
        }
        if cleaned in aliases:
            return aliases[cleaned]

        for key in self.catalog:
            if key.lower() == cleaned or cleaned in key.lower():
                return key
        return None

    def research_destination(self, destination_name):
        """
        Return rich destination research data.
        Falls back gracefully with a general template if user enters a custom city.
        """
        matched_key = self._find_destination_key(destination_name)

        if matched_key:
            data = dict(self.catalog[matched_key])
            data["is_curated"] = True
            return data

        # Fallback profile if user types a custom Indian destination
        display_name = (destination_name or "India").strip().title()
        return {
            "name": display_name,
            "state": "India",
            "tagline": f"Custom Exploration Guide for {display_name}",
            "description": (
                f"{display_name} offers unique regional culture, local cuisine, and scenic "
                "landmarks. Below is an adaptable travel plan created by TripMate AI's "
                "rule-based multi-agent engine."
            ),
            "best_time": "October to March (Generally pleasant travel season across India)",
            "weather_note": "Check local regional forecast before packing.",
            "image": "images/delhi.jpg",
            "tags": ["nature", "historical", "food", "relaxation"],
            "avg_daily_cost": 2600,
            "highlights": [
                f"Central heritage landmarks and old town walk in {display_name}",
                f"Local culinary tasting and evening bazaar in {display_name}",
                "Scenic sunrise or sunset viewpoint nearby",
            ],
            "local_food": ["Regional Thali", "Local Street Snacks", "Traditional Sweets", "Masala Chai"],
            "popular_attractions": [
                {
                    "name": f"{display_name} Heritage Landmark",
                    "category": "historical",
                    "description": f"Iconic historical site showcasing the roots of {display_name}.",
                    "entry_fee": 50,
                },
                {
                    "name": f"{display_name} Central Park & Lake",
                    "category": "nature",
                    "description": "Popular green retreat for morning walks and relaxation.",
                    "entry_fee": 20,
                },
                {
                    "name": f"{display_name} Local Craft Bazaar",
                    "category": "food",
                    "description": "Lively market for regional handicrafts and authentic street food.",
                    "entry_fee": 0,
                },
                {
                    "name": f"{display_name} Scenic Viewpoint",
                    "category": "relaxation",
                    "description": "Best spot to enjoy sunset views and photography.",
                    "entry_fee": 0,
                },
            ],
            "interesting_places": [
                f"{display_name} City Museum",
                "Local morning market walk",
                "Sunset promenade or hill viewpoint",
            ],
            "is_curated": False,
        }
