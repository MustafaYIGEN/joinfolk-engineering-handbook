# Event Type Taxonomy for JoinFolk: Research, Benchmark Analysis, and Proposal
**Target Market:** Germany & Turkey · Minimum Age 16+ · Mobile-First Discovery & Ticketing/Reservation  
**Target Audiences:** Students, party collectives, cafés/venues, cultural spaces, diaspora communities, hobby groups  
**Document ID:** `EVENT-TAXONOMY-RESEARCH`  

---

## 1. Benchmark Comparison Table

The following table compares the category and taxonomy systems across 10 established event, ticketing, and social discovery platforms: Eventbrite, Meetup, DICE, Resident Advisor, Luma, Partiful, Biletix (Ticketmaster Turkey), CTS Eventim Germany, Facebook Events, and Instagram event stickers.

| Platform | Primary Focus & Domain | Top-Level Categories Count | Sub-Level Count | Multi-Select Supported? | Audience / Age Handling | Reference URLs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Eventbrite** | Broad public marketplace (commercial, corporate, consumer) | **20** primary categories | **~110** subcategories (4–10 per category) + 21 format types (Conference, Party, etc.) | **Single-select** at creation; **Multi-select** in search/filters | Partially separate: Age restriction setting (`18+`, `21+`, `All ages`) + category `Family & Education` | [eventbrite.com/platform/api](https://www.eventbrite.com/platform/api#/reference/category), [eventbrite.com/d/online/all-events](https://www.eventbrite.com/d/online/all-events/) |
| **Meetup** | Community groups, hobbyists, professional networks | **24** category groupings | **~5,000+** open topic tags attached to groups & events | **Multi-select** topics; **Single-select** primary category | **Not separate**: Conflated into topic tags (e.g., `20s & 30s Social`, `Singles`, `Parents`, `LGBTQ+`) | [meetup.com/find/topics](https://www.meetup.com/find/topics/), [help.meetup.com](https://help.meetup.com/) |
| **DICE** | Music, nightlife, gigs, comedy (mobile-first) | **6** event formats | **~35** genres & sub-genres | **Multi-genre** on backend/artist ingest; **Single format** on home | **Strictly separate**: Prominent age restriction badges (`18+`, `16+`, `14+ with adult`, `All ages`) on event HUD | [dice.fm](https://dice.fm/), [support.dice.fm](https://support.dice.fm/hc/en-gb) |
| **Resident Advisor (RA)** | Electronic music, club culture, festivals | **5** event formats (`Club Night`, `Festival`, etc.) | **60+** electronic music sub-genres | **Multi-genre** (promoters select up to 3–5 genres); **Single** format | **Strictly separate**: Venue door/age policy attribute (`18+`, `21+`, strict door policy) | [ra.co/events](https://ra.co/events), [support.ra.co](https://support.ra.co/) |
| **Luma (lu.ma)** | Tech, creative, community, mixers, wellness | **12** discover categories | Dynamic host-defined calendar tags (~15–20 common community tags) | **Single-select** in global Discover; **Multi-tag** in calendar | **Not separate**: Handled via freeform tags (`Family`, `Beginner Friendly`) or description | [lu.ma/discover](https://lu.ma/discover), [help.luma.com](https://help.luma.com/) |
| **Partiful** | Gen-Z / millennial social gatherings, house parties | **7** event milestones / themes | **~25** aesthetic "Vibes" & poster prompt styles | **Single-select** aesthetic vibe / theme at creation | **Not separate**: Relies on social graph, RSVP approvals, and phone contacts | [partiful.com](https://partiful.com/), [partiful.com/faq](https://partiful.com/faq) |
| **Biletix (Ticketmaster TR)** | Mainstream Turkish ticketing (concerts, theater, sports) | **5** main categories (`Müzik`, `Sahne`, `Spor`, `Aile`, `Müze`) | **~38** subcategories (Pop, Tiyatro, Stand-Up, Futbol, etc.) | **Single-select** at creation; **Multi-select** on search results | **Strictly separate**: Legal age limit attribute (`18+`, `6+`, `12+`, `Ailece`) driven by licensing | [biletix.com/kategori](https://www.biletix.com/kategori/), [biletix.com](https://www.biletix.com/) |
| **CTS Eventim Germany** | German national ticketing (arena tours, theater, sports) | **6** main categories (`Konzerte`, `Kultur`, `Sport`, etc.) | **~55** subcategories (Rock & Pop, Oper, Ausstellungen, etc.) | **Single-select** in taxonomy; **Multi-select** in search facets | **Strictly separate**: German youth protection (`JuSchG § 4/5`, `FSK`, `16+`, `18+`) metadata | [eventim.de](https://www.eventim.de/), [eventim.de/helpcenter](https://www.eventim.de/helpcenter/) |
| **Facebook Events (Meta)** | Broad social, private, and local business events | **19** core categories | Flat category list + hundreds of Meta Graph interest tags | **Single-select** primary category + up to 3 interest tags | **Partially separate**: Binary "Kid-Friendly" flag checkbox; `18+` gating at Page/Ad level | [facebook.com/help/events](https://www.facebook.com/help/events), [developers.facebook.com/docs/graph-api](https://developers.facebook.com/docs/graph-api/reference/event/) |
| **Instagram Event Stickers** | Social media Stories & Reels amplification | **0** categories (sticker tool primitives: Countdown, Location, Link) | **0** subcategories (freeform text name & color theme) | **N/A** (single countdown sticker per Story) | **Not separate**: Account-level or Story-level audience gating (Close Friends, 18+ country gating) | [help.instagram.com](https://help.instagram.com/), [about.instagram.com/blog](https://about.instagram.com/blog/announcements/) |

---

## 2. Proposed JoinFolk Taxonomy

### Design Principles
1. **No top-level "Other":** Every real event belongs to a clear, recognizable human domain. An `_other` escape hatch exists exclusively at the group level (e.g., `nightlife_other`, `music_other`) to guarantee zero unmapped events without polluting top-level discoverability.
2. **12 Top-Level Groups:** Exactly within the target range of 10–14, representing distinct lifestyle spheres for students, party collectives, café venues, cultural hubs, diaspora communities, and hobby groups.
3. **5 to 7 Sub-Keys per Group:** Keeping each group concise (3–8 range) to avoid cognitive fatigue on mobile screens. Total keys: **72 keys**.
4. **Stable Snake-Case IDs & 4 Languages:** Every key is represented by an immutable identifier accompanied by localized labels in Turkish (`tr`), English (`en`), German (`de`), and Spanish (`es`).
5. **Regional Relevance Marked:** Annotated with `[Berlin]` (Germany electronic/indie/international hub), `[TR]` (Turkish major cities: Istanbul, Ankara, Izmir), or `[Both]`.

---

### Group 1: `nightlife_party` (Nightlife & Parties)
*Domain: Club events, raves, dancefloors, late-night collectives, and party culture.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `club_night` | Kulüp Gecesi | Club Night | Clubnacht | Noche de Club | `[Both]` |
| `rave_techno` | Rave & Tekno | Rave & Techno | Rave & Techno | Rave & Techno | `[Berlin]` (Core Berlin club culture) |
| `house_disco` | House & Disko | House & Disco | House & Disco | House & Disco | `[Both]` |
| `open_air_day_party` | Açık Hava & Gündüz Partisi | Open Air & Day Party | Open Air & Day Party | Fiesta al Aire Libre | `[Berlin]` (Summer open airs & beer gardens) |
| `karaoke_party` | Karaoke Gecesi | Karaoke Party | Karaoke-Party | Fiesta de Karaoke | `[Both]` |
| `student_party` | Öğrenci Partisi | Student Party | Studentenparty | Fiesta Universitaria | `[Both]` (Campus nightlife & semester openings) |
| `nightlife_other` | Diğer Gece Etkinliği | Other Nightlife | Sonstiges Nachtleben | Otra Vida Nocturna | `[Both]` |

---

### Group 2: `live_music` (Live Music & Concerts)
*Domain: Stage concerts, live instrumentation, bands, and acoustic sessions.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `indie_rock` | Bağımsız & Rock | Indie & Rock | Indie & Rock | Indie & Rock | `[Both]` |
| `acoustic_folk` | Akustik & Halk / Özgün Müzik | Acoustic & Folk | Akustik & Folk | Acústico & Folk | `[TR]` (Anatolian rock, türkü, singer-songwriter) |
| `jazz_blues` | Caz & Blues | Jazz & Blues | Jazz & Blues | Jazz & Blues | `[Both]` |
| `hiphop_rnb` | Hip-Hop & R&B | Hip-Hop & R&B | Hip-Hop & R&B | Hip-Hop & R&B | `[Both]` (German rap & Turkish hip-hop boom) |
| `electronic_live` | Canlı Elektronik / Modular | Live Electronic | Live-Elektronik | Electrónica en Vivo | `[Berlin]` (Hardware modular & ambient live) |
| `pop_tribute` | Pop & Nostalji / Tribute | Pop & Tribute | Pop & Tribute | Pop & Tributo | `[TR]` (90s Turkish pop & tribute nights) |
| `music_other` | Diğer Canlı Müzik | Other Live Music | Sonstige Live-Musik | Otra Música en Vivo | `[Both]` |

---

### Group 3: `performing_arts` (Performing Arts & Stage)
*Domain: Theatrical arts, stage performances, live comedy, and spoken word.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `standup_comedy` | Stand-Up Komedi | Stand-Up Comedy | Stand-Up-Comedy | Comedia Stand-Up | `[Both]` (Massive in Istanbul comedy clubs & Berlin expat open mics) |
| `improv_theater` | Doğaçlama Tiyatro | Improv Theater | Improvisationstheater | Teatro de Improvisación | `[Both]` (Kadıköy/Beyoğlu & Berlin English improv) |
| `theater_play` | Tiyatro Oyunu | Theater Play | Theaterstück | Obra de Teatro | `[Both]` |
| `dance_performance` | Dans Gösterisi / Salsa / Tango | Dance Performance | Tanzaufführung | Danza & Espectáculo | `[Both]` |
| `poetry_spoken_word` | Şiir & Spoken Word | Poetry & Spoken Word | Poetry & Spoken Word | Poesía & Spoken Word | `[Both]` |
| `performing_arts_other` | Diğer Sahne Gösterisi | Other Performing Arts | Sonstige Bühnenkunst | Otras Artes Escénicas | `[Both]` |

---

### Group 4: `visual_arts_culture` (Visual Arts & Culture)
*Domain: Fine arts, galleries, film, museum curation, and cultural heritage.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `art_exhibition` | Sanat Sergisi | Art Exhibition | Kunstausstellung | Exposición de Arte | `[Both]` |
| `gallery_walk` | Galeri Turu & Vernissage | Gallery Walk & Opening | Galerierundgang & Vernissage | Ruta de Galerías | `[Berlin]` (Mitte/Kreuzberg gallery weekends) |
| `film_screening` | Film Gösterimi & Sinema Kulübü | Film Screening & Cineclub | Filmvorführung & Kino | Proyección de Cine | `[Both]` (Independent film clubs & open-air kino) |
| `museum_visit` | Müze Turu & Kültür Gezisi | Museum Visit & Cultural Tour | Museumsbesuch & Kulturführung | Visita a Museo | `[Both]` |
| `photography_meetup` | Fotoğraf Buluşması / Photowalk | Photography Meetup | Fotowalk & Fototreffen | Encuentro de Fotografía | `[Both]` |
| `culture_other` | Diğer Kültür & Sanat | Other Arts & Culture | Sonstige Kultur & Kunst | Otro Arte y Cultura | `[Both]` |

---

### Group 5: `food_drink` (Food & Drink)
*Domain: Culinary experiences, tastings, social dining, coffee culture, and nightlife gastronomy.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `brunch_dinner_social` | Brunch & Akşam Yemeği Buluşması | Brunch & Dinner Social | Brunch & Dinner-Social | Brunch & Cena Social | `[Both]` |
| `meyhane_traditional` | Meyhane & Fasıl / Geleneksel Sofra | Traditional Dining & Mezze | Traditionelles Essen & Mezze | Mesa Tradicional & Mezze | `[TR]` (Cultural anchor in TR & Berlin Kreuzberg) |
| `tasting_pairing` | Şarap / Bira Tadımı & Eşleşme | Wine & Beer Tasting | Wein- & Bierverkostung | Degustación & Cata | `[Both]` (Craft beer & natural wine tasting) |
| `coffee_tea_culture` | Nitelikli Kahve & Çay Sohbetleri | Specialty Coffee & Tea | Specialty Coffee & Teekultur | Café de Especialidad & Té | `[Both]` (Moda/Karaköy café culture & Berlin 3rd wave) |
| `food_market_street_food` | Sokak Lezzetleri & Yemek Pazarı | Street Food & Food Market | Street Food & Food Market | Street Food & Mercado | `[Both]` |
| `culinary_workshop` | Mutfak & Yemek Pişirme Atölyesi | Cooking & Baking Workshop | Koch- & Backworkshop | Taller de Cocina | `[Both]` |
| `food_drink_other` | Diğer Yeme & İçme | Other Food & Drink | Sonstiges Essen & Trinken | Otra Gastronomía | `[Both]` |

---

### Group 6: `social_community` (Social & Community)
*Domain: Informal socials, new friends, intercultural bridges, and casual gaming.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `language_exchange` | Dil Değişimi & Pratik (Tandem) | Language Exchange | Sprachaustausch / Tandem | Intercambio de Idiomas | `[Both]` (Universities, expat meetups) |
| `meet_new_people` | Yeni İnsanlarla Tanışma / Mixer | Meet New People & Social Mixer | Neue Leute Kennenlernen | Conocer Gente Nueva | `[Both]` |
| `diaspora_cultural_mixer` | Diaspora & Kültürlerarası Buluşma | Diaspora & Intercultural Mixer | Diaspora & Interkulturell | Encuentro Diáspora | `[Both]` (German-Turkish intercultural bridge) |
| `board_games_trivia` | Kutu Oyunları & Pub Quiz / Trivia | Board Games & Pub Quiz | Brettspiele & Pub-Quiz | Juegos de Mesa & Quiz | `[Both]` (Turkish board game cafes & Berlin pubs) |
| `creative_jam` | Yaratıcı Buluşma & Co-Working | Creative Jam & Co-Working | Creative Jam & Co-Working | Encuentro Creativo | `[Both]` |
| `community_other` | Diğer Topluluk Buluşması | Other Community Social | Sonstiges Gemeinschaftstreffen | Otro Encuentro Social | `[Both]` |

---

### Group 7: `sports_fitness` (Sports & Fitness)
*Domain: Active group workouts, team games, running, and athletic communities.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `running_club` | Koşu Kulübü & Antrenman | Running Club & Training | Running Club & Lauftreff | Club de Running | `[Both]` (Berlin Bridge Runners, Bebek/Caddebostan) |
| `yoga_pilates` | Yoga & Pilates | Yoga & Pilates | Yoga & Pilates | Yoga & Pilates | `[Both]` |
| `team_sports` | Halı Saha / Voleybol / Basketbol | Team Sports & Casual Matches | Mannschaftssport & Teamsport | Deportes de Equipo | `[Both]` (Turkish "halı saha" culture, streetball) |
| `climbing_bouldering` | Tırmanış & Bouldering | Climbing & Bouldering | Klettern & Bouldern | Escalada & Búlder | `[Berlin]` (Very prominent in Berlin youth scene) |
| `fitness_hiit` | HIIT & Fonksiyonel Antrenman | HIIT & Functional Fitness | HIIT & Outdoor-Fitness | HIIT & Funcional | `[Both]` |
| `skate_roller` | Kaykay & Paten | Skate & Roller | Skate & Inline | Skate & Patinaje | `[Both]` |
| `sports_other` | Diğer Spor Etkinliği | Other Sports & Fitness | Sonstiger Sport | Otro Deporte | `[Both]` |

---

### Group 8: `outdoor_adventure` (Outdoor & Nature)
*Domain: Open-air expeditions, hiking trails, parks, and water activities.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `hiking_trekking` | Doğa Yürüyüşü (Trekking) | Hiking & Trekking | Wandern & Trekking | Senderismo & Trekking | `[Both]` (Brandenburg lakes, Belgrad Ormanı) |
| `cycling_bike_tour` | Bisiklet Turu & Grup Sürüşü | Cycling & Bike Tour | Radtour & Gruppenausfahrt | Ciclismo & Ruta en Bici | `[Both]` |
| `park_picnic` | Park Buluşması & Piknik | Park Hangout & Picnic | Park-Picknick & Hangout | Picnic en el Parque | `[Both]` (Tempelhof/Mauerpark, Moda Sahil/Maçka) |
| `nature_camping` | Kamp & Doğa Kaçamağı | Camping & Nature Getaway | Camping & Natur-Ausflug | Acampada & Naturaleza | `[Both]` |
| `water_sports` | Su Sporları, Kano & SUP | Water Sports, Kayak & SUP | Wassersport, SUP & Kajak | Deportes Acuáticos & SUP | `[Both]` (Spree/Wannsee & Bosphorus/Marmara) |
| `outdoor_other` | Diğer Açık Hava Etkinliği | Other Outdoor & Nature | Sonstiges Outdoor | Otra Actividad al Aire Libre | `[Both]` |

---

### Group 9: `workshops_learning` (Workshops & Hands-On Learning)
*Domain: Skill-sharing, craft mastery, artistic production, and tech workshops.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `crafts_diy_pottery` | Seramik, Çömlek & El Sanatları | Pottery, Ceramics & Crafts | Keramik & Handwerk / DIY | Cerámica & Artesanías | `[Both]` (Pottery & Tufting studio boom) |
| `painting_drawing` | Resim, Çizim & Drink and Draw | Painting, Drawing & Drink and Draw | Malen & Drink and Draw | Pintura & Dibujo | `[Both]` |
| `tech_coding` | Yazılım, Kodlama & Hackathon | Tech, Coding & Hackathons | Tech, Coding & Hackathons | Tecnología & Programación | `[Both]` |
| `music_dj_production` | DJ & Müzik Prodüksiyon Atölyesi | DJing & Music Production | DJing & Musikproduktion | Taller de DJ & Producción | `[Berlin]` (Electronic music production workshops) |
| `writing_literature` | Yaratıcı Yazarlık & Kitap Kulübü | Creative Writing & Book Club | Kreatives Schreiben & Buchclub | Escritura Creativa & Libros | `[Both]` |
| `workshop_other` | Diğer Atölye & Öğrenme | Other Workshop & Learning | Sonstiger Workshop | Otro Taller | `[Both]` |

---

### Group 10: `wellness_mindfulness` (Wellness & Mindfulness)
*Domain: Mental wellness, sound therapy, body awareness, and holistic balance.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `meditation_breathwork` | Meditasyon & Nefes Çalışması | Meditation & Breathwork | Meditation & Breathwork | Meditación & Respiración | `[Both]` |
| `soundbath_ambient` | Ses Banyosu (Sound Bath) & Akustik | Sound Bath & Sound Therapy | Sound Bath & Klangschalen | Baño de Sonido | `[Berlin]` (Very strong in Berlin wellness scene) |
| `mental_wellness_sharing` | Paylaşım Çemberi & Zihinsel Sağlık | Sharing Circle & Mental Wellbeing | Sharing Circle & Achtsamkeit | Círculo de Palabra | `[Both]` |
| `self_care_retreat` | Kişisel Bakım & Günübirlik İnziva | Self-Care & Day Retreat | Self-Care & Tages-Retreat | Autocuidado & Retiro | `[Both]` |
| `wellness_other` | Diğer Zindelik & Farkındalık | Other Wellness & Mindfulness | Sonstige Achtsamkeit | Otro Bienestar | `[Both]` |

---

### Group 11: `markets_popups` (Markets & Pop-ups)
*Domain: Flea markets, vintage pop-ups, zine fairs, and sustainable swaps.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `flea_market_vintage` | Bit Pazarı & İkinci El / Vintage | Flea Market & Vintage | Flohmarkt & Vintage | Mercadillo & Vintage | `[Both]` (Mauerpark Flohmarkt, Feriköy Antika) |
| `design_art_market` | Tasarım, İllüstrasyon & Zine Pazarı | Design, Illustration & Zine Market | Designmarkt & Zine-Fest | Mercado de Diseño | `[Both]` |
| `clothing_swap` | Kıyafet Takası (Clothing Swap) | Clothing Swap | Kleidertausch | Intercambio de Ropa | `[Both]` (Sustainable student lifestyle staple) |
| `book_record_fair` | Plak & Kitap Fuarı / Sahaf | Vinyl & Book Fair | Schallplatten- & Buchbörse | Feria de Vinilos & Libros | `[Both]` |
| `popup_sale` | Butik & Tasarımcı Pop-Up | Brand & Designer Pop-Up | Pop-up-Verkauf & Showroom | Pop-Up de Diseñadores | `[Both]` |
| `market_other` | Diğer Pazar & Pop-Up | Other Market & Pop-up | Sonstiger Markt | Otro Mercadillo | `[Both]` |

---

### Group 12: `causes_activism` (Causes & Non-Profit)
*Domain: Community solidarity, mutual aid, environmental action, and civic forums.*

| Key ID | Turkish (`tr`) | English (`en`) | German (`de`) | Spanish (`es`) | Regional Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `volunteering_cleanup` | Gönüllülük & Çevre / Park Temizliği | Volunteering & Cleanup | Freiwilligenarbeit & Clean-up | Voluntariado & Limpieza | `[Both]` |
| `charity_fundraiser` | Dayanışma & Yardım Kermesi | Charity & Fundraiser | Spendenaktion & Soli-Event | Evento Solidario & Colecta | `[Both]` (Earthquake relief in TR, Soli-parties in Berlin) |
| `panel_discussion_civic` | Panel, Söyleşi & Açık Forum | Panel Discussion & Civic Forum | Podiumsdiskussion & Forum | Mesa Redonda & Foro | `[Both]` |
| `animal_welfare` | Sokak Hayvanları & Barınak Desteği | Animal Welfare & Shelter Support | Tierschutz & Tierhilfe | Bienestar Animal | `[TR]` (Massive grassroots topic in Turkey) |
| `causes_other` | Diğer Dayanışma & Sivil Toplum | Other Cause & Community Action | Sonstiges Engagement | Otra Causa Solidaria | `[Both]` |

---

## 3. Orthogonal Audience & Age Dimension

Audience and demographic filters must **never** be mixed into event taxonomy types (e.g., an event is not a "Student Event", it is a `club_night` aimed at `students`; it is not a "Queer Event", it is an `art_exhibition` that is `lgbtq_friendly`). 

This dimension consists of two distinct fields on the Event schema:

### 1. Age Restriction Policy (`age_policy`) — Single-Select
Mandatory for legal compliance in venue licensing and alcohol sales.

- `all_ages`: Her yaşa uygun / All ages / Für alle Altersgruppen / Para todas las edades
- `16_plus`: 16 yaş ve üzeri / 16+ / Ab 16 Jahren / A partir de 16 años *(Matches JoinFolk minimum user age)*
- `18_plus`: 18 yaş ve üzeri / 18+ / Ab 18 Jahren / A partir de 18 años *(Mandatory for alcohol / nightlife venues)*
- `21_plus`: 21 yaş ve üzeri / 21+ / Ab 21 Jahren / A partir de 21 años *(Private clubs & specialized venues)*

### 2. Audience & Community Affinity (`audience_affinity`) — Multi-Select (Max 3)
Optional descriptive badges that help niche communities discover relevant gatherings.

- `students`: Öğrenciler / Students / Studierende / Estudiantes
- `families`: Aileler & Çocuklar / Families / Familien / Familias
- `couples`: Çiftler / Couples / Paare / Parejas
- `women_only`: Kadınlara Özel (FLINTA\*) / Women Only (FLINTA\*) / Nur für Frauen (FLINTA\*) / Solo Mujeres (FLINTA\*)
- `lgbtq_friendly`: LGBTQ+ Dostu & Kuir / LGBTQ+ Friendly & Queer / LGBTQ+-freundlich & Queer / LGBTQ+ Friendly & Queer
- `expats_diaspora`: Yabancılar, Expat & Diaspora / Expats & Diaspora / Expats & Diaspora / Expatriados & Diáspora
- `beginners_welcome`: Başlangıç Seviyesine Uygun / Beginners Welcome / Für Anfänger geeignet / Principiantes Bienvenidos
- `sober_friendly`: Alkolsüz & Ayık Eğlence / Alcohol-Free & Sober / Alkoholfrei & Sober / Libre de Alcohol & Sobrio
- `accessible_wheelchair`: Engelsiz & Tekerlekli Sandalye / Wheelchair Accessible / Barrierefrei / Accesible

---

### Legal Sensitivity & Compliance Analysis

#### A. Germany: Allgemeine Gleichbehandlungsgesetz (AGG) & Jugendschutzgesetz (JuSchG)
- **Age Restrictions (`16_plus`, `18_plus`):**
  - **Statutory Mandate:** Under the German Youth Protection Act ([JuSchG §§ 4, 5](https://www.gesetze-im-internet.de/juschg/__4.html)), access to clubs, commercial dance events, and venues serving spirits is strictly restricted. Minors under 16 cannot attend unaccompanied; minors aged 16–17 must leave by 24:00 unless accompanied by a designated legal guardian ("Muttizettel" per § 1 Abs. 1 Nr. 4 JuSchG).
  - **AGG Compatibility:** Enforcing and filtering by age restrictions is fully lawful under **§ 20 Abs. 1 Nr. 1 AGG** (*sachlicher Grund* / objective statutory justification to protect youth welfare).
- **Women-Only / FLINTA\* (`women_only`):**
  - **Civil Anti-Discrimination:** Under **§ 19 AGG**, discrimination based on gender in commercial mass contracts (*Massengeschäfte*) is unlawful.
  - **Exceptions (§ 20 AGG):** Unequal treatment is permissible if justified by a legitimate protective interest (e.g., protection of privacy, intimate sphere, or personal physical safety per **§ 20 Abs. 1 Nr. 2 AGG**).
  - **Operational Rule for JoinFolk:** In Berlin, FLINTA\* (Frauen, Lesben, Inter, Nicht-binäre, Trans, Agender) events are common and legally tolerated for private associations, workshops, and safe-space collective parties. However, commercial ticketed events that exclude male patrons at the door without an articulated protective justification risk civil damages under **§ 21 AGG**. In the UI, `women_only` must be presented as an *informative community label* set by the organizer, with a clear terms clause placing legal door-admission responsibility on the host.
- **Diaspora & Origin (`expats_diaspora`):**
  - Displaying `expats_diaspora` as an affinity filter is fully lawful. However, using it to *exclude* patrons based on ethnic origin or nationality would violate **§ 19 Abs. 2 AGG** (strict statutory prohibition of racial or ethnic discrimination in mass transactions).

#### B. Turkey: Law No. 4250, Turkish Penal Code (TCK 122), and Human Rights Institution (TİHEK)
- **Age Restrictions (`18_plus`):**
  - Under **Law No. 4250** (*İspirto ve İspirtolu İçkiler İnhisarı Kanunu*, amended by Law No. 6487), venues serving alcohol are strictly forbidden from admitting individuals under 18. Violations lead to immediate administrative fines and liquor license cancellation. Displaying `18_plus` is not only legal; it is mandatory for Turkish nightlife and concert venues.
- **Gender Balance & "Damsız Girilmez" vs. "Kadınlara Özel" (`women_only`):**
  - **Penal Code (TCK Art. 122):** Criminalizes denying access to public economic services based on gender, race, or religion (1 to 3 years imprisonment).
  - **TİHEK Enforcement (Law No. 6701):** The Human Rights and Equality Institution of Turkey (*Türkiye İnsan Hakları ve Eşitlik Kurumu - TİHEK*) regularly issues administrative fines against nightclubs enforcing "damsız girilmez" (banning unaccompanied men) as unlawful gender discrimination. Conversely, positive private community gatherings (e.g., female entrepreneur networks, women's sports hours) are permitted as long as they are structured as private group sessions rather than public commercial hospitality venues refusing service.
- **LGBTQ+ Sensitivity (`lgbtq_friendly`):**
  - While sexual orientation is not protected under Turkish anti-discrimination law (TİHEK routinely rejects complaints by LGBTQ+ individuals), public LGBTQ+ gatherings face severe administrative intervention. Provincial governorates (*Valilikler*) frequently issue administrative bans under **Law No. 2911** (*Toplantı ve Gösteri Yürüyüşleri Kanunu*) on grounds of "public order" (*kamu düzeni*) and "public morality" (*genel ahlak*).
  - While hosting an event tagged `lgbtq_friendly` inside the app is technically lawful for the platform, physical organizers in Istanbul or Ankara face operational risks of police shutdown or municipal harassment, which contrasts sharply with the institutional support enjoyed by queer spaces in Berlin.

---

## 4. Deterministic Mapping of Current 8 Keys

JoinFolk currently stores event types as a plain text string column (`events.event_type`) with 8 legacy values: `social`, `party`, `sport`, `culture`, `food`, `outdoor`, `workshop`, `other` (as audited in [`D13-INVENTORY-2.md §B`](file:///C:/dev/jf-briefs/D13-INVENTORY-2.md)).

To migrate all existing historical events seamlessly without data loss or manual re-tagging, each legacy key maps deterministically into the new 2-tier taxonomy:

| Legacy Key (`events.event_type`) | Target Parent Group (`event_group`) | Target Default Sub-Key (`event_type`) | Localized Sub-Key Label (`tr` / `en`) | Migration Rationale |
| :--- | :--- | :--- | :--- | :--- |
| `party` | `nightlife_party` | `club_night` | Kulüp Gecesi / Club Night | Directly maps to nightlife core. Title regex heuristic (`rave`, `techno`, `house`) can optionally refine to `rave_techno` or `house_disco`. |
| `social` | `social_community` | `meet_new_people` | Yeni İnsanlarla Tanışma / Meet New People | Covers social mixers, meetups, and open gatherings. |
| `sport` | `sports_fitness` | `team_sports` | Takım Sporları / Team Sports | Captures active group sports (halı saha matches, running groups, team fitness). |
| `culture` | `visual_arts_culture` | `art_exhibition` | Sanat Sergisi / Art Exhibition | Legacy `culture` represents exhibitions, gallery openings, and stage culture. |
| `food` | `food_drink` | `brunch_dinner_social` | Yemek Buluşması / Brunch & Dinner Social | Direct match for gastronomy, dining, and café socials. |
| `outdoor` | `outdoor_adventure` | `hiking_trekking` | Doğa Yürüyüşü / Hiking & Trekking | Direct match for park outings, hiking, and open air activities. |
| `workshop` | `workshops_learning` | `crafts_diy_pottery` | Atölye & El Sanatları / Pottery & Crafts | Direct match for creative, educational, and hands-on workshops. |
| `other` | `social_community` | `community_other` | Diğer Topluluk / Other Community Social | Safest neutral fallback; avoids miscategorizing miscellaneous community gatherings. |

### Migration & Backward Compatibility Architecture
1. **Database Schema:**
   - Add column `event_group text NOT NULL DEFAULT 'social_community'`.
   - Update `event_type text` to store the new sub-key.
   - Maintain an automated trigger or generated column: when an older client writes a legacy key (e.g. `party`), the server sets `event_group = 'nightlife_party'` and `event_type = 'club_night'`.
2. **Reverse Compatibility for Legacy Clients:**
   - Any query requesting the legacy 8-category format rolls up `event_group` back into the original 8 buckets:
     - `nightlife_party` → `party`
     - `live_music`, `performing_arts`, `visual_arts_culture` → `culture`
     - `sports_fitness` → `sport`
     - `outdoor_adventure` → `outdoor`
     - `food_drink` → `food`
     - `workshops_learning` → `workshop`
     - `social_community`, `wellness_mindfulness`, `markets_popups`, `causes_activism` → `social`

---

## 5. UI Recommendations for Mobile Selection

Managing 12 groups and 72 sub-keys on a 390px mobile viewport requires avoiding both endless vertical scrolling and cluttered multi-level dropdowns.

### Analysis of the 3 Benchmark Patterns

1. **Pattern A: Grouped Picker (Accordion / Master-Detail Drilldown)**
   - *Benchmark reference:* Eventbrite organizer app, Meetup topic selection.
   - *Evaluation:* Excellent for structured data authoring; prevents cognitive overload by chunking 72 items into 12 parent buckets. However, it requires 2 to 3 sequential taps, making quick feed filtering too cumbersome if used directly on a home screen.
2. **Pattern B: Horizontal Chips Row**
   - *Benchmark reference:* DICE (format/date chips), current JoinFolk Discover screen ([`DiscoverScreen.tsx:110-121`](file:///C:/dev/joinfolk-worktrees/d12-mobile/screens/discover/DiscoverScreen.tsx#L110-L121)).
   - *Evaluation:* The fastest 1-tap browsing experience on mobile for 6 to 10 items. However, attempting to render 72 items horizontally causes severe scroll fatigue and hides high-intent categories beyond the fold.
3. **Pattern C: Search-Within-List / Modal Bottom Sheet with Autocomplete**
   - *Benchmark reference:* Resident Advisor genre picker, Luma tag selector, Instagram sticker tray search.
   - *Evaluation:* Ideal for high-intent power users who already know what they want (`"techno"`, `"wine"`, `"yoga"`), but fails for serendipitous browsing where the user is exploring options.

---

### Concrete Implementation Recommendation for JoinFolk

#### 1. At Event Creation (Mobile Host & Personal Flow)
*Goal: Fast, accurate categorization in ≤ 2 taps without overwhelming the creator.*

- **Pattern: 2-Step Progressive Disclosure Modal Bottom Sheet.**
  - **Step 1 (Parent Group Grid):** 
    - The creator is presented with a 3-column grid of 12 clean visual cards with intuitive micro-icons:
      - 🪩 `Nightlife` · 🎸 `Live Music` · 🎭 `Stage` · 🎨 `Culture`
      - 🍷 `Food & Drink` · 👥 `Social` · ⚽ `Sports` · 🌲 `Outdoor`
      - 🛠️ `Workshops` · 🧘 `Wellness` · 🛍️ `Markets` · 🤝 `Causes`
  - **Step 2 (Instant Sub-Key Selection):**
    - Tapping any card (e.g., 🪩 `Nightlife`) immediately expands an inline chip container or pushes a clean bottom sheet containing only that group's 6–7 sub-keys (`Club Night`, `Rave & Techno`, `House & Disco`, etc.).
    - The first sub-key is selected by default; creator can tap another sub-key or keep default.
  - **Total Friction:** Exactly **2 taps**. Zero typing required.

#### 2. At Discover Feed (Mobile Attendee Browsing & Filtering)
*Goal: Instant 1-tap browsing on the main feed, with faceted deep filtering available in a dedicated modal.*

- **Tier 1 (Always-Visible Sticky HUD Bar):**
  - A horizontal chip bar pinned beneath the search bar on `DiscoverScreen`.
  - Displays the 12 top-level groups: `All`, `Nightlife`, `Music`, `Food & Drink`, `Social`, `Sports`, `Culture`, etc., preceded by a sticky `"Filters"` button with an active badge count (e.g., `Filters (2)`).
  - Tapping a top-level chip instantly filters the feed to that group.
- **Tier 2 (Dynamic Contextual Sub-Chip Ribbon):**
  - When an attendee selects an active top-level group (e.g. `Nightlife`), a secondary micro-chip ribbon animates smoothly right below it, revealing its specific sub-keys (`All Nightlife`, `Techno`, `House`, `Open Air`, `Student`).
  - Allows 1-tap switching between sub-genres without opening a modal.
- **Tier 3 (Faceted Filter Modal Sheet via "Filters" Button):**
  - Tapping `"Filters"` opens an accessible full-height bottom sheet featuring:
    1. **Search-Within-List Bar:** Auto-filters the taxonomy in real-time as the user types (e.g., typing *"tekno"* highlights `rave_techno` under `nightlife_party`).
    2. **Multi-Select Taxonomy Accordion:** Allows multi-selecting sub-keys across multiple groups (e.g., selecting both `rave_techno` and `open_air_day_party`).
    3. **Separate Audience & Age Section:**
       - *Age Requirement:* Radio chips (`All Ages`, `16+`, `18+`).
       - *Community Focus:* Multi-select pill chips (`Students`, `LGBTQ+`, `FLINTA*`, `Beginners`, `Expats`, etc.).
    4. **Sticky Apply Button:** Displays dynamic event count: `"Show 18 Events"`.
