# World report, issue 2026-Q4 (PRACTICE)

**KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)**  
ORCID: https://orcid.org/0009-0008-5261-043X  
Conducted independently; not an official Brunel University London project.  
KP26 Research Lab is the author's personal research name. It is not a registered company.

> **Practice issue.** Made before the study was registered, from the exploratory run. It is never counted or scored. It shows what a real issue will look like.

> Made again on 22 December 2026. The first version counted products by their short name, and several products share one name. This version counts by customs code and shows the official product names. The sealed lists did not change.

## In one minute

- **What this is.** For each of 226 countries, a list of the 10 export products it is most likely to become strong in within 5 years, that it is not strong in today.
- **Where the numbers come from.** Public trade data up to 2024 (CEPII BACI). 712 different products (groups of the official customs list) appear in the lists. A computer model learned from past years which new strengths appeared.
- **How sure the model is.** For a country's rank-1 opportunity the model's chance is between 6.1% and 41.9%; the middle country is at 21.8%. So most single suggestions are more likely not to happen than to happen. The list is useful as a short list to study, not as a prediction of one thing.
- **Most frequent suggestion.** "Collections and collectors' pieces: of zoological, botanical, mineralogical, anatomical, historical, archaeological, palaeontological, ethnographic or numismatic interest (HS 9705)" is in the top 3 of 21 countries. HS is the official customs code.
- **Warnings.** 35 of the 2,260 listed rows are risky legal goods and carry a warning. Weapons, ammunition and explosives are never listed as opportunities; a place that already exports them can show them under 'largest strength' and 'builds on'.
- **What it is not.** It is not investment advice, and it does not know about politics, prices, laws or local skills that are not in the trade data.

## What this issue is

| Item | Value |
|---|---|
| Issue | 2026-Q4 |
| Kind | PRACTICE (never counted or scored) |
| Made from run | 20261102T171906Z_real_7bd75ae9 |
| Run type | exploratory |
| Software version of the run | 0.3.0 |
| Method | B: gradient boosting |
| Looking ahead | 5 years (India lists: to the next census, 7 to 8 years later) |
| Code fingerprint of the run (SHA-256) | `a1313535cae9e3ec62e2f2b7f514eb683d83f58a103ce73d55eb162fdbf91325` |
| Issue fingerprint (SHA-256) | `ddde2ef79689124ee7bbedd96f21351566619fc617b8a8e0b505e0b859b9b27c` |

## Places covered

| Level | Places | Data year | Source | Licence |
|---|---|---|---|---|
| Countries | 226 | 2024 | CEPII BACI | CC BY 4.0 |
| Indian states | 35 | 2005 | Economic Census of India via SHRUG v2 | CC BY-NC-SA 4.0 |
| Indian districts | 628 | 2005 | Economic Census of India via SHRUG v2 | CC BY-NC-SA 4.0 |
| Indian talukas | 5,881 | 2005 | Economic Census of India via SHRUG v2 | CC BY-NC-SA 4.0 |

## How the lists are made, in easy words

1. **Count what each place sells.** For every place and product, the engine works out if the place is *strong* in it: it sells a bigger share of it than the world does on average.
2. **Measure which products go together.** Two products are *related* when the same places tend to be strong in both. Shirts and trousers are related. Shirts and aircraft engines are not.
3. **Look at what a place is not yet strong in.** These are the candidates.
4. **Learn from the past.** The model looks at earlier years: which candidates did become strengths 5 years later (for India: at the next census), and what did they look like before (how related, how big, how fast the world market grew)? It then gives every candidate of today a chance between 0% and 100%.
5. **Rank, check and seal.** Candidates are sorted by chance. Every number is checked against the engine's own calculation. The files are sealed with SHA-256 fingerprints so nobody, including the author, can change them later without it showing.

Each run first takes known-answer checks: tests where the right answer is known in advance (for example, scores that are perfectly right must get the top mark, and shuffled answers must score like guessing). When the scoring code fails one, no issue is made. How well the method did on past years is in `docs/RESULTS.md`.

## How to read one row: a worked example

| Column | Value and meaning |
|---|---|
| Place | Afghanistan |
| Rank | 1 |
| Opportunity | Vegetable oils; Vegetable fats and oils and their fractions (HS 1515): official name and customs code |
| Chance | 29.4%: out of 100 cases that look like this one in past data, about 29 became a new strength within 5 years |
| Relatedness | 0.09 on a scale from 0 to 1: how close the product is to what the place is already strong in |
| Strength in the newest year | 0.62 in 2024: 1 means the same share as in world trade. A place counts as strong when its average over the last three years is 1 or more, and as a candidate when this average is below 0.5 |
| World growth per year | -2.8%: how fast world trade in this product changed per year in recent years |
| Builds on | Leather (link 0.51); Oils, essential (link 0.47); Oleaginous fruits (link 0.43) |
| Row fingerprint | `ebff799ff145ff64c332a919230acf4e6d03b58b55162b50f9b23e2271bf11a6` |

## The world

![Most common top-3 opportunities](img/world_common_top3.png)

The same product can be a top suggestion in many countries. That does not mean all of them will succeed: they would compete in the same world market.

![How sure is the model](img/top1_chance_spread.png)

![Highest chances](img/highest_chances.png)

| Country | Continent | Activity | Chance | Relatedness | World growth per year |
|---|---|---|---|---|---|
| Saint Kitts and Nevis | North America | Copper: waste and scrap (HS 7404) | 41.9% | 0.10 | +2.5% |
| Brazil | South America | Zinc ores and concentrates (HS 2608) | 41.3% | 0.18 | -8.4% |
| Australia | Oceania | Natural calcium phosphates, natural aluminium calcium phosphates and phosphatic chalk: unground; ground (HS 2510) | 38.9% | 0.12 | -8.2% |
| Norfolk Isds | Oceania | Copper: waste and scrap (HS 7404) | 38.8% | 0.09 | +2.5% |
| Wallis and Futuna Isds | Oceania | Jewellery (HS 7113) | 38.7% | 0.10 | +6.7% |
| Spain | Europe | Railway or tramway goods vans and wagons: not self-propelled (HS 8606) | 34.9% | 0.49 | +50.7% |
| Brazil | South America | Cereals: grain sorghum (HS 1007) | 34.7% | 0.24 | -15.9% |
| Australia | Oceania | Molybdenum ores and concentrates: roasted; other than roasted (HS 2613) | 34.2% | 0.11 | +12.9% |
| Türkiye | Asia | Dredgers; Floating or submersible drilling or production platforms; Vessels (HS 8905) | 33.7% | 0.39 | -11.5% |
| Indonesia | Asia | Fishing vessels, factory ships and other vessels: for processing or preserving fishery products (HS 8902) | 33.4% | 0.23 | +13.0% |
| Zambia | Africa | Tin ores and concentrates (HS 2609) | 33.4% | 0.15 | +18.5% |
| Austria | Europe | Cocoa: paste, not defatted; paste, wholly or partly defatted (HS 1803) | 32.9% | 0.39 | +42.3% |

Very small places can show high chances with low relatedness, because their trade data are thin and one shipment can change the picture. Read small places with extra care.

### Rows with a warning (risky legal goods)

| Activity | Warning group | Countries where it is listed |
|---|---|---|
| Petroleum oils and oils from bituminous minerals, not crude: preparations n.e.c. containing by weight 70% or more of petroleum oils or oils from bituminous minerals: these being the basic… (HS 2710) | Pollution-heavy and high-emission activities | 15 |
| Oils: petroleum oils and oils obtained from bituminous minerals, crude (HS 2709) | Pollution-heavy and high-emission activities | 5 |
| Cigars, cheroots and cigarillos; Cigarettes; Cigars, cigarillos and cheroots (HS 2402) | Tobacco and tobacco products | 5 |
| Cement clinkers (whether or not coloured); Cement (HS 2523) | Pollution-heavy and high-emission activities | 4 |
| Uranium; Radioactive elements, isotopes, compounds, n.e.s. in heading no. 2844 alloys, dispersions (including cermets), ceramic products and mixtures containing these elements, isotopes or… (HS 2844) | Radioactive materials and isotopes | 2 |
| Tobacco, smoking; Tobacco (HS 2403) | Tobacco and tobacco products | 2 |
| Alkali metals; Alkaline-earth metals; Earth-metals, rare; Mercury (HS 2805) | Hazardous chemicals and pesticides | 1 |
| Tobacco, (not stemmed or stripped); Tobacco: partly or wholly stemmed or stripped; Tobacco refuse (HS 2401) | Tobacco and tobacco products | 1 |

These rows keep their true rank. The warning text and its published source are shown on the live page and in the CSV file (columns `safety_warning`, `safety_source`).

## By continent

![Chance of rank-1 by continent](img/continent_top1_chance.png)

| Continent | Countries | Median chance of rank 1 |
|---|---|---|
| Europe | 42 | 24.5% |
| North America | 36 | 22.8% |
| Africa | 55 | 21.6% |
| Asia | 54 | 20.7% |
| Oceania | 25 | 20.0% |
| South America | 13 | 19.9% |
| Antarctica | 1 | 15.2% |

### Africa (55 countries)

| Most common product | Countries with it in top 3 |
|---|---|
| Collections and collectors' pieces: of zoological, botanical, mineralogical, anatomical, historical, archaeological, palaeontological, ethnographic or numismatic interest (HS 9705) | 10 |
| Glass: cullet and other waste and scrap of glass, glass in the mass (HS 7001) | 6 |
| Liquorice roots used primarily in perfumery, in pharmacy or for insecticidal, fungicidal or similar purposes; …: fresh or dried, whether or not cut, crushed or powdered (HS 1211) | 5 |
| Nuts; Nuts and other seeds; Fruit; Palm hearts; Fruit, nuts and other edible parts of plants (HS 2008) | 4 |
| Antimony ores and concentrates; Ores and concentrates n.e.s. in chapter 26: other than antimony (HS 2617) | 4 |

