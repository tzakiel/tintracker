# Brand Rules for Speak-Easy Title Classification

This file is the canonical source for brand abbreviations, non-obvious brand facts, pipe signals,
and misassignment guards used when classifying Speak-Easy.Club listings into `blend_cache.json`.

Update this file whenever a new brand rule or correction is learned during a `/process-unmatched` session.

---

## Brand Abbreviations

| Abbreviation | Full brand name |
|---|---|
| SG | Samuel Gawith |
| GH / G&H / G.H. | Gawith, Hoggarth & Co. |
| C&D / CD | Cornell & Diehl |
| GLP / GL Pease | G.L. Pease |
| HH (standalone) | Hearth & Home — BUT "HH [blend]" as a prefix almost always means Mac Baren HH (see Mac Baren HH section) |
| MB / MacB / MacBaren | Mac Baren |
| HU | HU Tobacco (German) |
| DSK | Orlik Dark Strong Kentucky (brand: Orlik) |
| FVF | Samuel Gawith Full Virginia Flake |
| SJF | Samuel Gawith St. James Flake |
| ODF (standalone) | Hearth & Home Old Dark Fired |
| HH ODF / MB ODF | Mac Baren HH Old Dark Fired |
| CRF | Cornell & Diehl Carolina Red Flake |
| Cap Blue / Cap Yellow | Mac Baren, blend = "Capstan Blue" / "Capstan Yellow" (keep full "Capstan [color]" as blend name) |
| KC Flake | Samuel Gawith Kendal Cream Flake |
| BS Flake | Samuel Gawith Brown Sugar Flake |
| WCC / W.C. | Watch City |
| McC | McClelland |
| OGS | Orlik Golden Sliced |
| LTF | Peter Stokkebye Luxury Twist Flake |
| LNF | Peter Stokkebye Luxury Navy Flake |
| SPC PP | Seattle Pipe Club Plum Pudding (see Seattle Pipe Club Brand Separation) |
| GdO Flake | Savinelli Giubileo d'Oro Flake (confidence 0.78) |
| KBV | Ken Byron Ventures |
| NM403 | Newminster No. 403 |
| AJ's VaPer | Hearth & Home AJ's VaPer |
| LGF | Reiner Long Golden Flake (brand: Reiner, blend: Long Golden Flake) |
| MM 965 / MM965 | Dunhill My Mixture No. 965 (canonical blend name; alias exists) |
| PS-84 / No. 84 | Peter Stokkebye Turkish Export |

---

## Mac Baren HH Line

"HH [blend]" as a blend prefix means Mac Baren, not Hearth & Home. This applies to any blend — known or new. Examples: HH Acadian Perique, HH Old Dark Fired, HH Mature Virginia, HH Burley Flake, HH Bold Kentucky, HH Vintage Syrian, HH Rustica, HH Latakia Flake, HH Old Dark Fired Plug Cut — and any future "HH Whatever". Extract brand as "Mac Baren" and keep the full "HH …" as the blend name.

Note: "H&H Anniversary Flake" = Hearth & Home (not Mac Baren). "HH Anniversary Kake" (Kake spelling) = Mac Baren.

---

## Learned Blend Nicknames

| Title shorthand | Brand | Canonical blend name |
|---|---|---|
| "Phantom Cake" | Sutliff | No. 6 Phantom |
| "Annie Kake" | Hearth & Home | Anniversary Cake |
| "Semois" (any) | Tabac Manil | La Brumeuse |
| "Va Slices" without brand | Sutliff | Virginia Slices |
| "Rustica" alone | Mac Baren | HH Rustica (0.65 confidence; could also be SG Rustica Flake) |
| "SPC PP Special Res." | Seattle Pipe Club | Plum Pudding Special Reserve |
| "Oaks original English" | McClelland | 3 Oaks Original Blend |
| "Reiner Golden" | Reiner | Blend No. 71 |
| "GH Best Brown Flake" / "Best Brown" | Gawith, Hoggarth & Co. | Best Brown Flake |

---

## Non-obvious Brands

### Tobacco brands that look like something else

- **Chacom** — French pipe brand that ALSO makes tobacco; blend: "Saint Claude" (50g tin)
- **Savinelli** — primarily pipes but ALSO makes tobacco; blends: "Brunello Flake", anniversary blends. Do NOT mark as pipe when a blend name is present.
- **Missouri Meerschaum** — cob pipe brand that ALSO makes tobacco; blend: "Orchard Mist"
- **Brebbia** — Italian pipe AND tobacco brand; blend: "Balkan (Mixture No. 10)"
- **Per Jensen** — Danish tobacco brand (NOT just pipes); "Port Guardian" etc. are tobacco blends
- **Boswell** — Pennsylvania pipe shop; house blends sold in ~30g bags: "Cherry Smash", "Penn Dutch Treat", "Sweet and Mild", "Christmas Cookie"
- **Warped** — cigar/pipe tobacco brand; "The Haunting" is a pipe tobacco blend

### Small / private-label US brands

- **Cascadia** — tobacco brand; blend: "Campsite" etc.
- **Bufflehead** — tobacco brand; blend: "Bufflehead Decoy"
- **Ravenwood** — US tobacco brand; LOTR-themed blends: "Hobbit's Leaf", "Gates of Argonath", "Frog Morton's Chalet"; also makes "Eleventh Day of Christmas"
- **Emerson Southern Forged** — US small-batch blender (Jim Steffey); blends: "Abercastle", "Aberdeen", "Thomas' Blend"
- **Ken Byron Ventures (KBV)** — US brand; whimsical blend names: "Mr. Christian's…", "Byronic Fragments", "B. Frog's…", "King's Ransom", "Live Wire", "VEO", "Dungeon Meister", "Full Metal Balkanist", "Myrkwood", "Notorious", "River of Deceit", "Verge Engine Overdrive"; "Hellstar" series = KBV. NOT Kohlhase, Kopp & Voss.
- **Mike & Russ** — collaborative blenders; blend: "The Mind Meld Virginia/Perique"
- **Rivertown Tobacco Works** — US bulk/house blend brand; blends: "Crimson Shadow", "Mystic Moor"
- **Two Friends** — collaboration brand (C&D + GLP founders); blend: "Redwood"
- **Low Country** — retail brand blended by Cornell & Diehl; blends: "Waccamaw", "Santee", "Cooper"
- **PCCA** — Pipe Collector's Club of America; blend: "Full Balkan Reserve" (mfg by McClelland); discontinued/collectible
- **Synjeco** — tobacco brand; blends: "Bad Nun", "Bad Nun II"
- **Ole Shenandoah** — tobacco brand; blend: "Appalachian Berry"
- **Cult** — tobacco brand; blend: "Abacus"
- **Strauss** — tobacco brand; blend: "Sleepy Hollow"
- **Whitehall** — brand and blend name are identical ("Whitehall")
- **Briarshire** — small-batch brand (blended by Ravenwood Fine Provisions, sold via TinBids / pipe shows); blend: "Benedictine Abbey"