Every country in Africa, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| Algeria | Glass: cullet and other waste and scrap of… (HS 7001): 21.4% | Crustacean preparations; Molluscs and other… (HS 1605): 18.1% | Alcohols (HS 2905): 12.6% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Angola | Petroleum oils and oils from bituminous… (HS 2710): 22.2% ⚠ | Iron or non-alloy steel: bars and rods (HS 7214): 13.3% | Ferrous products: in lumps, pellets or similar… (HS 7203): 12.8% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Benin | Cereal groats and meal; Cereal pellets (HS 1103): 22.9% | Bovine animals: live (HS 0102): 22.6% | Cereal flours (HS 1102): 19.2% | Cotton: not carded or combed (HS 5201) |
| Botswana | Iron of steel: barbed wire, twisted hoop or… (HS 7313): 17.7% | Stones: not strung, mounted or set (HS 7103): 16.4% | Collections and collectors' pieces: of… (HS 9705): 16.1% | Diamonds (HS 7102) |
| Burkina Faso | Nuts; Nuts and other seeds; Fruit; Palm hearts… (HS 2008): 16.5% | Oil-cake and other solid residues: whether or… (HS 2305): 15.6% | Collections and collectors' pieces: of… (HS 9705): 14.4% | Metals; Gold, monetary (HS 7108) |
| Burundi | Juices: unfermented (HS 2009): 21.6% | Vegetable roots and tubers (HS 0714): 16.2% | Liquorice roots used primarily in perfumery, in… (HS 1211): 15.8% | Coffee (HS 0901) |
| Cabo Verde | Food preparations (HS 1902): 20.9% | Stamps: postage or revenue: stamp-postmarks… (HS 9704): 18.0% | Glass: cullet and other waste and scrap of… (HS 7001): 16.0% | Fish preparations (HS 1604) |
| Cameroon | Bran, sharps and other residues (HS 2302): 21.3% | Unused postage, revenue or similar stamps of… (HS 4907): 18.9% | Nuts; Nuts and other seeds; Fruit; Palm hearts… (HS 2008): 17.9% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Central African Rep. | Ivory and articles thereof; Bone, tortoise… (HS 9601): 28.0% | Vegetable oils; Vegetable fats and oils and… (HS 1515): 15.9% | Reagents: composite diagnostic or laboratory… (HS 3822): 11.7% | Aircraft and spacecraft (HS 8803) |
| Chad | Antimony ores and concentrates; Ores and… (HS 2617): 10.0% | Vegetable roots and tubers (HS 0714): 8.7% | Glass: cullet and other waste and scrap of… (HS 7001): 6.6% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Comoros | Garments and clothing accessories: babies' (HS 6209): 18.3% | Swimwear; Ski suits; Track suits and other… (HS 6211): 17.9% | Suits; …: women's or girls', knitted or crocheted (HS 6104): 16.1% | Spices: cloves (whole fruit, cloves and stems) (HS 0907) |
| Congo | Animals: live, n.e.s. in chapter 1 (HS 0106): 22.5% | Petroleum gases and other gaseous hydrocarbons (HS 2711): 19.1% | Fish: live (HS 0301): 15.1% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Côte d'Ivoire | Fertilizers, mineral or chemical (HS 3102): 22.1% | Vegetables, leguminous: shelled or unshelled… (HS 0708): 17.2% | Vegetable roots and tubers (HS 0714): 14.2% | Metals; Gold, monetary (HS 7108) |
| Dem. Rep. of the Congo | Oils: petroleum oils and oils obtained from… (HS 2709): 18.3% ⚠ | Nickel (HS 7501): 17.4% | Electrical energy (HS 2716): 11.2% | Copper (HS 7403) |
| Djibouti | Aluminium: waste and scrap (HS 7602): 26.5% | Swimwear; Ski suits; Track suits and other… (HS 6211): 18.2% | Apparel; Clothing accessories (HS 4203): 17.2% | Sheep: live; Goats: live (HS 0104) |
| Egypt | Colour lakes: preparations based on colour lakes… (HS 3205): 28.1% | Clock cases and similar cases for other goods of… (HS 9112): 24.4% | Braids; Ornamental trimmings (HS 5808): 21.7% | Petroleum oils and oils from bituminous… (HS 2710) |
| Equatorial Guinea | Petroleum oils and oils from bituminous… (HS 2710): 7.1% ⚠ | Metals; Gold, monetary (HS 7108): 5.6% | Copper: waste and scrap (HS 7404): 4.8% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Eritrea | Antimony ores and concentrates; Ores and… (HS 2617): 21.3% | Collections and collectors' pieces: of… (HS 9705): 10.1% | Cocoa beans: whole or broken, raw or roasted (HS 1801): 6.9% | Zinc ores and concentrates (HS 2608) |
| Eswatini | Garments (HS 6210): 23.1% | Copper: waste and scrap (HS 7404): 21.0% | Hosiery; Hosiery and footwear (HS 6115): 20.4% | Odoriferous substances and mixtures (HS 3302) |
| Ethiopia | Animal products: hair, human, unworked, whether… (HS 0501): 20.1% | Shawls, scarves, mufflers, mantillas, veils and… (HS 6214): 20.0% | Spices: cloves (whole fruit, cloves and stems) (HS 0907): 19.0% | Coffee (HS 0901) |
| Gabon | Fish meal; Fish (HS 0305): 12.5% | Copper (HS 7403): 8.4% | Ferrous waste and scrap; Ferrous products (HS 7204): 8.0% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Gambia | Collections and collectors' pieces: of… (HS 9705): 18.3% | Spices; Herbs; Curry (HS 0910): 16.8% | Liquorice roots used primarily in perfumery, in… (HS 1211): 15.7% | Nuts, edible: fresh or dried, whether or not… (HS 0801) |
| Ghana | Flours, meals and pellets (HS 2301): 23.5% | Oils of fish; Fats and oils and their fractions (HS 1504): 20.9% | Animal products: coral and similar materials… (HS 0508): 17.6% | Metals; Gold, monetary (HS 7108) |
| Guinea | Flour and meal; Flour, meal and powder (HS 1106): 18.8% | Collections and collectors' pieces: of… (HS 9705): 18.5% | Crustacean preparations; Molluscs and other… (HS 1605): 12.7% | Aluminium ores and concentrates (HS 2606) |
| Guinea-Bissau | Wood (HS 4403): 8.2% | Nuts; Nuts and other seeds; Fruit; Palm hearts… (HS 2008): 7.2% | Molluscs; Molluscs and other aquatic invertebrates (HS 0307): 6.9% | Nuts, edible: fresh or dried, whether or not… (HS 0801) |
| Kenya | Slag, dross: (other than granulated slag)… (HS 2619): 32.9% | Vegetable materials and vegetable waste… (HS 2308): 32.9% | Garments (HS 6210): 31.9% | Tea, green; Tea, black (HS 0902) |
| Lesotho | Apparel; Clothing accessories (HS 4203): 26.3% | Footwear (HS 6406): 24.1% | Shawls, scarves, mufflers, mantillas, veils and… (HS 6117): 20.5% | Diamonds (HS 7102) |
| Liberia | Oils: petroleum oils and oils obtained from… (HS 2709): 31.7% ⚠ | Oleaginous fruits; Oil seeds; Oil seeds and… (HS 1207): 18.9% | Collections and collectors' pieces: of… (HS 9705): 18.3% | Metals; Gold, monetary (HS 7108) |
| Libya | Alcohols (HS 2905): 16.3% | Ethylene polymers; …: waste, parings and scrap (HS 3915): 9.4% | Collections and collectors' pieces: of… (HS 9705): 8.2% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Madagascar | Oils of fish; Fats and oils and their fractions (HS 1504): 21.6% | Vegetables; Vegetables, leguminous; Vegetable… (HS 0710): 21.2% | Vegetable oils; Vegetable fats and oils and… (HS 1515): 20.5% | Nickel: unwrought, not alloyed; unwrought, alloys (HS 7502) |
| Malawi | Aluminium: waste and scrap (HS 7602): 26.5% | Antimony ores and concentrates; Ores and… (HS 2617): 23.4% | Wood: split poles, piles, pickets, stakes… (HS 4404): 20.0% | Tobacco, (not stemmed or stripped); Tobacco… (HS 2401) |
| Mali | Spices; Herbs; Curry (HS 0910): 17.4% | Liquorice roots used primarily in perfumery, in… (HS 1211): 16.7% | Juices: unfermented (HS 2009): 16.6% | Metals; Gold, monetary (HS 7108) |
| Mauritania | Collections and collectors' pieces: of… (HS 9705): 10.7% | Reservoirs, tanks, vats and similar containers… (HS 7309): 9.9% | Locust beans, including locust bean seeds… (HS 1212): 9.5% | Iron ores and concentrates; Iron pyrites (HS 2601) |
| Mauritius | Lead: waste and scrap (HS 7802): 27.7% | Protein; Food preparations (HS 2106): 21.9% | Sacks and bags: of a kind used for the packing… (HS 6305): 17.8% | Fish preparations (HS 1604) |
| Morocco | Wool and hair (HS 5103): 23.7% | Blankets; Blankets (other than electric… (HS 6301): 23.0% | Fabrics, woven: of coarse animal hair or of… (HS 5113): 22.3% | Vehicles (HS 8703) |
| Mozambique | Sacks and bags: of a kind used for the packing… (HS 6305): 25.3% | Spices; Herbs; Curry (HS 0910): 23.2% | Matches: other than pyrotechnic articles of… (HS 3605): 18.5% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Namibia | Zirconium ores and concentrates; Niobium… (HS 2615): 32.2% | Gypsum; Plasters (HS 2520): 28.9% | Tungsten ores and concentrates (HS 2611): 28.5% | Diamonds (HS 7102) |
| Niger | Tin ores and concentrates (HS 2609): 11.3% | Collections and collectors' pieces: of… (HS 9705): 10.8% | Liquorice roots used primarily in perfumery, in… (HS 1211): 10.6% | Oleaginous fruits; Oil seeds; Oil seeds and… (HS 1207) |
| Nigeria | Vegetables, alliaceous: fresh or chilled (HS 0703): 24.4% | Turbines (HS 8410): 22.3% | Quartz; Quartzite (HS 2506): 18.7% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Rwanda | Bovine animals: live (HS 0102): 24.5% | Rags: used or new, scrap twine, cordage, rope… (HS 6310): 19.9% | Leather: without hair on (HS 4104): 18.8% | Zirconium ores and concentrates; Niobium… (HS 2615) |
| Saint Helena | Tools, hand: two or more of heading no. 8202 to… (HS 8206): 15.3% | Machines; Test benches; Profile projectors… (HS 9031): 12.6% | Copper: waste and scrap (HS 7404): 11.2% | Fish (HS 0303) |
| Sao Tome and Principe | Copper: waste and scrap (HS 7404): 22.6% | Glass: cullet and other waste and scrap of… (HS 7001): 15.9% | Ethylene polymers; …: waste, parings and scrap (HS 3915): 10.3% | Cocoa beans: whole or broken, raw or roasted (HS 1801) |
| Senegal | Tiles, cubes and similar articles; Marble… (HS 6802): 25.4% | Cotton: sewing thread (HS 5204): 22.8% | Vegetables; Vegetables and mixed vegetables (HS 0711): 22.5% | Petroleum oils and oils from bituminous… (HS 2710) |
| Seychelles | Animal products: coral and similar materials… (HS 0508): 16.6% | Electrical apparatus: parts of machinery and… (HS 8548): 11.5% | Glass: cullet and other waste and scrap of… (HS 7001): 11.0% | Fish (HS 0303) |
| Sierra Leone | Collections and collectors' pieces: of… (HS 9705): 13.3% | Nuts; Nuts and other seeds; Fruit; Palm hearts… (HS 2008): 10.3% | Glass: cullet and other waste and scrap of… (HS 7001): 9.2% | Iron ores and concentrates; Iron pyrites (HS 2601) |
| Somalia | Antimony ores and concentrates; Ores and… (HS 2617): 18.2% | Liquorice roots used primarily in perfumery, in… (HS 1211): 17.6% | Fish (HS 0304): 17.5% | Sheep: live; Goats: live (HS 0104) |
| South Africa | Ethylene polymers; …: waste, parings and scrap (HS 3915): 25.7% | Lard stearin, lard oil, oleostearin, oleo-oil… (HS 1503): 24.9% | Fats of bovine animals, sheep or goats: raw or… (HS 1502): 19.5% | Metals; Gold, monetary (HS 7108) |
| South Sudan | Unused postage, revenue or similar stamps of… (HS 4907): 19.1% | Cereal groats and meal; Cereal pellets (HS 1103): 18.9% | Wood, coniferous; Wood (HS 4407): 18.3% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Sudan | Vegetables, leguminous: shelled or unshelled… (HS 0708): 11.6% | Hides and skins: raw (HS 4103): 10.2% | Flour and meal; Flour, meal and powder (HS 1106): 9.0% | Sheep: live; Goats: live (HS 0104) |
| Togo | Fruit, edible: fresh or dried (HS 0804): 31.6% | Tea, green; Tea, black (HS 0902): 21.6% | Blouses, shirts and shirt-blouses: women's or… (HS 6106): 20.9% | Petroleum oils and oils from bituminous… (HS 2710) |
| Tunisia | Iron or non-alloy steel (HS 7206): 26.2% | Fabrics, woven (HS 5515): 20.7% | Limestone flux: limestone and other calcareous… (HS 2521): 19.6% | Insulated electric conductors (HS 8544) |
| Uganda | Tin: unwrought, not alloyed; unwrought, alloys (HS 8001): 25.6% | Lead: waste and scrap (HS 7802): 22.9% | Bamboo used primarily for plaiting; Rattans used… (HS 1401): 19.2% | Metals; Gold, monetary (HS 7108) |
| United Rep. of Tanzania | Cobalt oxides and hydroxides: commercial cobalt… (HS 2822): 30.4% | Iron or non-alloy steel: bars and rods (HS 7215): 27.7% | Rags: used or new, scrap twine, cordage, rope… (HS 6310): 27.2% | Metals; Gold, monetary (HS 7108) |
| Zambia | Tin ores and concentrates (HS 2609): 33.4% | Cereals (HS 1008): 31.1% | Vegetable products (HS 1404): 29.5% | Copper: unrefined, copper anodes for… (HS 7402) |
| Zimbabwe | Oleaginous fruits; Oil seeds; Oil seeds and… (HS 1207): 21.0% | Lead: unwrought (HS 7801): 18.7% | Flour and meal; Flour, meal and powder (HS 1106): 13.3% | Metals; Gold, monetary (HS 7108) |

### Antarctica (1 countries)

| Most common product | Countries with it in top 3 |
|---|---|
| Meat preparations: sausages and similar products, of meat, meat offal or blood, and food preparations based on these products (HS 1601) | 1 |
| Rubber: vulcanised (other than hard rubber) (HS 4016) | 1 |
| Wood: cases, boxes, crates, drums, similar packings and cable-drums; pallets, box pallets and other load boards (HS 4415) | 1 |

Every country in Antarctica, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| Fr. South Antarctic Terr. | Meat preparations: sausages and similar… (HS 1601): 15.2% | Rubber: vulcanised (other than hard rubber) (HS 4016): 13.1% | Wood (HS 4415): 12.7% | Fish (HS 0303) |

### Asia (54 countries)

| Most common product | Countries with it in top 3 |
|---|---|
| Vermiculite, perlite and chlorites; Kieserite, epsomite (natural magnesium sulphates); Earth colours; Natural micaceous iron oxides; Mineral substances (HS 2530) | 4 |
| Collections and collectors' pieces: of zoological, botanical, mineralogical, anatomical, historical, archaeological, palaeontological, ethnographic or numismatic interest (HS 9705) | 4 |
| Unused postage, revenue or similar stamps of current or new issue in the country to which destined: stamp-impressed paper: cheque forms: banknotes, stock, share or bond certificates and the like (HS 4907) | 3 |
| Aluminium: waste and scrap (HS 7602) | 3 |
| Peel: of citrus fruit or melons (including watermelons), fresh, frozen, dried or provisionally preserved in brine, in sulphur water and other preservative solutions (HS 0814) | 2 |

Every country in Asia, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| Afghanistan | Vegetable oils; Vegetable fats and oils and… (HS 1515): 29.4% | Peel: of citrus fruit or melons (including… (HS 0814): 24.4% | Antimony ores and concentrates; Ores and… (HS 2617): 22.7% | Cotton: not carded or combed (HS 5201) |
| Armenia | Cloths; Life-jackets and life-belts; Textiles (HS 6307): 20.5% | Brassieres; …: whether or not knitted or crocheted (HS 6212): 17.9% | Carpets and other textile floor coverings: knotted (HS 5701): 16.0% | Metals; Gold, monetary (HS 7108) |
| Azerbaijan | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 10.9% | Liquorice roots used primarily in perfumery, in… (HS 1211): 9.7% | Jams, fruit jellies, marmalades, fruit or nut… (HS 2007): 9.4% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Bahrain | Yachts and other vessels; Sailboats; Motorboats… (HS 8903): 21.0% | Tanks, casks, drums, cans, boxes and similar… (HS 7310): 20.2% | Meat preparations: sausages and similar… (HS 1601): 16.1% | Petroleum oils and oils from bituminous… (HS 2710) |
| Bangladesh | Nuts, edible: fresh or dried (HS 0802): 18.6% | Fabrics (HS 6002): 17.6% | Fabrics, woven: of vegetable textile fibres… (HS 5311): 16.3% | T-shirts, singlets and other vests: knitted or… (HS 6109) |
| Bhutan | Vegetable preparations (HS 2005): 16.5% | Gliders and hang gliders; Balloons and… (HS 8801): 15.6% | Paintings, drawings and pastels; Artwork (HS 9701): 15.2% | Ferro-alloys (HS 7202) |
| Br. Indian Ocean Terr. | Copper: waste and scrap (HS 7404): 17.6% | Glass: cullet and other waste and scrap of… (HS 7001): 15.4% | Shawls, scarves, mufflers, mantillas, veils and… (HS 6117): 14.3% | Fish (HS 0303) |
| Brunei Darussalam | Aluminium: waste and scrap (HS 7602): 8.4% | Fish (HS 0303): 7.2% | Aircraft launching gear, deck-arrestor or… (HS 8805): 4.5% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Cambodia | Shawls, scarves, mufflers, mantillas, veils and… (HS 6214): 26.9% | Zinc dust; Zinc: powders and flakes (HS 7903): 19.8% | Zinc: waste and scrap (HS 7902): 17.8% | Jerseys, pullovers, cardigans, waistcoats and… (HS 6110) |
| China | Iron or non-alloy steel: semi-finished products… (HS 7207): 17.8% | Wood: railway or tramway sleepers (cross-ties) (HS 4406): 16.1% | Nickel: unwrought, not alloyed; unwrought, alloys (HS 7502): 10.3% | Transmission apparatus; Television cameras (HS 8525) |
| China, Hong Kong SAR | Silk: yarn spun from silk waste, not put up for… (HS 5005): 20.7% | Antimony ores and concentrates; Ores and… (HS 2617): 19.1% | Aldehydes: halogenated, sulphonated, nitrated or… (HS 2913): 18.9% | Metals; Gold, monetary (HS 7108) |
| China, Macao SAR | Ethylene polymers; …: waste, parings and scrap (HS 3915): 18.6% | Christmas festivity articles; Festive, carnival… (HS 9505): 14.9% | Hosiery; Hosiery and footwear (HS 6115): 14.9% | Jewellery (HS 7113) |
| Christmas Isds | Suits; Ensembles; …: women's or girls' (HS 6204): 20.7% | Aluminium: waste and scrap (HS 7602): 20.6% | Footwear (HS 6406): 20.3% | Fertilizers, mineral or chemical: phosphatic (HS 3103) |
| Cocos Isds | Aircraft and spacecraft (HS 8803): 25.8% | Copper: waste and scrap (HS 7404): 22.4% | Umbrellas and sun umbrellas (HS 6601): 22.2% | Machinery (HS 8477) |
| Cyprus | Vessels and other floating structures: for… (HS 8908): 27.9% | Copper (HS 7419): 18.9% | Sauces; Mustard flour and meal and prepared… (HS 2103): 18.8% | Petroleum oils and oils from bituminous… (HS 2710) |
| Dem. People's Rep. of Korea | Pigments; Enamels and glazes; Lustres; Glass (HS 3207): 15.9% | Textile fabrics: otherwise impregnated, coated… (HS 5907): 15.0% | Cotton: sewing thread (HS 5204): 14.0% | Wigs; False beards, eyebrows and eyelashes… (HS 6704) |
| Georgia | Collections and collectors' pieces: of… (HS 9705): 18.3% | Paints and varnishes: dispersed or dissolved in… (HS 3208): 17.5% | Railway or tramway locomotives or rolling stock… (HS 8607): 17.3% | Vehicles (HS 8703) |
| India | Rail locomotives; Rail locomotives and… (HS 8602): 27.9% | Railway or tramway maintenance or service… (HS 8604): 27.7% | Electrical apparatus; Crystals (HS 8541): 24.8% | Petroleum oils and oils from bituminous… (HS 2710) |
| Indonesia | Fishing vessels, factory ships and other… (HS 8902): 33.4% | Lead: unwrought (HS 7801): 23.4% | Unused postage, revenue or similar stamps of… (HS 4907): 17.3% | Coal; Briquettes, ovoids and similar solid fuels (HS 2701) |
| Iran | Vermiculite, perlite and chlorites; Kieserite… (HS 2530): 26.4% | Fabrics, woven and yarn: in sets, whether or not… (HS 6308): 20.1% | Rags: used or new, scrap twine, cordage, rope… (HS 6310): 19.5% | Ethylene polymers: in primary forms (HS 3901) |
| Iraq | Aluminium: waste and scrap (HS 7602): 6.1% | Collections and collectors' pieces: of… (HS 9705): 5.9% | Waters; Non-alcoholic beverages (HS 2202): 3.8% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Israel | Book-binding machinery: including book-sewing… (HS 8440): 22.0% | Base metals or silver: clad with gold, not… (HS 7109): 16.5% | Leather: without hair on (HS 4107): 15.6% | Electronic circuits; Electronic circuits and… (HS 8542) |
| Japan | Rags: used or new, scrap twine, cordage, rope… (HS 6310): 6.1% | Fibres: artificial staple fibres, carded, combed… (HS 5507): 5.3% | Clock movements: complete and assembled (HS 9109): 5.2% | Vehicles (HS 8703) |
| Jordan | Wood: tools, tool bodies, tool handles, broom or… (HS 4417): 23.0% | Iron of steel: barbed wire, twisted hoop or… (HS 7313): 17.9% | Salt (including table salt and denatured salt)… (HS 2501): 17.8% | Natural calcium phosphates, natural aluminium… (HS 2510) |
| Kazakhstan | Iron or non-alloy steel: bars and rods… (HS 7213): 21.1% | Ethylene polymers; …: waste, parings and scrap (HS 3915): 19.4% | Vermiculite, perlite and chlorites; Kieserite… (HS 2530): 18.5% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Kuwait | Reservoirs, tanks, vats and similar containers… (HS 7309): 13.7% | Food preparations (HS 1902): 13.4% | Handkerchiefs (HS 6213): 12.6% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Kyrgyzstan | Cocoa; Chocolate & other food preparations… (HS 1806): 19.2% | Stamps: postage or revenue: stamp-postmarks… (HS 9704): 18.1% | Vehicles: public transport type (carries 10 or… (HS 8702): 17.8% | Metals; Gold, monetary (HS 7108) |
| Lao People's Dem. Rep. | Gloves; …: knitted or crocheted (HS 6116): 19.6% | Cloths; Life-jackets and life-belts; Textiles (HS 6307): 19.2% | Garments: knitted or crocheted, n.e.s. in… (HS 6114): 18.2% | Electrical energy (HS 2716) |
| Lebanon | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 23.8% | Petroleum oils and oils from bituminous… (HS 2710): 20.1% ⚠ | Footwear: rubber or plastic outer soles and… (HS 6401): 18.6% | Vehicles (HS 8703) |
| Malaysia | Iron or steel (HS 7305): 17.3% | Metal-rolling mills (HS 8455): 13.8% | Beryllium; Chromium; Germanium; Vanadium… (HS 8112): 12.7% | Electronic circuits; Electronic circuits and… (HS 8542) |
| Maldives | Unused postage, revenue or similar stamps of… (HS 4907): 17.8% | Paper or paperboard: waste and scrap (HS 4707): 13.7% | Cruise ships, excursion boats and similar… (HS 8901): 11.8% | Helicopters; Aeroplanes and other aircraft… (HS 8802) |
| Mongolia | Animal products (HS 0511): 11.4% | Vermiculite, perlite and chlorites; Kieserite… (HS 2530): 10.6% | Oils: petroleum oils and oils obtained from… (HS 2709): 9.1% ⚠ | Coal; Briquettes, ovoids and similar solid fuels (HS 2701) |
| Myanmar | Hats and other headgear: plaited or made by… (HS 6504): 20.7% | Vegetables; Vegetables, leguminous; Vegetable… (HS 0710): 19.2% | Lamps (HS 8539): 19.1% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Nepal | Garments and clothing accessories: babies' (HS 6209): 22.6% | Garments: made up of knitted or crocheted… (HS 6113): 22.5% | Underpants and briefs; …: men's or boys' (HS 6207): 20.1% | Vegetable oils: soya-bean oil and its fractions (HS 1507) |
| Oman | Vessels and other floating structures: for… (HS 8908): 16.3% | Iron or steel, pig iron, spiegeleisen; Alloy… (HS 7205): 12.7% | Machinery; Lifts, skip hoists or escalators… (HS 8431): 11.2% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Other Asia, nes | Nickel: powders and flakes (HS 7504): 14.3% | Photographic plates, film, paper, paperboard and… (HS 3704): 8.1% | Fabrics, woven (HS 5408): 6.8% | Electronic circuits; Electronic circuits and… (HS 8542) |
| Pakistan | Fertilizers, mineral or chemical: phosphatic (HS 3103): 27.1% | Natural calcium phosphates, natural aluminium… (HS 2510): 24.1% | Glass (HS 7010): 22.5% | Bed linen; Table linen; Kitchen and toilet… (HS 6302) |
| Philippines | Weighing machines (HS 8423): 19.7% | Line telephony or telegraphy apparatus… (HS 8517): 18.9% | Rubber: inner tubes (HS 4013): 17.9% | Electronic circuits; Electronic circuits and… (HS 8542) |
| Qatar | Slag, dross: (other than granulated slag)… (HS 2619): 24.3% | Iron or steel (HS 7301): 14.4% | Parachutes (including dirigible) and rotochutes… (HS 8804): 13.8% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Rep. of Korea | Ceramic pipes, conduits, guttering and pipe… (HS 6906): 15.3% | Magnesium (HS 8104): 9.8% | Heterocyclic compounds (HS 2932): 8.9% | Electronic circuits; Electronic circuits and… (HS 8542) |
| Saudi Arabia | Slag, dross: (other than granulated slag)… (HS 2619): 27.9% | Flour and meal; Flour, meal and powder (HS 1106): 23.5% | Pumice stone; Emery, corundum, garnet and other… (HS 2513): 22.9% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Singapore | Phenol or phenol-alcohol derivatives (HS 2908): 19.1% | Watch straps, watch bands, watch bracelets, and… (HS 9113): 16.3% | Tools, hand: two or more of heading no. 8202 to… (HS 8206): 15.3% | Electronic circuits; Electronic circuits and… (HS 8542) |
| Sri Lanka | Handkerchiefs (HS 6213): 24.7% | Cocoa: shells, husks, skins and other cocoa waste (HS 1802): 19.6% | Peel: of citrus fruit or melons (including… (HS 0814): 18.4% | Tea, green; Tea, black (HS 0902) |
| State of Palestine | Unused postage, revenue or similar stamps of… (HS 4907): 23.6% | Jams, fruit jellies, marmalades, fruit or nut… (HS 2007): 22.3% | Salt (including table salt and denatured salt)… (HS 2501): 20.1% | Fruit, edible: fresh or dried (HS 0804) |
| Syria | Blouses, shirts and shirt-blouses: women's or… (HS 6106): 26.1% | Garments: knitted or crocheted, n.e.s. in… (HS 6114): 22.2% | Shirts: men's or boys' (HS 6205): 22.2% | Vegetable oils: olive oil and its fractions (HS 1509) |
| Tajikistan | Food preparations (HS 1902): 13.7% | Collections and collectors' pieces: of… (HS 9705): 12.6% | Honey: natural (HS 0409): 11.9% | Metals; Gold, monetary (HS 7108) |
| Thailand | Floor, wall or ceiling coverings (HS 3918): 22.7% | Metals (HS 7110): 18.5% | Clocks: instrument panel clocks and clocks of a… (HS 9104): 16.4% | Typewriters and word-processing machines… (HS 8473) |
| Timor-Leste | Reagents: composite diagnostic or laboratory… (HS 3822): 19.8% | Collections and collectors' pieces: of… (HS 9705): 15.6% | Reservoirs, tanks, vats and similar containers… (HS 7309): 15.3% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Turkmenistan | Oils: petroleum oils and oils obtained from… (HS 2709): 22.1% ⚠ | Oleaginous fruits; Oil seeds; Oil seeds and… (HS 1207): 14.6% | Vegetables, leguminous: shelled, dried (HS 0713): 12.5% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Türkiye | Dredgers; Floating or submersible drilling or… (HS 8905): 33.7% | Wool and hair (HS 5103): 28.8% | Base metals clad with silver: not further worked… (HS 7107): 28.4% | Vehicles (HS 8703) |
| United Arab Emirates | Vermiculite, perlite and chlorites; Kieserite… (HS 2530): 26.6% | Plastics: builders' ware (HS 3925): 19.9% | Copper (HS 7406): 19.4% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Uzbekistan | Petroleum oils and oils from bituminous… (HS 2710): 20.4% ⚠ | Meat and edible offal; Offal, edible (HS 0207): 19.6% | Iron ores and concentrates; Iron pyrites (HS 2601): 18.8% | Metals; Gold, monetary (HS 7108) |
| Viet Nam | Glass cubes and other glass smallwares… (HS 7016): 24.2% | Nickel ores and concentrates (HS 2604): 19.6% | Sulphites; Thiosulphates (HS 2832): 16.9% | Transmission apparatus; Television cameras (HS 8525) |
| Yemen | Tobacco, (not stemmed or stripped); Tobacco… (HS 2401): 25.7% ⚠ | Leather: goat or kid skin, without hair on (HS 4106): 15.5% | Lead ores and concentrates (HS 2607): 15.1% | Ferrous waste and scrap; Ferrous products (HS 7204) |

### Europe (42 countries)

| Most common product | Countries with it in top 3 |
|---|---|
| Tapestries: hand-woven, (gobelins, flanders, aubusson, beauvais and the like) and needle-worked tapestries (eg petit point, cross-stitch) whether or not made up (HS 5805) | 5 |
| Hemp (cannabis sativa L.): raw or retted, but not spun; processed (other than retted) (but not spun), true hemp tow and waste (including yarn waste and garnetted stock) (HS 5302) | 3 |
| Base metals, silver or gold, clad with platinum: not further worked than semi-manufactured (HS 7111) | 3 |
| Photographic laboratory apparatus and equipment; Photographic laboratory apparatus and equipment (including cinematographic) (HS 9010) | 3 |
| Cereals: rye (HS 1002) | 2 |

Every country in Europe, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| Albania | Rags: used or new, scrap twine, cordage, rope… (HS 6310): 25.6% | Reservoirs, tanks, vats and similar containers… (HS 7309): 21.0% | Flour and meal; Flour, meal and powder (HS 1106): 19.6% | Footwear (HS 6406) |
| Andorra | Mechano-therapy appliances; Therapeutic… (HS 9019): 22.3% | Aluminium (HS 7616): 22.1% | Fish (HS 0303): 21.5% | Electronic circuits; Electronic circuits and… (HS 8542) |
| Austria | Cocoa: paste (HS 1803): 32.9% | Railway or tramway coaches: passenger coaches… (HS 8605): 29.1% | Silk yarn and yarn spun from silk waste: put up… (HS 5006): 28.3% | Blood; Vaccines; Toxins, cultures of… (HS 3002) |
| Belarus | Waters; Non-alcoholic beverages (HS 2202): 25.5% | Animal products (HS 0511): 24.8% | Vegetables; Vegetables, leguminous; Vegetable… (HS 0710): 22.7% | Fertilizers, mineral or chemical: potassic (HS 3104) |
| Belgium | Antimony ores and concentrates; Ores and… (HS 2617): 29.9% | Yarn: of coarse animal hair or of horsehair… (HS 5110): 17.6% | Rafts; Floating structures (HS 8907): 17.1% | Petroleum oils and oils from bituminous… (HS 2710) |
| Bosnia Herzegovina | Antimony ores and concentrates; Ores and… (HS 2617): 25.7% | Cotton yarn: (not sewing thread) (HS 5207): 23.8% | Handkerchiefs (HS 6213): 21.8% | Electrical energy (HS 2716) |
| Bulgaria | Chemical products: tall oil, whether or not… (HS 3803): 32.5% | Cork: natural cork, debacked or roughly squared… (HS 4502): 27.8% | Titanium oxides (HS 2823): 26.2% | Petroleum oils and oils from bituminous… (HS 2710) |
| Croatia | Clocks: instrument panel clocks and clocks of a… (HS 9104): 28.6% | Musical boxes; Fairground and mechanical street… (HS 9208): 26.8% | Cereals: rye (HS 1002): 22.9% | Medicaments: packaged for retail sale (HS 3004) |
| Czechia | Acids: carboxylic acids (HS 2918): 20.9% | Photographic plates, film, paper, paperboard and… (HS 3704): 18.0% | Fibres: artificial staple fibres, carded, combed… (HS 5507): 17.7% | Vehicles (HS 8703) |
| Denmark | Wool and hair (HS 5103): 28.3% | Hooks, eyes and eyelets; Rivets; …: of base metal (HS 8308): 27.3% | Clock cases and similar cases for other goods of… (HS 9112): 19.4% | Medicaments: packaged for retail sale (HS 3004) |
| Estonia | Gliders and hang gliders; Balloons and… (HS 8801): 32.1% | Nuclear reactors; Machinery and apparatus; Fuel… (HS 8401): 32.1% | Globes; Maps and hydrographic or similar charts (HS 4905): 28.4% | Vehicles (HS 8703) |
| Finland | Paper pulp: filter blocks, slabs and plates of… (HS 4812): 24.3% | Machinery and apparatus (HS 8468): 21.8% | Degras: residues resulting from the treatment of… (HS 1522): 21.6% | Petroleum oils and oils from bituminous… (HS 2710) |
| France | Photographic laboratory apparatus and equipment… (HS 9010): 20.3% | Base metals, silver or gold, clad with platinum… (HS 7111): 17.6% | Nickel: unwrought, not alloyed; unwrought, alloys (HS 7502): 12.5% | Helicopters; Aeroplanes and other aircraft… (HS 8802) |
| Germany | Base metals, silver or gold, clad with platinum… (HS 7111): 16.1% | Hemp (cannabis sativa L.) (HS 5302): 15.7% | Leather or composition leather: parings and… (HS 4110): 11.4% | Vehicles (HS 8703) |
| Gibraltar | Cameras, cinematographic; Projectors… (HS 9007): 18.9% | Alcoholic preparations; Spirits obtained by… (HS 2208): 17.2% | Unused postage, revenue or similar stamps of… (HS 4907): 13.5% | Petroleum oils and oils from bituminous… (HS 2710) |
| Greece | Hemp (cannabis sativa L.) (HS 5302): 27.3% | Lead: waste and scrap (HS 7802): 26.1% | Pearls; Stones (HS 7116): 24.3% | Petroleum oils and oils from bituminous… (HS 2710) |
| Hungary | Photo-copying apparatus; Thermo-copying… (HS 9009): 22.1% | Music: printed or in manuscript, whether or not… (HS 4904): 16.8% | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 15.8% | Vehicles (HS 8703) |
| Iceland | Glass: cullet and other waste and scrap of… (HS 7001): 26.8% | Rafts; Floating structures (HS 8907): 18.3% | Yachts and other vessels; Sailboats; Motorboats… (HS 8903): 16.8% | Aluminium: unwrought (HS 7601) |
| Ireland | Extracts and juices: of meat, fish or… (HS 1603): 11.8% | Globes; Maps and hydrographic or similar charts (HS 4905): 11.5% | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 11.0% | Blood; Vaccines; Toxins, cultures of… (HS 3002) |
| Italy | Cereals: rye (HS 1002): 21.3% | Coin (other than gold coin), not being legal… (HS 7118): 15.1% | Vegetable oils: ground-nut oil and its fractions (HS 1508): 10.9% | Medicaments: packaged for retail sale (HS 3004) |
| Latvia | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 24.4% | Rubber: ebonite and other hard rubbers in all… (HS 4017): 24.1% | Presses, crushers and similar machinery: used in… (HS 8435): 23.0% | Wood, coniferous; Wood (HS 4407) |
| Lithuania | Turbines (HS 8406): 28.0% | Plans and drawings: for architectural… (HS 4906): 27.7% | Lead (HS 7804): 26.8% | Petroleum oils and oils from bituminous… (HS 2710) |
| Luxembourg | Hand sieves and hand riddles (HS 9604): 25.3% | Ceramic pipes, conduits, guttering and pipe… (HS 6906): 23.1% | Rubber: unvulcanised (HS 4006): 22.5% | Iron or non-alloy steel (HS 7216) |
| Malta | Food preparations (HS 1904): 19.5% | Swimwear; Ski suits; Track suits and other… (HS 6211): 17.7% | Stamps: postage or revenue: stamp-postmarks… (HS 9704): 15.9% | Petroleum oils and oils from bituminous… (HS 2710) |
| Montenegro | Vegetable oils; Vegetable fats and oils and… (HS 1515): 24.6% | Vegetables: cucumbers and gherkins, fresh or… (HS 0707): 21.5% | Wood: not thicker than 6mm (HS 4408): 18.6% | Electrical energy (HS 2716) |
| Netherlands | Nuclear reactors; Machinery and apparatus; Fuel… (HS 8401): 25.0% | Silversmiths' wares; Goldsmiths' wares… (HS 7114): 20.4% | Base metals or silver: clad with gold, not… (HS 7109): 13.5% | Petroleum oils and oils from bituminous… (HS 2710) |
| North Macedonia | Nuts; Nuts and other seeds; Fruit; Palm hearts… (HS 2008): 20.2% | Vegetable saps and extracts; Pectic substances… (HS 1302): 17.4% | Quicklime; Slaked lime; Hydraulic lime… (HS 2522): 17.4% | Catalysts, supported; Reaction initiators… (HS 3815) |
| Norway | Electric generating sets; Electric rotary… (HS 8502): 18.4% | Meat and edible meat offal: fresh, chilled or… (HS 0208): 16.1% | Fabrics, woven: of coarse animal hair or of… (HS 5113): 15.4% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Poland | Photographic laboratory apparatus and equipment… (HS 9010): 25.2% | Generators (HS 8405): 16.6% | Railway or tramway maintenance or service… (HS 8604): 14.6% | Vehicles (HS 8708) |
| Portugal | Nitrile-function compounds (HS 2926): 28.6% | Gliders and hang gliders; Balloons and… (HS 8801): 26.3% | Fabrics, woven: of metal thread and metallised… (HS 5809): 23.5% | Vehicles (HS 8703) |
| Rep. of Moldova | Stamps: postage or revenue: stamp-postmarks… (HS 9704): 21.2% | Margarine; Edible mixtures or preparations of… (HS 1517): 19.2% | Lead: articles n.e.s. in chapter 78 (HS 7806): 17.8% | Insulated electric conductors (HS 8544) |
| Romania | Yarn: metallised, whether or not gimped, of… (HS 5605): 26.8% | Vehicles: for transport of goods (HS 8704): 23.6% | Leather or composition leather: parings and… (HS 4110): 22.3% | Vehicles (HS 8703) |
| Russian Federation | Sugars; Sucrose: in solid form (HS 1701): 26.3% | Copper: waste and scrap (HS 7404): 21.0% | Oils of fish; Fats and oils and their fractions (HS 1504): 21.0% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| San Marino | Millstones and grindstones; Millstones… (HS 6804): 19.0% | Tarpaulins, awnings and sunblinds; Tents; Sails… (HS 6306): 18.0% | Pearls; Stones (HS 7116): 17.8% | Dish washing machines; Machinery (HS 8422) |
| Serbia | Carbon paper; Paper (HS 4816): 21.7% | Cinematographic film: exposed and developed (HS 3706): 19.7% | Chlorates; Perchlorates (HS 2829): 19.4% | Insulated electric conductors (HS 8544) |
| Slovakia | Railway or tramway maintenance or service… (HS 8604): 26.5% | Wood pulp: chemical wood pulp, dissolving grades (HS 4702): 26.1% | Hemp (cannabis sativa L.) (HS 5302): 25.1% | Vehicles (HS 8703) |
| Slovenia | Titanium oxides (HS 2823): 19.4% | Antimony: articles thereof, including waste and… (HS 8110): 17.3% | Sound reproducing apparatus: not incorporating a… (HS 8519): 17.3% | Medicaments: packaged for retail sale (HS 3004) |
| Spain | Railway or tramway goods vans and wagons: not… (HS 8606): 34.9% | Fabrics, woven: of metal thread and metallised… (HS 5809): 21.8% | Plans and drawings: for architectural… (HS 4906): 21.4% | Vehicles (HS 8703) |
| Sweden | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 21.8% | Inorganic compounds n.e.s. (including distilled… (HS 2851): 19.9% | Clocks: with watch movements, excluding… (HS 9103): 17.8% | Vehicles (HS 8703) |
| Switzerland | Boilers (HS 8402): 17.1% | Cocoa: butter, fat and oil (HS 1804): 15.0% | Phenol or phenol-alcohol derivatives (HS 2908): 14.0% | Metals; Gold, monetary (HS 7108) |
| Ukraine | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 20.1% | Fruit, edible (HS 0805): 18.3% | Aircraft launching gear, deck-arrestor or… (HS 8805): 18.1% | Cereals: maize (corn) (HS 1005) |
| United Kingdom | Photographic laboratory apparatus and equipment… (HS 9010): 18.7% | Silk: raw silk (not thrown) (HS 5002): 18.3% | Base metals, silver or gold, clad with platinum… (HS 7111): 17.7% | Vehicles (HS 8703) |

### North America (36 countries)

| Most common product | Countries with it in top 3 |
|---|---|
| Glass: cullet and other waste and scrap of glass, glass in the mass (HS 7001) | 6 |
| Ferrous waste and scrap; Ferrous products (HS 7204) | 5 |
| Copper: waste and scrap (HS 7404) | 5 |
| Ethylene polymers; Styrene polymers; Vinyl chloride polymers; Plastics n.e.s. in heading no. 3915: waste, parings and scrap (HS 3915) | 4 |
| Aluminium: waste and scrap (HS 7602) | 4 |

Every country in North America, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| Anguilla | Glues or adhesives; Adhesives; …: prepared (HS 3506): 16.4% | Ferrous waste and scrap; Ferrous products (HS 7204): 15.3% | Glass: cullet and other waste and scrap of… (HS 7001): 15.3% | Medicaments: packaged for retail sale (HS 3004) |
| Antigua and Barbuda | Glass: cullet and other waste and scrap of… (HS 7001): 22.0% | Collections and collectors' pieces: of… (HS 9705): 21.6% | Ethylene polymers; …: waste, parings and scrap (HS 3915): 21.0% | Cruise ships, excursion boats and similar… (HS 8901) |
| Aruba | Ethylene polymers; …: waste, parings and scrap (HS 3915): 27.4% | Rafts; Floating structures (HS 8907): 18.1% | Glass: cullet and other waste and scrap of… (HS 7001): 17.2% | Jewellery (HS 7113) |
| Bahamas | Instruments, apparatus and models: designed for… (HS 9023): 11.6% | Aluminium: waste and scrap (HS 7602): 11.0% | Metals (HS 7112): 10.8% | Petroleum oils and oils from bituminous… (HS 2710) |
| Barbados | Globes; Maps and hydrographic or similar charts (HS 4905): 24.4% | Combs, hair slides and the like; Hairpins… (HS 9615): 22.1% | Vegetable oils; Vegetable fats and oils and… (HS 1515): 21.5% | Alcoholic preparations; Spirits obtained by… (HS 2208) |
| Belize | Vegetable oils; Vegetable fats and oils and… (HS 1515): 24.2% | Copper: waste and scrap (HS 7404): 21.2% | Meat preparations (HS 1602): 18.9% | Sugars; Sucrose: in solid form (HS 1701) |
| Bermuda | Paper and paperboard (HS 4821): 16.3% | Waters (HS 2201): 15.3% | Printed matter (HS 4911): 15.3% | Cruise ships, excursion boats and similar… (HS 8901) |
| Bonaire | Alcoholic preparations; Spirits obtained by… (HS 2208): 25.9% | Paintings, drawings and pastels; Artwork (HS 9701): 20.3% | Printed matter (HS 4901): 14.2% | Petroleum oils and oils from bituminous… (HS 2710) |
| Br. Virgin Isds | Lead: waste and scrap (HS 7802): 12.5% | Glass: cullet and other waste and scrap of… (HS 7001): 10.5% | Ethylene polymers; …: waste, parings and scrap (HS 3915): 10.1% | Paintings, drawings and pastels; Artwork (HS 9701) |
| Canada | Head-bands, linings, covers, hat foundations… (HS 6507): 31.1% | Dairy produce (HS 0403): 29.9% | Vermiculite, perlite and chlorites; Kieserite… (HS 2530): 29.5% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Cayman Isds | Collections and collectors' pieces: of… (HS 9705): 14.1% | Petroleum gases and other gaseous hydrocarbons (HS 2711): 12.1% | Aluminium: waste and scrap (HS 7602): 10.5% | Yachts and other vessels; Sailboats; Motorboats… (HS 8903) |
| Costa Rica | Degras: residues resulting from the treatment of… (HS 1522): 15.0% | Apparatus based on the use of x-rays, including… (HS 9022): 14.6% | Eggs (HS 0408): 13.6% | Medical, surgical instruments and appliances… (HS 9018) |
| Cuba | Juices: unfermented (HS 2009): 14.1% | Reagents: composite diagnostic or laboratory… (HS 3822): 13.6% | Uranium; Radioactive elements, isotopes… (HS 2844): 13.0% ⚠ | Cigars, cheroots and cigarillos; Cigarettes… (HS 2402) |
| Curaçao | Chalk (HS 2509): 21.1% | Globes; Maps and hydrographic or similar charts (HS 4905): 20.5% | Sauces; Mustard flour and meal and prepared… (HS 2103): 19.7% | Diamonds (HS 7102) |
| Dominica | Unused postage, revenue or similar stamps of… (HS 4907): 22.8% | Vegetables, root: fresh or chilled (HS 0706): 21.1% | Stamps: postage or revenue: stamp-postmarks… (HS 9704): 20.0% | Iron or non-alloy steel (HS 7216) |
| Dominican Rep. | Waters (HS 2201): 22.8% | Dog or cat food: used in animal feeding (HS 2309): 22.7% | Vegetables: dried (HS 0712): 20.6% | Medical, surgical instruments and appliances… (HS 9018) |
| El Salvador | Degras: residues resulting from the treatment of… (HS 1522): 23.4% | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 22.0% | Hand sieves and hand riddles (HS 9604): 20.9% | T-shirts, singlets and other vests: knitted or… (HS 6109) |
| Greenland | Ferrous waste and scrap; Ferrous products (HS 7204): 21.0% | Rafts; Floating structures (HS 8907): 18.6% | Yachts and other vessels; Sailboats; Motorboats… (HS 8903): 13.9% | Fish (HS 0303) |
| Grenada | Yachts and other vessels; Sailboats; Motorboats… (HS 8903): 30.4% | Juices: unfermented (HS 2009): 28.7% | Rags: used or new, scrap twine, cordage, rope… (HS 6310): 28.6% | Spices: nutmeg; mace; cardamoms (HS 0908) |
| Guatemala | Vegetable oils; Vegetable fats and oils and… (HS 1515): 25.9% | Fabrics, woven and yarn: in sets, whether or not… (HS 6308): 25.2% | Vinegar and substitutes for vinegar: obtained… (HS 2209): 21.7% | Fruit, edible: bananas, (including plantains)… (HS 0803) |
| Haiti | Garments and clothing accessories: babies' (HS 6111): 18.9% | Nuts; Nuts and other seeds; Fruit; Palm hearts… (HS 2008): 17.7% | Garments: made up of knitted or crocheted… (HS 6113): 16.8% | T-shirts, singlets and other vests: knitted or… (HS 6109) |
| Honduras | Lead: waste and scrap (HS 7802): 21.5% | Vegetable saps and extracts; Pectic substances… (HS 1302): 19.3% | Fertilizers, mineral or chemical (HS 3102): 18.6% | Insulated electric conductors (HS 8544) |
| Jamaica | Cocoa beans: whole or broken, raw or roasted (HS 1801): 23.1% | Wood: split poles, piles, pickets, stakes… (HS 4404): 22.8% | Quicklime; Slaked lime; Hydraulic lime… (HS 2522): 20.8% | Aluminium oxide; Aluminium hydroxide (HS 2818) |
| Mexico | Rail locomotives (HS 8601): 16.1% | Cinematographic film: exposed and developed (HS 3706): 11.4% | Chlorine; Iodine; Fluorine: bromine (HS 2801): 10.5% | Vehicles (HS 8703) |
| Montserrat | Copper: waste and scrap (HS 7404): 30.6% | Ferrous waste and scrap; Ferrous products (HS 7204): 29.0% | Glass: cullet and other waste and scrap of… (HS 7001): 20.8% | Data processing machines; Digital processing… (HS 8471) |
| Nicaragua | Slips and petticoats; …: women's or girls' (HS 6208): 23.8% | Underpants and briefs; …: men's or boys' (HS 6107): 19.6% | Cereal groats and meal; Cereal pellets (HS 1103): 19.5% | Metals; Gold, monetary (HS 7108) |
| Panama | Zinc: waste and scrap (HS 7902): 19.5% | Cloths; Life-jackets and life-belts; Textiles (HS 6307): 17.3% | Sculptures and statuary: original, in any material (HS 9703): 17.1% | Cruise ships, excursion boats and similar… (HS 8901) |
| Saint Barthélemy | Ferrous waste and scrap; Ferrous products (HS 7204): 29.1% | Aluminium: waste and scrap (HS 7602): 27.9% | Copper: waste and scrap (HS 7404): 22.8% | Jewellery (HS 7113) |
| Saint Kitts and Nevis | Copper: waste and scrap (HS 7404): 41.9% | Paper or paperboard: waste and scrap (HS 4707): 19.4% | Collections and collectors' pieces: of… (HS 9705): 19.1% | Helicopters; Aeroplanes and other aircraft… (HS 8802) |
| Saint Lucia | Vegetables (HS 0709): 26.1% | Hair preparations (HS 3305): 25.4% | Rangefinders; Surveying equipment (HS 9015): 24.3% | Petroleum oils and oils from bituminous… (HS 2710) |
| Saint Maarten | Glass; Glass mirrors (HS 7009): 23.6% | Ties, bow ties and cravats (HS 6215): 22.2% | Wood (HS 4421): 21.5% | Ferrous waste and scrap; Ferrous products (HS 7204) |
| Saint Pierre and Miquelon | Ferrous waste and scrap; Ferrous products (HS 7204): 24.5% | Plastics; Ethylene polymers (HS 3923): 24.2% | Food preparations (HS 1905): 16.6% | Crustacean preparations; Molluscs and other… (HS 1605) |
| Saint Vincent and the Grenadines | Glass: cullet and other waste and scrap of… (HS 7001): 22.7% | Containers: (including containers for transport… (HS 8609): 21.8% | Solvents and thinners: organic composite… (HS 3814): 20.4% | Cruise ships, excursion boats and similar… (HS 8901) |
| Trinidad and Tobago | Aluminium: waste and scrap (HS 7602): 14.7% | Pile-drivers and pile-extractors; Snow-ploughs… (HS 8430): 11.4% | Copper: waste and scrap (HS 7404): 11.2% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Turks and Caicos Isds | Vegetable preparations (HS 2005): 22.6% | Ethylene polymers; …: waste, parings and scrap (HS 3915): 20.6% | Fabrics, woven: containing 85% or more by weight… (HS 5209): 19.8% | Petroleum oils and oils from bituminous… (HS 2710) |
| USA | Antimony ores and concentrates; Ores and… (HS 2617): 29.8% | Gut articles (HS 4206): 17.7% | Iron or non-alloy steel (HS 7206): 14.8% | Oils: petroleum oils and oils obtained from… (HS 2709) |

### Oceania (25 countries)

| Most common product | Countries with it in top 3 |
|---|---|
| Copper: waste and scrap (HS 7404) | 5 |
| Glass: cullet and other waste and scrap of glass, glass in the mass (HS 7001) | 4 |
| Ferrous waste and scrap; Ferrous products (HS 7204) | 4 |
| Aluminium: waste and scrap (HS 7602) | 4 |
| Ethylene polymers; Styrene polymers; Vinyl chloride polymers; Plastics n.e.s. in heading no. 3915: waste, parings and scrap (HS 3915) | 3 |

Every country in Oceania, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| American Samoa | Food preparations (HS 1904): 21.8% | Aluminium: waste and scrap (HS 7602): 21.5% | Paper and paperboard (HS 4819): 20.0% | Flours, meals and pellets (HS 2301) |
| Australia | Natural calcium phosphates, natural aluminium… (HS 2510): 38.9% | Molybdenum ores and concentrates (HS 2613): 34.2% | Copper (HS 7401): 29.2% | Iron ores and concentrates; Iron pyrites (HS 2601) |
| Cook Isds | Rubber: vulcanised (other than hard rubber) (HS 4016): 13.6% | Aluminium: waste and scrap (HS 7602): 13.1% | Blouses, shirts and shirt-blouses: women's or… (HS 6206): 11.4% | Yachts and other vessels; Sailboats; Motorboats… (HS 8903) |
| FS Micronesia | Vegetables: tomatoes, fresh or chilled (HS 0702): 11.8% | Molluscs; Molluscs and other aquatic invertebrates (HS 0307): 10.4% | Crustacean preparations; Molluscs and other… (HS 1605): 8.5% | Fish (HS 0303) |
| Fiji | Cotton: sewing thread (HS 5204): 24.5% | Gliders and hang gliders; Balloons and… (HS 8801): 23.5% | Tugs and pusher craft (HS 8904): 22.8% | Waters (HS 2201) |
| French Polynesia | Ethylene polymers; …: waste, parings and scrap (HS 3915): 18.6% | Glass: cullet and other waste and scrap of… (HS 7001): 18.3% | Pebbles, gravel, broken or crushed stone… (HS 2517): 17.2% | Pearls (HS 7101) |
| Guam | Garments (HS 6210): 19.5% | Juices: unfermented (HS 2009): 18.4% | Blouses, shirts and shirt-blouses: women's or… (HS 6106): 18.2% | Ferrous waste and scrap; Ferrous products (HS 7204) |
| Kiribati | Rangefinders; Surveying equipment (HS 9015): 13.1% | Fish (HS 0302): 8.7% | Molluscs; Molluscs and other aquatic invertebrates (HS 0307): 7.7% | Fish (HS 0303) |
| Marshall Isds | Clothing: worn, and other worn articles (HS 6309): 11.1% | Ferrous waste and scrap; Ferrous products (HS 7204): 6.9% | Containers: (including containers for transport… (HS 8609): 6.6% | Cruise ships, excursion boats and similar… (HS 8901) |
| N. Mariana Isds | Ships' propellers and blades therefor; Machinery (HS 8485): 23.7% | Rubber: vulcanised (other than hard rubber) (HS 4016): 20.4% | Heaters; Sterilizers; Dryers; Distilling or… (HS 8419): 18.9% | Ferrous waste and scrap; Ferrous products (HS 7204) |
| Nauru | Ships' propellers and blades therefor; Machinery (HS 8485): 11.7% | Suits; …: men's or boys', knitted or crocheted (HS 6103): 10.9% | Coats: women's or girls' overcoats, car-coats… (HS 6102): 9.9% | Fish (HS 0303) |
| New Caledonia | Lead: waste and scrap (HS 7802): 16.2% | Collections and collectors' pieces: of… (HS 9705): 9.8% | Liquorice roots used primarily in perfumery, in… (HS 1211): 9.7% | Ferro-alloys (HS 7202) |
| New Zealand | Hemp (cannabis sativa L.) (HS 5302): 22.2% | Mattress supports; Mattresses; Sleeping bags… (HS 9404): 21.5% | Chassis: fitted with engines, for the motor… (HS 8706): 19.7% | Dairy produce: milk and cream (HS 0402) |
| Niue | Aircraft and spacecraft (HS 8803): 24.7% | Ferrous waste and scrap; Ferrous products (HS 7204): 23.3% | Copper: waste and scrap (HS 7404): 19.2% | Abrasive powder or grain: natural or artificial (HS 6805) |
| Norfolk Isds | Copper: waste and scrap (HS 7404): 38.8% | Glass: cullet and other waste and scrap of… (HS 7001): 21.5% | Bicycles and other cycles: including delivery… (HS 8712): 21.3% | Rubber; Balata, gutta-percha, guayule, chicle… (HS 4001) |
| Palau | Suits; Ensembles; …: women's or girls' (HS 6204): 16.1% | Suits; …: women's or girls', knitted or crocheted (HS 6104): 14.8% | Oils, essential; Resinoids (HS 3301): 13.3% | Yachts and other vessels; Sailboats; Motorboats… (HS 8903) |
| Papua New Guinea | Cruise ships, excursion boats and similar… (HS 8901): 21.7% | Collections and collectors' pieces: of… (HS 9705): 21.4% | Ferrous waste and scrap; Ferrous products (HS 7204): 20.0% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Pitcairn | Copper: waste and scrap (HS 7404): 32.3% | Ferrous waste and scrap; Ferrous products (HS 7204): 23.0% | Aluminium: waste and scrap (HS 7602): 22.9% | Petroleum oils and oils from bituminous… (HS 2710) |
| Samoa | Ethylene polymers; …: waste, parings and scrap (HS 3915): 29.0% | Jams, fruit jellies, marmalades, fruit or nut… (HS 2007): 27.0% | Oral or dental hygiene preparations (HS 3306): 24.7% | Insulated electric conductors (HS 8544) |
| Solomon Isds | Copper: waste and scrap (HS 7404): 17.5% | Containers: (including containers for transport… (HS 8609): 15.7% | Animal products (HS 0511): 13.8% | Wood (HS 4403) |
| Tokelau | Aluminium: structures (excluding prefabricated… (HS 7610): 20.0% | Blouses, shirts and shirt-blouses: women's or… (HS 6106): 15.9% | Cigars, cheroots and cigarillos; Cigarettes… (HS 2402): 15.7% ⚠ | Vehicles (HS 8703) |
| Tonga | Glass: cullet and other waste and scrap of… (HS 7001): 23.4% | Ethylene polymers; …: waste, parings and scrap (HS 3915): 21.0% | Waters; Non-alcoholic beverages (HS 2202): 19.3% | Petroleum oils and oils from bituminous… (HS 2710) |
| Tuvalu | Furniture (HS 9403): 16.2% | Reagents: composite diagnostic or laboratory… (HS 3822): 9.4% | Glass: cullet and other waste and scrap of… (HS 7001): 6.9% | Fish (HS 0303) |
| Vanuatu | Aluminium: waste and scrap (HS 7602): 18.1% | Rafts; Floating structures (HS 8907): 15.6% | Lead: waste and scrap (HS 7802): 13.4% | Fish (HS 0303) |
| Wallis and Futuna Isds | Jewellery (HS 7113): 38.7% | Food preparations (HS 1905): 32.6% | Copper: waste and scrap (HS 7404): 29.7% | Vehicles (HS 8703) |

### South America (13 countries)

| Most common product | Countries with it in top 3 |
|---|---|
| Tapestries: hand-woven, (gobelins, flanders, aubusson, beauvais and the like) and needle-worked tapestries (eg petit point, cross-stitch) whether or not made up (HS 5805) | 3 |
| Cereals: maize (corn), seed; maize (corn), other than seed (HS 1005) | 2 |
| Lead: waste and scrap (HS 7802) | 2 |
| Collections and collectors' pieces: of zoological, botanical, mineralogical, anatomical, historical, archaeological, palaeontological, ethnographic or numismatic interest (HS 9705) | 2 |
| Fish: fillets and other fish meat, fresh or chilled (whether or not minced); fillets, frozen; fish meat n.e.s. in heading no. 0304 (whether or not minced), fresh, chilled or frozen (HS 0304) | 1 |

Every country in South America, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| Argentina | Alcohols (HS 2905): 26.0% | Iron: in pigs, blocks or other primary forms (HS 7201): 22.0% | Chassis: fitted with engines, for the motor… (HS 8706): 19.5% | Oil-cake and other solid residues: whether or… (HS 2304) |
| Bolivia (Plurinational State of) | Cocoa: shells, husks, skins and other cocoa waste (HS 1802): 18.8% | Cereals: maize (corn) (HS 1005): 17.3% | Cereal flours (HS 1102): 16.0% | Petroleum gases and other gaseous hydrocarbons (HS 2711) |
| Brazil | Zinc ores and concentrates (HS 2608): 41.3% | Cereals: grain sorghum (HS 1007): 34.7% | Lead: waste and scrap (HS 7802): 24.0% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Chile | Wood pulp: semi-chemical (HS 4705): 21.1% | Lead: waste and scrap (HS 7802): 20.6% | Copper (HS 7406): 15.0% | Copper ores and concentrates (HS 2603) |
| Colombia | Dairy produce: milk and cream (HS 0402): 22.1% | Iron or non-alloy steel (HS 7206): 20.1% | Soups and broths and preparations therefor… (HS 2104): 19.7% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Ecuador | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 18.7% | Molluscs; Molluscs and other aquatic invertebrates (HS 0307): 15.6% | Zinc: oxide and peroxide (HS 2817): 15.2% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Falkland Isds (Malvinas) | Collections and collectors' pieces: of… (HS 9705): 9.9% | Crustacean preparations; Molluscs and other… (HS 1605): 5.4% | Crustaceans (HS 0306): 4.9% | Molluscs; Molluscs and other aquatic invertebrates (HS 0307) |
| Guyana | Reagents: composite diagnostic or laboratory… (HS 3822): 12.2% | Fish (HS 0304): 10.7% | Bran, sharps and other residues (HS 2302): 9.5% | Oils: petroleum oils and oils obtained from… (HS 2709) |
| Paraguay | Metals; Gold, monetary (HS 7108): 20.5% | Suits; Ensembles; …: men's or boys' (HS 6203): 18.2% | Collections and collectors' pieces: of… (HS 9705): 18.1% | Soya beans: whether or not broken (HS 1201) |
| Peru | Vessels and other floating structures: for… (HS 8908): 24.6% | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 24.5% | Yarn (HS 5308): 24.5% | Copper ores and concentrates (HS 2603) |
| Suriname | Ethylene polymers; …: waste, parings and scrap (HS 3915): 9.7% | Rafts; Floating structures (HS 8907): 9.3% | Wheat or meslin flour (HS 1101): 9.0% | Metals; Gold, monetary (HS 7108) |
| Uruguay | Tapestries: hand-woven, (gobelins, flanders… (HS 5805): 19.9% | Cereals: maize (corn) (HS 1005): 15.5% | Zinc: waste and scrap (HS 7902): 15.1% | Wood pulp: chemical wood pulp, soda or sulphate… (HS 4703) |
| Venezuela | Petroleum oils and oils from bituminous… (HS 2710): 17.6% ⚠ | Zirconium ores and concentrates; Niobium… (HS 2615): 8.5% | Nuts, edible: fresh or dried, whether or not… (HS 0801): 7.9% | Oils: petroleum oils and oils obtained from… (HS 2709) |

## India (non-commercial licence, CC BY-NC-SA 4.0)

![India states](img/india_states_common_top3.png)

Every state and union territory, with its three highest-ranked opportunities.

| State | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Largest strength |
|---|---|---|---|---|
| Andaman Nicobar Islands | Processing of meat: 52.8% | Broadcasting, publishing, gambling, and sports: 47.2% | Construction installation and rentals: 46.3% | Retail of food, beverages, and tobacco |
| Andhra Pradesh | Pipline transport: 37.8% | Inland water transport: 24.8% | Manufacture of man-made fibers: 18.9% | Retail of food, beverages, and tobacco |
| Arunachal Pradesh | Inland water transport: 33.8% | Travel agency and tours: 30.8% | Research and scientific services: 13.1% | Education |
| Assam | Processing of meat: 46.4% | Mining and quarrying: 32.1% | Electric power generation and distribution: 26.3% | Retail in non-specialized stores |
| Bihar | Electric power generation and distribution: 26.5% | Manufacture of man-made fibers: 20.2% | Gas manufacture and distribution, steam and A/C supply: 19.6% | Retail of food, beverages, and tobacco |
| Chandigarh | Animal feed: 40.5% | Casting of metals: 40.3% | Gas manufacture and distribution, steam and A/C supply: 36.2% | Retail in specialized stores |
| Chhattisgarh | Processing of meat: 59.9% | Manufacture of man-made fibers: 36.9% | Travel agency and tours: 23.1% | Education |
| Dadra Nagar Haveli | Wholesale of food, beverages, and tobacco: 24.1% | Manufacture of vegetable and animal oil and fats: 18.2% | Manufacture of furniture: 16.6% | Manufacturing of equipment and goods, some repair. Ships, machinery, instruments, electronics, paper, wood products, etc. |
| Daman Diu | Auxiliary insurance and pension services: 34.0% | Wholesale of food, beverages, and tobacco: 23.5% | Manufacture of sporting equipment: 16.6% | Manufacturing of equipment and goods, some repair. Ships, machinery, instruments, electronics, paper, wood products, etc. |
| Goa | Auxiliary insurance and pension services: 31.4% | Animal feed: 29.6% | Social work, residential care, and welfare: 26.0% | Retail in non-specialized stores |
| Gujarat | Inland water transport: 38.5% | Technical testing: 22.2% | Manufacture of furniture: 22.1% | Retail in non-specialized stores |
| Haryana | Travel agency and tours: 23.5% | Processing of meat: 19.3% | Auxiliary insurance and pension services: 15.3% | Manufacturing of equipment and goods, some repair. Ships, machinery, instruments, electronics, paper, wood products, etc. |
| Himachal Pradesh | Construction installation and rentals: 19.4% | Auxiliary insurance and pension services: 17.6% | Manufacture of other textiles: 11.9% | Education |
| Jammu Kashmir | Pipline transport: 43.7% | Technical testing: 43.0% | Wholesale of food, beverages, and tobacco: 34.4% | Education |
| Jharkhand | Research and scientific services: 25.9% | Forestry and logging: 25.3% | Other wholesale and lottery ticket sales: 23.0% | Retail of food, beverages, and tobacco |
| Karnataka | Casting of metals: 30.2% | Coke oven products: 29.8% | Technical testing: 22.3% | Retail of food, beverages, and tobacco |
| Kerala | Electric power generation and distribution: 32.4% | Gas manufacture and distribution, steam and A/C supply: 21.6% | Coastal and sea water transport: 18.4% | Education |
| Lakshadweep | Processing of meat: 74.0% | Maintenance and repair of motor vehicles: 55.0% | Insurance: 53.1% | Fishing and aquaculture |
| Madhya Pradesh | Auxiliary insurance and pension services: 30.8% | Water collection, treatment, supply: 14.7% | Manufacture of precious and non-ferrous metals: 11.3% | Retail in non-specialized stores |
| Maharashtra | Other wholesale and lottery ticket sales: 38.8% | Coastal and sea water transport: 37.2% | Pipline transport: 20.0% | Education |
| Manipur | Postal activities: 52.2% | Travel agency and tours: 18.4% | Water collection, treatment, supply: 14.3% | Retail of food, beverages, and tobacco |
| Meghalaya | Sanitation, disposal, and recycling: 23.9% | Legal activities: 14.6% | Creative arts and entertainment: 9.1% | Education |
| Mizoram | Forestry and logging: 27.3% | Travel agency and tours: 19.7% | Construction and civil engineering: 16.1% | Education |
| Nagaland | Electric power generation and distribution: 19.2% | Construction and civil engineering: 18.3% | Construction installation and rentals: 13.7% | Education |
| Nct Of Delhi | Gas manufacture and distribution, steam and A/C supply: 17.8% | Construction installation and rentals: 11.4% | Auxiliary insurance and pension services: 10.9% | Retail in specialized stores |
| Odisha | Hotels and accomodations: 28.3% | Water collection, treatment, supply: 24.4% | Coastal and sea water transport: 20.5% | Retail in non-specialized stores |
| Puducherry | Electric power generation and distribution: 47.9% | Renting of machinery: 23.8% | Manufacture of transport equipment: 20.3% | Retail in specialized stores |
| Punjab | Air transport: 37.2% | Libraries and museums: 35.0% | Auxiliary insurance and pension services: 19.7% | Retail in specialized stores |
| Rajasthan | Sanitation, disposal, and recycling: 25.4% | Legal activities: 23.6% | Manufacture of precious and non-ferrous metals: 9.5% | Education |
| Sikkim | Manufacture of furniture: 75.8% | Veterinary activities: 57.9% | Courier activities: 27.9% | Hotels and accomodations |
| Tamil Nadu | Auxiliary insurance and pension services: 15.7% | Coke oven products: 7.2% | Manufacture of precious and non-ferrous metals: 5.5% | Repair of personal goods, finishing of textiles, preparation of textile fiber |
| Tripura | Social work, residential care, and welfare: 58.6% | Auxiliary insurance and pension services: 24.6% | Coastal and sea water transport: 9.7% | Education |
| Uttar Pradesh | Coastal and sea water transport: 27.3% | Auxiliary insurance and pension services: 24.5% | Libraries and museums: 7.3% | Retail of food, beverages, and tobacco |
| Uttarakhand | Libraries and museums: 48.6% | Technical testing: 36.3% | Manufacture of refined petroleum products: 27.6% | Education |
| West Bengal | Oil and gas production and services: 19.3% | Pipline transport: 17.5% | Sanitation, disposal, and recycling: 15.2% | Retail of food, beverages, and tobacco |

![India districts](img/india_districts_common_top3.png)

For India the lists are about **industries by number of workers**, not exports. They use the Economic Census of India (year 2005) through SHRUG. They look ahead to the next census, 7 to 8 years later, so some of what they list may have happened already. Districts and talukas (sub-districts) are in the CSV files of this issue and on the live page. The source has no village-level table. The paid commercial licence does not cover the India files.

## Limits (facts)

- The model only sees trade or employment tables. It does not see laws, prices, wages, ports, power supply, skills or politics.
- A chance is learned from the past. If the world changes in a new way, past patterns can fail.
- Trade data arrive late: this issue uses data up to 2024.
- A product here is a group of the official customs list (HS 1992, 4 digits). One group can hold several products. The tables then show all their names when they are short. If not, they show the first words of each, such as "Rangefinders; Surveying equipment (HS 9015)", and the words that stand in every name, such as "Meat: of bovine animals, frozen (HS 0202)". "…" stands where a name was shortened. The full official names of every group are in the [table of product names](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/PRODUCT_NAMES.md). Under "Builds on" only short names are known: the first words of the first product in a group.
- Names of Indian industries are copied from the data source (SHRUG) as they are, also with its spelling mistakes ("Pipline transport").
- Trade through another country (re-exports) can make a small place look strong in a product it does not make.
- This is a practice issue: it will never be scored, so it says nothing about how good the method is.

## Check it yourself

```
cd live/practice/2026-Q4
sha256sum -c SHA256SUMS.txt                       # every sealed file is unchanged
cd report && sha256sum -c REPORT_SHA256SUMS.txt   # this report is unchanged
```

On Windows use `certutil -hashfile <file> SHA256` and compare by eye. The issue fingerprint above is the SHA-256 of `SHA256SUMS.txt`.

## Words used

| Word | Meaning |
|---|---|
| Activity | An export product (countries) or an industry (India). |
| Strong / strength | On average over the last three years (India: in the census year), the activity has at least as big a share in the place as in the world (India: as in all of India). RCA of 1 or more. |
| Largest strength | Among the products a country is strong in, the one with the highest export value; for Indian states, the industry with the most workers. |
| RCA | Revealed comparative advantage: the activity's share in the place divided by its share in the world. |
| HS code | The official customs code of a group of products, the same in every country. All groups: [table of product names](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/PRODUCT_NAMES.md). |
| Opportunity | An activity the place is not strong in today, ranked by its chance. |
| Chance | The model's estimate that the activity becomes a strength within 5 years (India: by the next census, 7 to 8 years later). |
| Relatedness | How close an activity is to the place's present strengths, from 0 to 1. |
| Method B | Gradient boosting, a standard machine-learning model, trained only on past years. |
| Issue | One dated, sealed set of lists. |
| Sealed | Fingerprinted with SHA-256 so any later change is visible. |
| SHA-256 | A 64-character fingerprint of a file. Change one letter in the file and the fingerprint changes. |
| Practice issue | An issue made before registration. Never counted or scored. |
| Taluka | An Indian sub-district (also called tehsil or mandal). |

## Sources and licences

- Countries: CEPII BACI (Gaulier and Zignago 2010), built from UN Comtrade. This report's country text, tables and charts: CC BY 4.0.
- India: Economic Census of India through SHRUG v2 (Development Data Lab). India tables and charts: CC BY-NC-SA 4.0.
- How to cite: PATEL, KEYUR SHAILESHKUMAR (2026). *Regional Opportunity Finder: world report, issue 2026-Q4 (practice)*. KP26 Research Lab. ORCID: https://orcid.org/0009-0008-5261-043X

*An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.*