### Shop house blends

- **Watch City** — blends: "Rouxgaroux", "Simply Red", "Old Black Magic", "Strange Magic", "Deluxe Crumb Cut", "Rhythm and Blues", "Mistletoe Jam", "Old Dominion", "Bostonian Rhapsody", "Flake #558"
- **Country Squire** — Mississippi pipe shop; house blends: "Old Toby", "Faulkner Flake"
- **Seattle Pipe Club** — also makes: "Plum Pudding Special Reserve". Classify SPC listings with brand `Seattle Pipe Club` and the plain blend name (no "SPC " prefix). `consolidate.py` handles the manufacturer split and adds the prefix — see Seattle Pipe Club Brand Separation below.
- **L.J. Peretti** — Boston tobacconist; house blends include "Thanksgiving Day"
- **Robert Lewis** — London tobacconist; blend: "Tree Mixture"
- **F & K** — St. Louis private-label brand (founded 1926); blend: "Lancer Slices"
- **SHPC** — Sherlock Holmes Pipe Club (of Boston); club blend "Great Hiatus" (English mixture, made by Pipes & Cigars / Russ Ouellette). Brand = "SHPC" per TobaccoReviews.
- **Smokers' Haven** — always spelled `Smokers' Haven` (user confirmed 2026-12-12); never "Smoker's Haven" or "Smokers Haven" (brand aliases exist for both). "Germain's Smoker's Haven …" titles are Smokers' Haven. Blends: "In-B-Tween Mixture", "Cognac Blend" (not "Cognac"), "Exotique Mixture" (not "Exotique"), "Our Best Blend", "20th Anniversary Mixture", "65th Anniversary Flake", "Krumble Kake", "Select Mixture".

### German / European brands

- **Solani** — German brand (Rudiger L. Will); numbered blends: 656 (Aged Burley Flake), 660 (Silver Flake), 663 (Va and Perique → blend name = "663"); named: White & Black, Red Label, Blue Label
- **Reiner** — German brand (Rudiger L. Will); Blend No. 71 = Long Golden Flake; Blend No. 25 = aromatic
- **John Aylesbury** — German collective; blends: Sir John's Flake Virginia, Classic Flake, Dragon Flake
- **HU Tobacco** — German brand; blends: "Flanagan", "Aus den Krater" series. NOT Hermit Umbra.
- **Peter Heinrichs** — German brand; blend: "Curly Block" (confirmed NOT Wessex)
- **Troost** — Dutch tobacco brand; blend: "Aromatic Cavendish"
- **Arango** — importer/distributor; "Balkan Supreme" = Arango Balkan Supreme
- **Bengal Slices** — brand = "Sutliff", blend = "Bengal Slices"; blended by Sutliff (NOT a standalone brand, NOT Sobranie/Standard Tobacco Co.)

### Specific brand notes

- **Cornell & Diehl** — also makes: "From Beyond", "Palmetto Balkan", "Pirate Kake", "Corn Cob Pipe and a Button Nose", "Epiphany", "Golden Days of Yore", "Joie de Vivre", "Bow Legged Bear", "Bijou", "Tom Eltang Virginia", "Eight State Burley", "Speakeasy Navy Blend", "Two Friends English Chocolate". **Oak Alley is C&D, NOT G.L. Pease.**
- **G.L. Pease** — also makes: "Caravan", "JackKnife Plug", "Lagonda", "Odyssey", "Robusto", "Quiet Nights", "25th Anniversary", "Ashbury", "Union Square", "Triple Play", "Sixpence", "Embarcadero", "Fillmore", "Temple Bar", "Key Largo", "Cumberland", "Abingdon", "Westminster", "Speakeasy", "Charing Cross", "Vieux Carré". **"Star of the East" → Cornell & Diehl, NOT G.L. Pease (user confirmed 2026-07-19).** **"Tilbury" → Esoterica Tilbury, NOT G.L. Pease.**
- **Hearth & Home** — also makes: "Viprati", "Pure Virginia", "Burley Flake", "Acadian", "RO Acadian English", "RO Acadian VaPer"
- **Mac Baren** — also makes: "HH Anniversary Kake", "Capstan Blue", "Capstan Yellow", "Navy Flake", "Pure Virginia", "Mixture Scottish Blend", "Brunello Flake", "Presbyterian Mixture", "Presbyterian Ordained", "St. Bruno Ready Rubbed", "St. Bruno Flake". Capstan blends: brand = "Mac Baren", blend = "Capstan Blue" or "Capstan Yellow" (full blend name, not just color).
- **Samuel Gawith** — also makes: "Hansom Flake" (correct spelling, not "Hansome"), "Balkan Flake", "Bothy Flake", "Chocolate Flake", "Commonwealth", "Perfection", "Best Brown Flake", "SJ Plug", "Skiff Mixture", "Navy Flake"
- **Gawith, Hoggarth & Co.** — also makes: "Curly Cut Deluxe", "Rum Twist Rope", "Whiskey Rope", "Brown Slice", "Dark Plug", "Grasmere Flake", "Latakie Medium Cut", "Rich Dark Honeydew", "Revor Plug", "Sliced Brown Twist". **"Louisiana Flake" → canonical blend name is "LA Flake"** (GH's own abbreviation); the Burnt Ends variant = **"LA Flake Burnt Ends"** (not "Louisiana Flake Burnt Ends").
- **McClelland** — also makes: "Navy Cavendish", "No. 27", "2015", "Tudor Castle", "Blackwoods Flake", "St. James Woods", "No. 24 Ribbon", "3 Oaks Original Blend", "3 Oaks Syrian", "Stave Aged", "Tawny Flake", "Virginia Woods", "Dominican Glory", "Christmas Cheer", "Dark Star", "Beacon Extra", "Balkan Blue". brand=McClelland for all "3 Oaks" variants; do NOT use "3 Oaks" as the brand. "3 Oaks English Blend" is NOT a separate blend — it's the same product as "3 Oaks Original Blend" (McClelland's Grand Orientals-adjacent English-style Virginia/Latakia blend); always normalize to "3 Oaks Original Blend". "Blue Mountain" (2011-era name, later renamed "Balkan Blue") is kept as its OWN blend entry, separate from "Balkan Blue" — do not merge (user confirmed 2026-07-04). "UPCA Traveler" → blend "Traveler" (UPCA club series).
- **McClelland bulk numbers** — bulk blends are titled by number (often "#2010", "#5100"); expand to the full canonical name: **2010 → "2010 Classic Virginia"**, **5100 → "5100 Red Cake"** (alias "5100" exists). Also makes **"Grey Havens"** (Craftsbury Collection; Virginia/white Burley/Perique — a real McClelland blend despite the Tolkien name, NOT Ravenwood).
- **Bell's** — vintage brand for **Three Nuns** (created 1890s by J & F Bell, Glasgow; later Imperial/Ogden's). Kept as its OWN brand entry, separate from **Mac Baren | Three Nuns** (Mac Baren has made it since the 2013 US reintroduction, with a changed recipe: VaPer → Va + dark-fired Kentucky). A vintage/"BELLS"-titled Three Nuns tin → brand `Bell's`; a modern one → brand `Mac Baren`.
- **Brigham** — Canadian pipe brand that ALSO makes tobacco (blended in Germany); blend: **"Klondike Gold"** (Virginia flake). Do not mark as pipe when a blend name is present.
- **Peter Stokkebye** — numbered PS bulk range; **No. 84 / PS-84 = "Turkish Export"** (Turkish Samsun + Virginia).
- **McClelland club blends** — carry the club prefix in the blend name, like the existing `CPCC Rich Virginia Ribbon`. **CORPS** = Conclave of Richmond Pipe Smokers (e.g. "CORPS 15th Anniversary", "CORPS 22nd Anniversary", "CORPS Vanilla Ice", "CORPS Quantum"); brand stays `McClelland`. **PCCA** and **CPCC** follow the same pattern.
- **McClelland numbered bulk, named forms** — **2010 → "2010 Classic Virginia"**, **2015 → "2015 Virginia Perique Flake"**, **5100 → "5100 Red Cake"**. Never leave a bare number as the blend name; canonical always carries the name (cf. "2020 Matured Cake", "No. 2035 Dark Navy Flake").
- **John Middleton** — US brand (King of Prussia, PA; est. 1856). Makes **"Carter Hall"** (bought from R.J. Reynolds in 1987), **"Walnut"**, **"Hickory"**. Carter Hall is a *blend of John Middleton*, NOT its own brand.
- **Cup O' Joes** — US retailer/blender with a house line; blend: **"#6 Skookum"** (straight Virginia).
- **Schürch** — Swiss; hand-blended by Hans Schürch since 1964, blends named for gemstones: **"Onyx 128"**, "Mogano 146", "Snowflake (132)", "Sangstone".
- **Paul Olsen** — vintage brand; seller titles say "STANDARD nnn" → canonical blend is **"No. nnn"** (e.g. "Standard 800" → "No. 800", "Standard 222" → "No. 222").
- **Captain Black** — canonical brand is `Captain Black` (TobaccoReviews files these under Lane Limited — do NOT use Lane Limited). Blends: "Gold", "Grape", "Original", and the **Premium Edition** tins **"Red Sky"** and **"Black Sea"** (blend = colour name only, no "Premium Edition" prefix).
- **Dunhill** — also makes **"Campaign Mixture"** (1916, blended for WWI expeditionary forces; debut of the cutter-top tin).
- **Watch City** — also makes **"Crumble Bee"** (bright Virginia crumble cake, honey topping).
- **Ravenwood** — also makes **"Smaug's Breath"** (sold via The Briar Fellowship, James Ravenwood's outfit).
- **Samuel Gawith Four Season series** — "Irish Spring Flake", **"English Summer Flake"**, "Scottish Autumn Flake", "Winter Time Flake" are an SG / **Stanislaw** / DTM collaboration. A title reading "Stanislaw / Samuel Gawith …" → brand **Samuel Gawith** (TobaccoReviews files them under SG); Stanislaw is the collaborator, not the brand.
- **Bosun Cut Plug / Bosun Plug** → **Gawith, Hoggarth & Co.**, never Samuel Gawith, even when the seller's title says "Samuel Gawith Bosun Cut Plug" (seen 2026-07-16).
- **McCranie's** — "RR" = Red Ribbon; "1983 Crop" = Red Flake (1983 crop Virginia)
- **Rattray's** — also makes: "Stirling Flake", "Accountant's Mixture", "40 Virginia", "Black Mallory", "Hal O' The Wynd", "Red Rapparee", "Black Virginia", "Old Gowrie", "Professional Mixture", "Bagpiper's Dream", "Brown Clunee", "Jock's Mixture"
- **Dan Tobacco** (canonical name; "Dan" alone = Dan Tobacco) — also makes: "Devil's Holiday", "Hamborger Veermaster", "Salty Dog", "Dan Milonga", "The Mallard", "Midnight Ride", "Tordenskjold Virginia Slices", "Gordon Pym"
- **Sutliff** — also makes: "Paradoxical" (Birds of a Feather series), "Match Victorian", "Maple Shadows", "Maple Shadows II", "Chocolate Supreme D54", "Anomalous", "Privateer", "No. 6 Phantom", "Cringle Flake", "Eastfarthing", "Sweated", "TS1R", "J4 Burley", "Barrel Aged series", "515 RC-1", "507-C", "701 Crème Brûlée", "707 Sweet Virginia", "Bengal Slices", "War Horse Bar"
- **Erik Stokkebye** — distinct from Peter Stokkebye; "4th Generation" series: bare "4th Generation" = "4th Generation 1931" (default); also "4th Generation 1989", "4th Generation Resolution", "4th Generation Night Slice", "Evening Flake"
- **STG (Scandinavian Tobacco Group)** — makes **"Escudo Navy De Luxe"** (canonical blend name — note the space in "De Luxe"; "Deluxe"/"DeLuxe" are seller spellings and must be normalized); bare "Escudo" alone is NOT a valid entry — always expand to "Escudo Navy De Luxe". Also makes "Balkan Sasieni" (blend name = "Balkan Sasieni", NOT "Sasieni Balkan"). Does NOT make Balkan Sobranie. (Granger is a separate standalone brand, not STG.)
- **Erinmore** — brand (STG/Mac Baren); main tin blend = "Flake"; bare "Erinmore" without sub-name = Erinmore Flake
- **Robert McConnell** — makes "Scottish Cake", "Black Flake", "Folded Flake"
- **Ashton** — makes "Artisan's Blend" (English/Syrian Latakia)
- **Drew Estate** — pipe tobacco brand (not just cigars); "Harvest on Hudson", "Heirloom Cherry" are pipe tobacco
- **Captain Black** — aromatic tobacco brand; variants include "Captain Black Grape"
- **Wessex** — UK tobacco brand; blends include "Sovereign Curly Cut". Also a pipe brand shape name; see pipe signals.
- **Astley's** — UK brand; numbered range is No. 1/2/33/44/55/66/88/99/109 (there is NO "No. 9"). Blends: "No. 44 Dark Virginia Flake", "No. 88 Matured Dark Virginia", "No. 109 Medium Virginia Flake", "No. 99 Royal Tudor". A seller "No.9 Medium Flake" is a truncation of **No. 109 Medium Virginia Flake** (blend_alias added).
- **Tabac Manil** — Belgian brand; "Semois" titles = Tabac Manil La Brumeuse
- **Newminster** — brand for "No. 403 Superior Round Slices"
- **Butera** — tobacco brand; blends: "Dark Stoved", "Pelican"
- **Russ Ouellette** — brand; blend: "Acadian Gold"
- **Cobblestone** — brand; "High Spirits" spirits-themed aromatics → blend name = flavor only, e.g. "Spiced Rum", "Plum Rum"
- **GBD** — better known as a pipe maker, but also sold vintage pipe tobacco tins; blends: "Original Mixture", "Black Cavendish Mixture". A GBD *tobacco tin* is is_tin: true (distinct from GBD pipes → see pipe signals)
- **GH / Gawith Hoggarth** — same as Gawith, Hoggarth & Co.; canonical form: "Gawith, Hoggarth & Co."
- **St. Bruno disambiguation** — "St. Bruno Ready Rubbed" and "St. Bruno Flake" → brand: "Mac Baren"; "Ogden St. Bruno" (or "St. Bruno" without further qualifier in Ogden's context) → brand: "Ogden's", blend: "St. Bruno"
- **Samuel Gawith blend names** — strip weights/sizes from blend names; e.g. "Full Virginia Flake 50g" → blend: "Full Virginia Flake" (not "Full Virginia Flake 50g")

---

## Common Misassignments to Avoid

- **Balkan Sobranie** → brand: "J.F. Germain" (NOT STG); "Germain's" = same brand, normalize to "J.F. Germain"
- **Dunbar** → brand: "Esoterica" (NOT Gawith Hoggarth)
- **Tilbury** → brand: "Esoterica", blend: "Tilbury" (NOT G.L. Pease)
- **Oak Alley** → Cornell & Diehl (NOT G.L. Pease)
- **Ten Russians** → brand: **Cornell & Diehl** (user confirmed 2026-07-19). Blended by C&D for the Captain Earle's line (Hermit Tobacco Works was Jay & Louise Jones' original outfit). Titles reading "Captain Earle's Ten Russians" or "Hermit Tobacco Works … Ten Russians" all classify as Cornell & Diehl.
- **Star of the East** → brand: **Cornell & Diehl** (user confirmed 2026-07-19), NOT G.L. Pease. C&D's bulk "Star of the East (066)"; seller titles naming C&D are correct.
- **Dunhill Shell** → is_tin: false (pipe line); "Dunhill Shell [shape]" is always a pipe, not tobacco
- **Dunhill Elizabethan** → brand: "Dunhill", blend: "Elizabethan Mixture" (same blend, two title forms)
- **Comoy's #4 / #7** (bare, no weight) → is_tin: false (pipe shapes); "Comoy's #4 3.5oz" or "Cask No.4" → is_tin: true (tobacco)
- **Dunhill BB** → "Baby's Bottom" blend (NOT an abbreviation for another blend). "BB1938" = Baby's Bottom 1938.
- **Castello Sea Rock / Old Antiquari / Perla Nera** → is_tin: false (pipe lines)
- **Danish Sovereign 341** → is_tin: false (pipe)
- **Davidoff Medallion** → is_tin: false (pipe); Davidoff Green Mixture = tobacco
- **HU** → HU Tobacco (German brand), NOT Hermit Umbra
- **"Rainer Levant" / "Rainier Levant"** → brand: "Seattle Pipe Club", blend: "Rainier Levant" (**NOT Reiner** — Reiner makes no Levant blend). SPC's tribute to Drucquer & Sons' Levant Mixture; named for Mt. Rainier. Sellers frequently misspell it "Rainer", which looks like the German brand Reiner. Canonical: `Sutliff | SPC Rainier Levant` (consolidate.py applies the SPC year split).
- **"Escudo" bare** → always expand to brand: "STG", blend: **"Escudo Navy De Luxe"**; never leave as just "Escudo". Canonical spells it **"De Luxe"** (two words) — sellers write "Deluxe"/"DeLuxe"; always normalize to the canonical two-word form or the tin splits into a duplicate.
- **"Paradoxical"** → always brand: "Sutliff", blend: "Paradoxical" — including titles that say "Birds of a Feather", "Bird Blends", or "Per Jensen"/"Per Georg Jensen" (that's the series/designer name, not the brand; Sutliff manufactures and sells it). NOT Cornell & Diehl, NOT "Per Jensen" as brand (user confirmed 2026-07-01, reversing an earlier attempt to split it into two brands).

---

## Seattle Pipe Club Brand Separation

Seattle Pipe Club does not blend its own tobacco — it contracts a manufacturer, and
that manufacturer changed. SPC tins are split into two brands by **tin year**
(user confirmed 2026-07-05):

- **Sutliff** — tins from **2024 and earlier**.
- **Cornell & Diehl** — tins from **2025 and later**.
- **Unknown year** → default to **Sutliff** for now; going forward rely on context or
  the tin year.
- If a listing explicitly names one of these two manufacturers (e.g. "SPC Plum Pudding
  (Sutliff)", "Cornell & Diehl … Mississippi River"), that stated brand wins over the
  year rule.

The blend keeps an **`SPC ` prefix** so its origin stays visible: brand `Sutliff`, blend
`SPC Plum Pudding` → display "Sutliff SPC Plum Pudding". Every SPC blend gets the prefix
(SPC Plum Pudding, SPC Mississippi River, SPC Potlatch, …).

**Where this is applied:** `consolidate.py` performs the split deterministically using the
per-listing parsed year. When classifying into `blend_cache.json` / `overrides.json`, keep
`brand: "Seattle Pipe Club"` and the plain blend name (no prefix) — do NOT pre-split or
pre-prefix in the cache; consolidate does it.

---

## Blend Naming Rules

- Strip the brand prefix from the blend name: brand=`Cornell & Diehl`, blend=`Bayou Morning` (NOT "C&D Bayou Morning")
- Strip brand prefix from Dunhill blends: brand=`Dunhill`, blend=`Nightcap` (NOT "Dunhill Nightcap")
- Capstan: brand=`Mac Baren`, blend=`Capstan Yellow` or `Capstan Blue` (keep full "Capstan [color]" as blend name; brand is Mac Baren)
- Date/year variants are the same blend: "Carolina Red Flake 09/21/2019" → blend=`Carolina Red Flake` (strip dates)
- Strip weights from all Samuel Gawith blend names: "Full Virginia Flake 50g" → blend=`Full Virginia Flake`; applies to any SG entry with a trailing weight (50g, 250g, 4oz, etc.)
- "Crumble Kake" is a Sutliff blend (all variants)
- **Sutliff Pipe Force** — canonical blend names use the **"Pipe Force Episode X"** format (Roman numeral), e.g. "Pipe Force Episode IV", "Pipe Force Episode V". Seller forms "Pipe Force V", "Pipe Force - Episode 4" etc. normalize to the "Episode X" name (user confirmed 2026-07-19).
- **Samuel Gawith Burnt Ends** — the bare **"Flake Burnt Ends"** is the canonical name for the 1792-family burnt ends; do NOT create "1792 Flake Burnt Ends" (use the existing name, user confirmed 2026-07-19). Distinct SG variants keep their leaf name: "Full Virginia Flake Burnt Ends", "Chocolate Flake Burnt Ends", "Sam's Flake Burnt Ends", "Balkan Flake Burnt Ends".

### Exact canonical casing/naming (do NOT create variants — these have bitten before)

| Seller title form | Canonical blend |
|---|---|
| "Jack Knife Plug" / "JackKnife Plug" | G.L. Pease **Jackknife Plug** (distinct from "Jack Knife Ready Rubbed") |
| "Frog Morton On the Town" | McClelland **Frog Morton on the Town** (lowercase "on") |
| "My Mixture 965" / "MM 965" | Dunhill **My Mixture No. 965** |
| "Grand Oriental …" (singular) | McClelland **Grand Orientals …** (plural; aliases exist) |

Always grep `canonical.json` for the blend before declaring it new — case-only and
punctuation-only differences are the same blend and must map to the existing entry.

---

## Pipe Signals → is_tin: false

If a pipe brand name appears **and** any of these descriptors are present, mark is_tin: false.

**Pipe brands:** Castello, Comoy's, Savinelli (without blend name), Peterson (with shape # e.g. X220), Ben Wade, Cavicchi, Alpha, BBB (Best British Briar), Kaywoodie, Davidoff Medallion, Ser Jacopo, Il Ceppo, Radice, Ascorti, Ardor, Nørding, Stanwell, Vauen, Ropp, Paronelli, Rattray (pipe maker, not the tobacco brand Rattray's), Morta pipes, Eldritch pipes, Kriswill, Tinsky, Steve Morrisette, Wayne Teipen, Nate Rose

**Shape names:** billiard, dublin, poker, bulldog, lovat, apple, cherrywood, calabash, oom paul, rhodesian, hawkbill, bamboo cutty, freehand, bent, straight, canadien, cutty

**Condition / construction words:** unsmoked, NIB (new in box), smoked once/twice, sandblasted, rusticated, smooth finish, natural finish

**Measurements:** "chamber diameter", "chamber depth", "bowl height", "9mm filter", "P-Lip", "spigot", "push tenon", "non-plip"

**Exception:** Savinelli makes tobacco (e.g. "Brunello Flake", anniversary blends) — if a blend name follows, is_tin: true.

---

## Multi-pack / Lot Signals → is_tin: false

- "x2", "x3", "x4" etc. in title
- "lot of N", "pack of N", "bundle", "set of N"
- "SOLD" prefix → always is_tin: false (sold listing fragment, not a product title)
- "several tins", "multiple", "variety pack", "sampler", "assortment"
- Chewing tobacco brands (Stokers, Levi Garrett, etc.) → is_tin: false

---

## Additional Known Tobacco Brands

These are confirmed tobacco brands not yet heavily represented in the cache. When a listing title contains one of these names, treat it as is_tin: true (unless other signals override) and assign the brand accordingly.

| Brand | Notes |
|---|---|
| Barclay-Rex | NYC tobacconist; house blends |
| Bond Street | classic aromatic blend (various manufacturers over time) |
| Borkum Riff | Swedish Match aromatic brand |
| ~~Carter Hall~~ | NOT a brand — it is a **John Middleton** blend (`John Middleton \| Carter Hall`). See the John Middleton entry above. |
| Casey Jones | budget American aromatic line (pouches/cans); blends include "Beyond Brave" (user confirmed 2026-07-04) |
| Clan | Swedish Match; aromatic blend |
| Condor | classic UK ready-rubbed |
| Daughters & Ryan | US retailer/blender |
| Drexel | vintage US brand |
| Edward G. Robinson | vintage US aromatic blend |
| Field & Stream | vintage US brand |
| Five Brothers | vintage US Burley; sold in pouches |
| Former's | vintage US brand |
| George Washington | vintage US Burley |
| Gladora | vintage brand |
| Gold Block | classic UK ready-rubbed (Ogden's/BAT) |
| Granger | American Burley aromatic; standalone brand (not an STG blend) |
| Hampton House | US house-blend brand |
| Holger Danske | Danish brand |
| House of Windsor | US aromatic brand |
| James J. Fox | London tobacconist; house blends |
| Kentucky Club | vintage US Burley aromatic |
| Kohlhase & Kopp | German brand; distinct from Ken Byron Ventures |
| Niall of Nine | Irish/Celtic-themed brand |
| Ogden's | UK brand (BAT); "Gold Block" is an Ogden's blend |
| Paladin | vintage US Black Cherry aromatic |
| Pipeworks & Wilke | Chicago tobacconist; house blends |
| Poschl Tabak | German brand |
| Poul Winslow | Danish brand |
| Sail | Dutch aromatic brand (various blends) |
| Scotty's | US house-blend tobacconist |
| Sir Walter Raleigh | vintage US aromatic (Brown & Williamson) |
| Smoker's Pride | US value aromatic brand |
| Sullivan Powell | London tobacconist; house blends |
| Super Value | US value brand |
| Svendborg | Danish brand |
| Tinder Box | US retail chain; house blends |
| Union Leader | vintage US Burley |
| Who Dat Pipe Works | New Orleans-area tobacconist; house blends |
| Wills | UK brand (Imperial Tobacco); "Wills's Whiffs" etc. |
| Gallaher's | vintage UK brand (Gallaher Ltd); e.g. "Gallaher's Latakia" |
| Lambert & Butler | vintage UK brand (Imperial); e.g. "Waverley Mixture" |
| Lloyd's | vintage brand; e.g. "Bondman Rich Dark Virginia" |
| Dill's Best | vintage US Burley (pouch/pocket-box); brand ≈ blend name |

---

## Session Learnings (2026-07-26)

- **Ken Byron Ventures** also makes: **Goblin Mixture**, **Mycroft**, **Yana**, **Sakura**, **Moriarty**, **Savage Fleet**, **The Endless Void** (all web-confirmed).
- **G.L. Pease NASPC show blends** (Lord of the Rings / Dune themed, annual): **Balrog Blend**, **Bilbo's Blend**, **Arrakis Spice**, **Black Rider**, **Dragon Weed**, **Gimli's Stash**, **Golum's Precioussss**, **Night Wraith**, **Elf Weed**. Normalize seller forms to existing canonical: **"Goblin Weed" → "Goblin Weed Gray"**, **"Smaug's Weed" → "Smaugweed"**. GLP also makes **Sextant** and **Renaissance**.
- **G.L. Pease Chelsea Morning** — a GLP-branded Old London Series blend, but **manufactured by Cornell & Diehl**; canonical files it as **Cornell & Diehl | Chelsea Morning** — keep that to avoid a cross-brand duplicate.
- **Samuel Gawith Lakeland scented plugs**: **Cannon Plug** and **Grousemoor Plug** → brand Samuel Gawith. But **Cob Plug → Gawith, Hoggarth & Co.** (canonical), even when a seller titles it "SG".
- **Sutliff** also makes: **The Old Boss** (175th Anniversary), **Private Stock Blend No. 5**, **Crumble Kake Orchard Mist** (blended for Missouri Meerschaum).
- **HU Tobacco** also makes: **Fayyum Kake** (crumble cake) and **Louisiana Broken**.
- **Mac Baren** also makes: **Mixture Flake**, **Uncle Louie Rum** (Bar Selection line). Modern (2013+) **Three Nuns** → brand Mac Baren.
- **Daughters & Ryan** makes **Three Sails** (the successor to Wills's Three Castles).
- **Solani 633** = "Virginia Flake" (with Perique) — a "Solani VA Flake" title maps to blend **633**.
- **Peter Heinrichs** also makes **No. 39** and **Dark Strong Flake**.
- **Gawith, Hoggarth & Co.** makes **Best Brown #2** ("GH BB2" / "Best Brown No. 2").

---

## How to Apply

1. Check abbreviation table first
2. If brand name is a known pipe maker AND title has shape/condition signals → is_tin: false
3. "x2", "x3" etc. in title → is_tin: false
4. Strip leading brand prefixes (C&D, SG, GH, etc.) and trailing dates/weights from blend name
5. When uncertain, web search: `"<blend name>" pipe tobacco` on tobaccoreviews.com or smokingpipes.com

---

## Session Learnings (2026-12-10, pipestud.com round)

User-approved new brands: **Compton's of Galashiels** (Scottish bagged mixtures: Balkan, Commonweal, Macedonian, Regimental, Scottish, Three Feathers, #10), **Barclay-Rex**, **Brookline News & Gifts** (Boston Harbor, made by McClelland), **Pipestud** (shop house blend: Five Yachts), **Uptown's**, **Tavern Tobacco Company** (Rose of Zanzibar, made by Samuel Gawith), **Clan** (Theodorus Niemeyer's "Clan Aromatic" → brand Clan, blend Aromatic), plus vintage brands Benson & Hedges, Douwe Egberts, Grant's, Golden Gate, Graf Luckner, Harlech Castle, Headquarter, Ferndown, Clan Gordon, Black Man Tobacco Company, Barneys, Amsterdamer, Anden, Plenty of Gold, Irish Gold, Teddy, E. Hoffman Co., Japan Tobacco, Sobranie of London, Daughters & Ryan ("D&R").

- **PCCA club tins made by McClelland** → brand **PCCA** (Best Friends, Blending Perique, Boston 1996, Constantinople, Jazz, Jubilee 2000, Tudor), matching existing PCCA entries.
- **McClelland "Official Tinned Version of Bulk Blend N"** → blend = the bare number/code (2025, 2040, 2045, 403, 5120, X-10, X-90, McTruffle). Note 2035 maps to the existing "No. 2035 Dark Navy Flake".
- **McClelland "Grand Oriental Series X"** → "Grand Orientals X"; **"Syr. Latakia Full/Super Balkan"** → "Syrian Full Balkan" / "Syrian Super Balkan"; **"Stave-Aged Virginia Ribbon"** → "Stave Aged Virginia"; **"Organically Grown Flake"** → "Organic Flake".
- **Red Wax / Green Wax Anniversary** are kept as their own McClelland blends, separate from plain "Anniversary".
- **Dobie's Four Square** variants are split: Four Square Curlies, Four Square London Mixture, Four Square Original Mixture.
- Pipestud titles mark multiple stock with "tins" (plural) — still a single tin per sale, is_tin: true.

---

## Session Learnings (2026-12-10, Speak-Easy + pipestud leftovers)

User-approved new brands: **Super Value** (Black and Gold), **A. Broches & Co.** (Spinnaker Medium, vintage).

- **Dan Tobacco Da Vinci** is a real Dan blend (wine-flavored Virginia/Black Cavendish aromatic), separate from **Cornell & Diehl Da Vinci** (Latakia English). Keep both.
- **Erik Stokkebye**: bare "4th Generation 1855" / "Erik Peter's Blend" → canonical blend **"1855"**. "Twilite" / "Twilight Mixture" → **"Twilight"** (made by C&D for the 4th Gen line).
- **Seattle Pipe Club** also makes **Give Me Liberty** (Signature Series plug), **Down Yonder** (stoved Brazilian Va crumble cake), **Phantom Privateer**. Classify as brand `Seattle Pipe Club` per the SPC split rule.
- **Sutliff 507-S Stoved Virginia** is distinct from **507-C** (Virginia Slices). "507S" titles → "507-S Stoved Virginia".
- **Gawith, Hoggarth & Co.** also makes **Brown Flake Aromatic** ("Brown Flake Aro").
- **G.L. Pease** also makes **Bankside** (Zeitgeist Collection) and **Géométrie**.
- **Watch City** spells it **"Nor'easter"** (seller titles say "Northeaster").
- **Former** (Hans "Former" Nielsen) also makes **Cross Grain Flake**. **Sillem's** also makes **Commodore Flake**.
- **Nørding Hunter series** (original McClelland-made tins) → brand `Nording`, blend "Hunter Blend <Name>", e.g. **Hunter Blend Fox Hound**.
- **Peterson My Mixture 965** (post-2018 Peterson-made Dunhill blend) → brand `Peterson`, blend "My Mixture 965", following the Peterson Nightcap pattern; vintage Dunhill tins stay `Dunhill | My Mixture No. 965`.
- **Murray's "Original Peterson Mild Mixture"** → brand `Peterson`, blend "Mild Mixture" (Murray's made Peterson tobaccos).
- **"Millennium 2000"** → `PCCA | New Millennium` (McClelland-made, tinned 2000).
- **JUPCA / UPCA club prefix** is dropped like "UPCA Traveler": "JUPCA Venture Forth" → `McClelland | Venture Forth`. "UPCA Panache" was mapped to the existing `PCCA | Panache` (low confidence).
- **Cobblestone High Spirits [flavor]** → blend = flavor only (e.g. "Whiskey"), as already noted.
- **Bare "Sasieni"** in a Speak-Easy listing is the pipe maker → is_tin: false.

### Session learnings (2026-12-12)

- "Frog on a Log" listings are plain McClelland Frog Morton, not a separate blend.
- "Frog Morton Across the Bayou" is a misspelling of Frog Morton On the Bayou.
- Hearth & Home Louisiana Red is its own blend, separate from the C&D Louisiana Red entry. Listings that don't name a maker stay unresolved.
- New blends added: C&D Sun Bear Tupelo, Wintertime Reserve Dancer; SPC Christmas Spirit and Hogshead Bourbon Barrel Aged; Sutliff Bengal Slices Single Barrel / Black Label, Crumble Kake Lord Morgan / Rustica Barrel Aged / Apple Brandy Barrel, 504C Aromatic English, Private Stock Charlemagne, Red Virginia, Maple Shadows III; H&H El Nino Reposado, White Knight 10th Anniversary; SG Balkan Flake Burnt Ends, Navy Flake Burnt Ends; Drew Estate Gatsby Luxury Flake; Gallaher Three Crowns; Sobranie of London Balkan Sobranie White; Dunhill My Mixture Alfred's Own; J.F. Germain Royal Jersey Original Latakia Mixture; Watch City Old Dominion 25th Anniversary; Wessex Curly Block; Mac Baren Club Blend Roll Cake.

## Session Learnings (2026-12-12, pipestud.com Store API round)

- User-approved new brand: **Leonard's** — "Matured Virginia Cut Plug" (1980s 4oz tin, made by Fribourg & Treyer).
- User-approved new blends: Dan Tobacco **"Bill Bailey's Best Blend"** (distinct from Bill Bailey's Balkan Blend), Lane Limited **"Eringold"**, Paul Olsen **"Juletobak"**, Tavern Tobacco Company **"Laurel Flake"**.
- Paul Olsen "Kong Frederik Mild" → existing blend "Kong Fredrik's Mild Blanding".
- Gawith Hoggarth "Aromatic Brown Flake" → "Brown Flake Aromatic".
- Solani "No 763 … White & Black" → blend "763".

## Session Learnings (2026-12-12, Tinbids round, batch 1)

- User-approved new brands: **Milan Tobacconists** (401 Burley Mixture, Christmas Blend), **Bennington Tobacconist** (Pirates Gold), **House of Windsor** (Barking Dog), **London Dock** (London Dock).
- **Per G Jensen** = existing brand **Per Jensen** (e.g. Aftensmad).
- **Capstan "Ready Rubbed" with no colour** is not conclusive (Blue/Yellow/Gold all come ready rubbed): leave unresolved.
- Untagged **"Brown Sugar Flake"** → Samuel Gawith (BS Flake rule).
- G.L. Pease **NASPC club tins** (Tolkien names: Area 51, Isengard, Tree Beard, Ranger, Southern Star, Southlinch, Blend of the White Hand, Goblin's Weed Brown, Fellowship I/II) → brand G.L. Pease, blend = the tin name. "Gollum's Preciousss" → existing "Golum's Precioussss".
- Cornell & Diehl: Burley Flake **#1/#3/#4** are separate blends from #2; Vintage blends Brigadier, Black Dawg, Old Hollywood, Adagio, Rocking Chair (Butt Head Series) each get their own blend; "Mule Town" → "Muletown Mixture"; ACPC "Heady Doctrine" → C&D.
- Mac Baren **7 Seas** colours are separate blends: Black, Red, Gold, Royal, Blackened. "The Solent English Mixture" → "Solent Mixture".
- McClelland "PCCA Winter" → brand **PCCA**, blend "Winter" (PCCA club rule). "5125 Coyote Classic" → "5125 Coyote Classic Full". Astley's "No. 109" → "No. 109 Medium Virginia Flake". Dunhill "Night Cap" → "Nightcap". Vauen "Auenland - The Shire" → "Auenland". Newminster "#403" → "No. 403 Superior Round Slices".
- Retired after two deferrals: "50g Honore", "H&H LJ Heart Virginia", "BBB London Old Guards Mixture".

## Session Learnings (2026-12-12, Tinbids round, batch 2)

- User-approved new brands: **A. Fader & Son** (Baltimore; Druid Hill), **Jess Chonowitsch** (T12, T13, T14), **John Patton** (Oriental Dusk), **Kopp** (Stormy South), **Macanudo** (America Blend).
- "Middleton" → existing brand **John Middleton**.
- **Cult** tins (Anonymous, Embassy, Conspiracy) → brand Cornell & Diehl, blend "Cult <name>".
- G.L. Pease **"Silver Jubilee"** → existing "25th Anniversary"; "Jack Knife Plug" → "Jackknife Plug".
- **"Germain and Sons Pelican"** → Butera / Pelican (same as the Butera-era Esoterica rule).
- McClelland **"Mixture No. N"** (1980s 4oz tins) → "Oriental Mixture No. N". Frog Morton "OTB" → "Frog Morton On the Bayou", "ATP" → "Frog Morton Across the Pond".
- Dunhill "The Aperitif" → "Aperitif".
- Untagged **"In Between Mixture"** → Smokers' Haven / In-B-Tween Mixture.
- **Unbranded bulk bags** ("Bulk <flavour> - 1lb Bag" with no maker) → is_tin: false (user approved).
- HU Tobacco "Hommage to my friends - My Red Fox" / "Red Fox" → "My Red Fox".

## Session Learnings (2026-12-12, Tinbids round, batch 3)

- User-approved new brands (vintage tins): **Carrols** (Old Road), **Holger Danske** (Black & Bourbon), **Pipo** (Turkish), **State Express** (London Mixture, Ardath), **Sullivans** (Cavendish).
- Russ Ouellette **"GT-11"** is a typo of **GP-11** (his Perique Blend).
- PCCA 1996 McClelland "Perique" tin → existing "Blending Perique".
- A&C Petersen Caledonian "Melange No. 466" → "Caledonian Melange No. 466 Grand Reserve".
- Missouri Meerschaum 150th tins → "150th Anniversary". Brindley English tins → "English Mixture".
- Per Jensen **Birds of a Feather** and **Pipe Force** → Sutliff (matches the catalog). Aftensmad and Harbour Dreams stay Per Jensen.
- Douwe Egberts **"House Blend"** kept as its own blend, separate from Holland House Blend Regular/Aromatic.
- Hearth & Home **"LJ Heart Virginia"** approved as a blend (overrides the batch 1 retirement for clear listings).

## Session Learnings (2026-12-13, Tinbids round, final batch)

- User-approved new brands: **Schermerhorn's** (Bestoval Crushed Plug), **Wilke** (524).
- User-approved new blends: Mac Baren **Norwood Ready Rubbed** (separate from Norwood Cut Plug), Sobranie of London **Reserve Blend Scottish No. 3**, W.O. Larsen **1864 Aromatic**, Watch City **African Flute Cure Virginia Crumble Cake**, **Persian Slipper**, **Kringle's Koncoction**, Wessex **Brigade Balkan Supreme** ("Wessex-Balkan Supreme" too), Kopp **Winter Time** (Kohlhase & Kopp limited edition).
- Bare "War Horse" → Sutliff / War Horse Bar.
- Cigarette packs/tins, snuff tins, soft packs and cardboard boxes → is_tin: false.
- Retired after two deferrals: C&D "Heritage Series Balkan".

## Session Learnings (2026-12-19, Tinbids/Speak-Easy round, batch 1)

- User-approved new brands: **4 Aces** (Turkish), **Blue Boar** and **Bull Durham** (vintage; brand = blend name), **Sail** (Natural, made by Orlik).
- User-approved new blends: Gawith, Hoggarth & Co. **Rodeo**; Cornell & Diehl **Tom Eltang Mixture** (2014, C&D-made, like Tom Eltang Virginia) and **House Reserve** ("Lot N" in the title is a batch number, not a multi-pack); Dan Tobacco **Tumblin' Dice** and **Former's Private Flake**; Lane Limited **Mountbatten** (vintage); Peterson **Flake** (separate from Irish Flake); 4noggins **Prairie Wind**; Cobblestone **Camping**; Low Country **Carolina Christmas** and **Edisto**; Ogden's **St. Julien**; Watch City **Simply DFK**; Drucquer & Sons **XX Virginia Smoking Mixture**.
- "FotL" → Cornell & Diehl Fires on the Levee. "GH Whisky Twist" → Sweet Whiskey Twist. "Dunhill Virginia Flake" → Dunhill Flake. "C&D The Haunting" → Warped / The Haunting. "McClelland Old Dog" → Ashton / Old Dog. "MacBaren Plumcake Navy Cut" → Plum Cake Navy Blend.
- A leading bare quantity ("2 Cornell & Diehl …", "3 Hearth & Home …", "(2) …") is a multi-pack → is_tin: false. "2 Years+ Aged" is not a quantity.
- Retired after two deferrals: Miners And Puddlers, unbranded Louisiana Red, NASPC 2020 Tempesta Di Merda, Vincent Manil Thick Cut, 2020 Crumble Kake Barrel Aged Series, Yeti Flake, 6-year aged Red Virginia, bare "Ashton", BraeBurn Mixture, Jon's Pipe Shop bulk, NASPC Dragon's Breath 2025, C&D Small Batch CPCC 1996, Cumberland Sweet Twist, Edwards Supreme English.
- Deferred (strike 1): GW Balkan, Golf by KBV Spike Hyzer, 2013 Capstan Navy Cut Ready Rubbed, 2016 Troost pouch, Bonfiglioli Route 66, Mel Feldman's The Smoker Ltd. tin, "Esoteric", "Esoterica Pipe Tobacco".

## Session Learnings (2026-12-19, Tinbids round, batch 2)

- User-approved new brands: **Gladora** (Pesse Canoe Latakia Flake), **Hampton House** (Fire Pit), **MadHatter's** (Krampus; Missouri shop), **Petersen & Sorensen** (Syrian English Blend, Danish Mixture), **Pipes & Cigars** (Carolina Flake Cut), **The Smoker** (Mel Feldman's The Smoker Ltd.; Olde Virginia), **Uhle's** (Milwaukee; Blend 300).
- **"P&S"** in a title = **Petersen & Sorensen** (Danish), not Davidoff.
- User-approved new blends: Gawith, Hoggarth & Co. **Kendal Dark Vintage Cut** (ribbon cut, separate from Kendal Dark Thick); HU Tobacco **Blender's Pride Green Gold**; McClelland **Latakia** (blending tin); A. Fader & Son **Fort McHenry**; Jess Chonowitsch **T16**; Wilke **Santa Blend**; Strauss **Wenceslas** ("Straus Tobacconist" = Strauss); G.L. Pease **Troll's Treasure** (NASPC 2026, Tolkien-name rule).
- "NASPC 2023 30th Anniversary" → Sutliff / NASPC 2023 Show Blend. "Presbyterian Melange" (the international name) → Mac Baren / Presbyterian Mixture. "McClelland Original Old Church" → Ashton / Oldchurch. "PCCA Boston 1776" → existing McClelland / Boston 1776. "Match BSOSM" → Sutliff / Match Balkan Sobranie. "KBV Burlier Morning Pipe" → Burley Morning Pipe.
- "Sleeve" (a 5-tin sleeve) and "L4xx" lot listings naming several tins → is_tin: false. An "L4xx" prefix on a single tin is just a lot number.
- Retired after two deferrals: FDB Cigar 221B Baker Street, Farmer Tabak Va/Bur/Ky, Germains Full Latakia, Kendal Dark Cut, Lane Foundry Victorian Luxury, Mac Baren HH 1 pound Flake, NASPC 2021 Show Blend, NASPC 2023 Founders Favorite, PUNCH 1.75oz, Pedigree Smoking Mixture, Robert McConnell 5 Year Matured Virginia, Robert McConnell Virginia, Royal Viking Blend, Smokers Club IAPSC 2007, Scandinavian Group Hopkins Blend, Seales Gawith American SP.
