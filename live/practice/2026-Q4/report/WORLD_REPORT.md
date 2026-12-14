# World report, issue 2026-Q4 (PRACTICE)

**KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)**  
ORCID: https://orcid.org/0009-0008-5261-043X  
Conducted independently; not an official Brunel University London project.  
KP26 Research Lab is the author's personal research name. It is not a registered company.

> **Practice issue.** Made before the study was registered, from the exploratory run. It is never counted or scored. It shows what a real issue will look like.

## In one minute

- **What this is.** For each of 226 countries, a list of the 10 export products it is most likely to become strong in within 5 years, that it is not strong in today.
- **Where the numbers come from.** Public trade data up to 2024 (CEPII BACI), 712 different products appear in the lists. A computer model learned from past years which new strengths appeared.
- **How sure the model is.** For a country's rank-1 opportunity the model's chance is between 6.1% and 41.9%; the middle country is at 21.8%. So most single suggestions are more likely not to happen than to happen. The list is useful as a short list to study, not as a prediction of one thing.
- **Most frequent suggestion.** "Copper" is in the top 3 of 22 countries.
- **Warnings.** 35 of the 2,260 listed rows are risky legal goods and carry a warning. Weapons, ammunition and explosives are not listed.
- **What it is not.** It is not investment advice, and it does not know about politics, prices, laws or local skills that are not in the trade data.

## What this issue is

| Item | Value |
|---|---|
| Issue | 2026-Q4 |
| Kind | PRACTICE (never counted or scored) |
| Made from run | 20261102T171906Z_real_7bd75ae9 |
| Run type | exploratory |
| Software version of the run | 0.3.0 |
| Method | B_ml |
| Looking ahead | 5 years |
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
4. **Learn from the past.** The model looks at earlier years: which candidates did become strengths 5 years later, and what did they look like before (how related, how big, how fast the world market grew)? It then gives every candidate of today a chance between 0% and 100%.
5. **Rank, check and seal.** Candidates are sorted by chance. Every number is checked against the engine's own calculation. The files are sealed with SHA-256 fingerprints so nobody, including the author, can change them later without it showing.

Before any result is read, the run must pass known-answer checks: tests where the right answer is known in advance (for example, scores that are perfectly right must get the top mark, and shuffled answers must score like guessing). How well the method did on past years is in `docs/BENCHMARK.md`.

## How to read one row: a worked example

| Column | Value and meaning |
|---|---|
| Place | Afghanistan |
| Rank | 1 |
| Opportunity | Vegetable oils |
| Chance | 29.4%: out of 100 cases that look like this one in past data, about 29 became a new strength within 5 years |
| Relatedness | 0.09 on a scale from 0 to 1: how close the product is to what the place is already strong in |
| Strength today | 0.62: below 1 means the place sells less of it than the world average; 1 or more would mean it is already strong |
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
| Saint Kitts and Nevis | North America | Copper | 41.9% | 0.10 | +2.5% |
| Brazil | South America | Zinc ores and concentrates | 41.3% | 0.18 | -8.4% |
| Australia | Oceania | Natural calcium phosphates, natural aluminium calcium phosphates and phosphatic chalk | 38.9% | 0.12 | -8.2% |
| Norfolk Isds | Oceania | Copper | 38.8% | 0.09 | +2.5% |
| Wallis and Futuna Isds | Oceania | Jewellery | 38.7% | 0.10 | +6.7% |
| Spain | Europe | Railway or tramway goods vans and wagons | 34.9% | 0.49 | +50.7% |
| Brazil | South America | Cereals | 34.7% | 0.24 | -15.9% |
| Australia | Oceania | Molybdenum ores and concentrates | 34.2% | 0.11 | +12.9% |
| Türkiye | Asia | Dredgers | 33.7% | 0.39 | -11.5% |
| Indonesia | Asia | Fishing vessels, factory ships and other vessels | 33.4% | 0.23 | +13.0% |
| Zambia | Africa | Tin ores and concentrates | 33.4% | 0.15 | +18.5% |
| Austria | Europe | Cocoa | 32.9% | 0.39 | +42.3% |

Very small places can show high chances with low relatedness, because their trade data are thin and one shipment can change the picture. Read small places with extra care.

### Rows with a warning (risky legal goods)

| Activity | Warning group | Countries where it is listed |
|---|---|---|
| Petroleum oils and oils from bituminous minerals, not crude | Pollution-heavy and high-emission activities | 15 |
| Oils | Pollution-heavy and high-emission activities | 5 |
| Cigars, cheroots and cigarillos | Tobacco and tobacco products | 5 |
| Cement clinkers (whether or not coloured) | Pollution-heavy and high-emission activities | 4 |
| Uranium | Radioactive materials and isotopes | 2 |
| Tobacco, smoking | Tobacco and tobacco products | 2 |
| Alkali metals | Hazardous chemicals and pesticides | 1 |
| Tobacco, (not stemmed or stripped) | Tobacco and tobacco products | 1 |

These rows keep their true rank. The warning text and its published source are shown on the live page and in the CSV file (columns `safety_warning`, `safety_source`).

## By continent

![Chance of rank-1 by continent](img/continent_top1_chance.png)

| Continent | Countries | Median chance of rank 1 |
|---|---|---|
| Europe | 42 | 24.5% |
| Unknown | 2 | 23.8% |
| North America | 36 | 22.8% |
| Africa | 55 | 21.6% |
| Asia | 54 | 20.7% |
| South America | 13 | 19.9% |
| Oceania | 24 | 19.7% |

### Africa (55 countries)

| Most common activity | Countries with it in top 3 |
|---|---|
| Collections and collectors' pieces | 10 |
| Glass | 6 |
| Liquorice roots used primarily in perfumery, in pharmacy or for insecticidal, fungicidal o | 5 |
| Copper | 5 |
| Antimony ores and concentrates | 4 |

Every country in Africa, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| Algeria | Glass (21.4%) | Crustacean preparations (18.1%) | Alcohols (12.6%) | Petroleum gases and other gaseous hyd… |
| Angola | Petroleum oils and oils from bitumino… (22.2%) ⚠ | Iron or non-alloy steel (13.3%) | Ferrous products (12.8%) | Oils |
| Benin | Cereal groats and meal (22.9%) | Bovine animals (22.6%) | Cereal flour (19.2%) | Cotton |
| Botswana | Iron of steel (17.7%) | Stones (16.4%) | Collections and collectors' pieces (16.1%) | Diamonds |
| Burkina Faso | Nuts (16.5%) | Oil-cake and other solid residues (15.6%) | Collections and collectors' pieces (14.4%) | Metals |
| Burundi | Juice (21.6%) | Vegetable roots and tubers (16.2%) | Liquorice roots used primarily in per… (15.8%) | Coffee |
| Cabo Verde | Food preparations (20.9%) | Stamps (18.0%) | Glass (16.0%) | Fish preparations |
| Cameroon | Bran, sharps and other residues (21.3%) | Unused postage, revenue or similar st… (18.9%) | Nuts (17.9%) | Oils |
| Central African Rep. | Ivory and articles thereof (28.0%) | Vegetable oils (15.9%) | Reagents (11.7%) | Aircraft and spacecraft |
| Chad | Antimony ores and concentrates (10.0%) | Vegetable roots and tubers (8.7%) | Glass (6.6%) | Oils |
| Comoros | Garments and clothing accessories (18.3%) | Swimwear (17.9%) | Suits (16.1%) | Spices |
| Congo | Animals (22.5%) | Petroleum gases and other gaseous hyd… (19.1%) | Fish (15.1%) | Oils |
| Côte d'Ivoire | Fertilizers, mineral or chemical (22.1%) | Vegetables, leguminous (17.2%) | Vegetable roots and tubers (14.2%) | Metals |
| Dem. Rep. of the Congo | Oils (18.3%) ⚠ | Nickel (17.4%) | Electrical energy (11.2%) | Copper |
| Djibouti | Aluminium (26.5%) | Swimwear (18.2%) | Apparel (17.2%) | Sheep |
| Egypt | Colour lakes (28.1%) | Clock cases and similar cases for oth… (24.4%) | Braids (21.7%) | Petroleum oils and oils from bitumino… |
| Equatorial Guinea | Petroleum oils and oils from bitumino… (7.1%) ⚠ | Metals (5.6%) | Copper (4.8%) | Oils |
| Eritrea | Antimony ores and concentrates (21.3%) | Collections and collectors' pieces (10.1%) | Cocoa beans (6.9%) | Zinc ores and concentrates |
| Eswatini | Garments (23.1%) | Copper (21.0%) | Hosiery (20.4%) | Odoriferous substances and mixtures |
| Ethiopia | Animal products (20.1%) | Shawls, scarves, mufflers, mantillas,… (20.0%) | Spices (19.0%) | Coffee |
| Gabon | Fish meal (12.5%) | Copper (8.4%) | Ferrous waste and scrap (8.0%) | Oils |
| Gambia | Collections and collectors' pieces (18.3%) | Spices (16.8%) | Liquorice roots used primarily in per… (15.7%) | Nuts, edible |
| Ghana | Flours, meals and pellets (23.5%) | Oils of fish (20.9%) | Animal products (17.6%) | Metals |
| Guinea | Flour and meal (18.8%) | Collections and collectors' pieces (18.5%) | Crustacean preparations (12.7%) | Aluminium ores and concentrates |
| Guinea-Bissau | Wood (8.2%) | Nuts (7.2%) | Molluscs (6.9%) | Nuts, edible |
| Kenya | Slag, dross (32.9%) | Vegetable materials and vegetable was… (32.9%) | Garments (31.9%) | Tea, green |
| Lesotho | Apparel (26.3%) | Footwear (24.1%) | Shawls, scarves, mufflers, mantillas,… (20.5%) | Diamonds |
| Liberia | Oils (31.7%) ⚠ | Oleaginous fruits (18.9%) | Collections and collectors' pieces (18.3%) | Metals |
| Libya | Alcohols (16.3%) | Ethylene polymers (9.4%) | Collections and collectors' pieces (8.2%) | Oils |
| Madagascar | Oils of fish (21.6%) | Vegetables (21.2%) | Vegetable oils (20.5%) | Nickel |
| Malawi | Aluminium (26.5%) | Antimony ores and concentrates (23.4%) | Wood (20.0%) | Tobacco, (not stemmed or stripped) |
| Mali | Spices (17.4%) | Liquorice roots used primarily in per… (16.7%) | Juice (16.6%) | Metals |
| Mauritania | Collections and collectors' pieces (10.7%) | Reservoirs, tanks, vats and similar c… (9.9%) | Locust beans, including locust bean s… (9.5%) | Iron ores and concentrates |
| Mauritius | Lead (27.7%) | Protein (21.9%) | Sacks and bags (17.8%) | Fish preparations |
| Morocco | Wool and hair (23.7%) | Blankets (23.0%) | Fabrics, woven (22.3%) | Vehicles |
| Mozambique | Sacks and bags (25.3%) | Spices (23.2%) | Matches (18.5%) | Petroleum gases and other gaseous hyd… |
| Namibia | Zirconium ores and concentrates (32.2%) | Gypsum (28.9%) | Tungsten ores and concentrates (28.5%) | Diamonds |
| Niger | Tin ores and concentrates (11.3%) | Collections and collectors' pieces (10.8%) | Liquorice roots used primarily in per… (10.6%) | Oleaginous fruits |
| Nigeria | Vegetables, alliaceous (24.4%) | Turbines (22.3%) | Quartz (18.7%) | Oils |
| Rwanda | Bovine animals (24.5%) | Rags (19.9%) | Leather (18.8%) | Zirconium ores and concentrates |
| Saint Helena | Tools, hand (15.3%) | Machines (12.6%) | Copper (11.2%) | Fish |
| Sao Tome and Principe | Copper (22.6%) | Glass (15.9%) | Ethylene polymers (10.3%) | Cocoa beans |
| Senegal | Tiles, cubes and similar articles (25.4%) | Cotton (22.8%) | Vegetables (22.5%) | Petroleum oils and oils from bitumino… |
| Seychelles | Animal products (16.6%) | Electrical apparatus (11.5%) | Glass (11.0%) | Fish |
| Sierra Leone | Collections and collectors' pieces (13.3%) | Nuts (10.3%) | Glass (9.2%) | Iron ores and concentrates |
| Somalia | Antimony ores and concentrates (18.2%) | Liquorice roots used primarily in per… (17.6%) | Fish (17.5%) | Sheep |
| South Africa | Ethylene polymers (25.7%) | Lard stearin, lard oil, oleostearin, … (24.9%) | Fats of bovine animals, sheep or goats (19.5%) | Metals |
| South Sudan | Unused postage, revenue or similar st… (19.1%) | Cereal groats and meal (18.9%) | Wood, coniferous (18.3%) | Oils |
| Sudan (...2011) | Vegetables, leguminous (11.6%) | Hides and skins (10.2%) | Flour and meal (9.0%) | Sheep |
| Togo | Fruit, edible (31.6%) | Tea, green (21.6%) | Blouses, shirts and shirt-blouses (20.9%) | Petroleum oils and oils from bitumino… |
| Tunisia | Iron or non-alloy steel (26.2%) | Fabrics, woven (20.7%) | Limestone flux (19.6%) | Insulated electric conductors |
| Uganda | Tin (25.6%) | Lead (22.9%) | Bamboo used primarily for plaiting (19.2%) | Metals |
| United Rep. of Tanzania | Cobalt oxides and hydroxides (30.4%) | Iron or non-alloy steel (27.7%) | Rags (27.2%) | Metals |
| Zambia | Tin ores and concentrates (33.4%) | Cereals (31.1%) | Vegetable products (29.5%) | Copper |
| Zimbabwe | Oleaginous fruits (21.0%) | Lead (18.7%) | Flour and meal (13.3%) | Metals |

### Asia (54 countries)

| Most common activity | Countries with it in top 3 |
|---|---|
| Collections and collectors' pieces | 4 |
| Copper | 4 |
| Vermiculite, perlite and chlorites | 4 |
| Aluminium | 3 |
| Unused postage, revenue or similar stamps of current or new issue in the country to which  | 3 |

Every country in Asia, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| Afghanistan | Vegetable oils (29.4%) | Peel (24.4%) | Antimony ores and concentrates (22.7%) | Cotton |
| Armenia | Cloths (20.5%) | Brassieres (17.9%) | Carpets and other textile floor cover… (16.0%) | Metals |
| Azerbaijan | Tapestries (10.9%) | Liquorice roots used primarily in per… (9.7%) | Jams, fruit jellies, marmalades, frui… (9.4%) | Oils |
| Bahrain | Yachts and other vessels (21.0%) | Tanks, casks, drums, cans, boxes and … (20.2%) | Meat preparations (16.1%) | Petroleum oils and oils from bitumino… |
| Bangladesh | Nuts, edible (18.6%) | Fabrics (17.6%) | Fabrics, woven (16.3%) | T-shirts, singlets and other vests |
| Bhutan | Vegetable preparations (16.5%) | Gliders and hang gliders (15.6%) | Paintings, drawings and pastels (15.2%) | Ferro-alloys |
| Br. Indian Ocean Terr. | Copper (17.6%) | Glass (15.4%) | Shawls, scarves, mufflers, mantillas,… (14.3%) | Fish |
| Brunei Darussalam | Aluminium (8.4%) | Fish (7.2%) | Aircraft launching gear, deck-arresto… (4.5%) | Petroleum gases and other gaseous hyd… |
| Cambodia | Shawls, scarves, mufflers, mantillas,… (26.9%) | Zinc dust (19.8%) | Zinc (17.8%) | Jerseys, pullovers, cardigans, waistc… |
| China | Iron or non-alloy steel (17.8%) | Wood (16.1%) | Nickel (10.3%) | Transmission apparatus |
| China, Hong Kong SAR | Silk (20.7%) | Antimony ores and concentrates (19.1%) | Aldehydes (18.9%) | Metals |
| China, Macao SAR | Ethylene polymers (18.6%) | Christmas festivity articles (14.9%) | Hosiery (14.9%) | Jewellery |
| Christmas Isds | Suits (20.7%) | Aluminium (20.6%) | Footwear (20.3%) | Fertilizers, mineral or chemical |
| Cocos Isds | Aircraft and spacecraft (25.8%) | Copper (22.4%) | Umbrellas and sun umbrellas (22.2%) | Machinery |
| Cyprus | Vessels and other floating structures (27.9%) | Copper (18.9%) | Sauces (18.8%) | Petroleum oils and oils from bitumino… |
| Dem. People's Rep. of Korea | Pigments (15.9%) | Textile fabrics (15.0%) | Cotton (14.0%) | Wigs |
| Georgia | Collections and collectors' pieces (18.3%) | Paints and varnishes (17.5%) | Railway or tramway locomotives or rol… (17.3%) | Vehicles |
| India | Rail locomotives (27.9%) | Railway or tramway maintenance or ser… (27.7%) | Electrical apparatus (24.8%) | Petroleum oils and oils from bitumino… |
| Indonesia | Fishing vessels, factory ships and ot… (33.4%) | Lead (23.4%) | Unused postage, revenue or similar st… (17.3%) | Coal |
| Iran | Vermiculite, perlite and chlorites (26.4%) | Fabrics, woven and yarn (20.1%) | Rags (19.5%) | Ethylene polymers |
| Iraq | Aluminium (6.1%) | Collections and collectors' pieces (5.9%) | Waters (3.8%) | Oils |
| Israel | Book-binding machinery (22.0%) | Base metals or silver (16.5%) | Leather (15.6%) | Electronic circuits |
| Japan | Rags (6.1%) | Fibres (5.3%) | Clock movements (5.2%) | Vehicles |
| Jordan | Wood (23.0%) | Iron of steel (17.9%) | Salt (including table salt and denatu… (17.8%) | Natural calcium phosphates, natural a… |
| Kazakhstan | Iron or non-alloy steel (21.1%) | Ethylene polymers (19.4%) | Vermiculite, perlite and chlorites (18.5%) | Oils |
| Kuwait | Reservoirs, tanks, vats and similar c… (13.7%) | Food preparations (13.4%) | Handkerchiefs (12.6%) | Oils |
| Kyrgyzstan | Cocoa (19.2%) | Stamps (18.1%) | Vehicles (17.8%) | Metals |
| Lao People's Dem. Rep. | Gloves (19.6%) | Cloths (19.2%) | Garments (18.2%) | Electrical energy |
| Lebanon | Tapestries (23.8%) | Petroleum oils and oils from bitumino… (20.1%) ⚠ | Footwear (18.6%) | Vehicles |
| Malaysia | Iron or steel (17.3%) | Metal-rolling mills (13.8%) | Beryllium (12.7%) | Electronic circuits |
| Maldives | Unused postage, revenue or similar st… (17.8%) | Paper or paperboard (13.7%) | Cruise ships, excursion boats and sim… (11.8%) | Helicopters |
| Mongolia | Animal products (11.4%) | Vermiculite, perlite and chlorites (10.6%) | Oils (9.1%) ⚠ | Coal |
| Myanmar | Hats and other headgear (20.7%) | Vegetables (19.2%) | Lamps (19.1%) | Petroleum gases and other gaseous hyd… |
| Nepal | Garments and clothing accessories (22.6%) | Garments (22.5%) | Underpants and briefs (20.1%) | Vegetable oils |
| Oman | Vessels and other floating structures (16.3%) | Iron or steel, pig iron, spiegeleisen (12.7%) | Machinery (11.2%) | Oils |
| Other Asia, nes | Nickel (14.3%) | Photographic plates, film, paper, pap… (8.1%) | Fabrics, woven (6.8%) | Electronic circuits |
| Pakistan | Fertilizers, mineral or chemical (27.1%) | Natural calcium phosphates, natural a… (24.1%) | Glass (22.5%) | Bed linen |
| Philippines | Weighing machines (19.7%) | Line telephony or telegraphy apparatus (18.9%) | Rubber (17.9%) | Electronic circuits |
| Qatar | Slag, dross (24.3%) | Iron or steel (14.4%) | Parachutes (including dirigible) and … (13.8%) | Petroleum gases and other gaseous hyd… |
| Rep. of Korea | Ceramic pipes, conduits, guttering an… (15.3%) | Magnesium (9.8%) | Heterocyclic compounds (8.9%) | Electronic circuits |
| Saudi Arabia | Slag, dross (27.9%) | Flour and meal (23.5%) | Pumice stone (22.9%) | Oils |
| Singapore | Phenol or phenol-alcohol derivatives (19.1%) | Watch straps, watch bands, watch brac… (16.3%) | Tools, hand (15.3%) | Electronic circuits |
| Sri Lanka | Handkerchiefs (24.7%) | Cocoa (19.6%) | Peel (18.4%) | Tea, green |
| State of Palestine | Unused postage, revenue or similar st… (23.6%) | Jams, fruit jellies, marmalades, frui… (22.3%) | Salt (including table salt and denatu… (20.1%) | Fruit, edible |
| Syria | Blouses, shirts and shirt-blouses (26.1%) | Garments (22.2%) | Shirts (22.2%) | Vegetable oils |
| Tajikistan | Food preparations (13.7%) | Collections and collectors' pieces (12.6%) | Honey (11.9%) | Metals |
| Thailand | Floor, wall or ceiling coverings (22.7%) | Metals (18.5%) | Clocks (16.4%) | Typewriters and word-processing machi… |
| Timor-Leste | Reagents (19.8%) | Collections and collectors' pieces (15.6%) | Reservoirs, tanks, vats and similar c… (15.3%) | Oils |
| Turkmenistan | Oils (22.1%) ⚠ | Oleaginous fruits (14.6%) | Vegetables, leguminous (12.5%) | Petroleum gases and other gaseous hyd… |
| Türkiye | Dredgers (33.7%) | Wool and hair (28.8%) | Base metals clad with silver (28.4%) | Vehicles |
| United Arab Emirates | Vermiculite, perlite and chlorites (26.6%) | Plastics (19.9%) | Copper (19.4%) | Oils |
| Uzbekistan | Petroleum oils and oils from bitumino… (20.4%) ⚠ | Meat and edible offal (19.6%) | Iron ores and concentrates (18.8%) | Metals |
| Viet Nam | Glass cubes and other glass smallwares (24.2%) | Nickel ores and concentrates (19.6%) | Sulphites (16.9%) | Transmission apparatus |
| Yemen | Tobacco, (not stemmed or stripped) (25.7%) ⚠ | Leather (15.5%) | Lead ores and concentrates (15.1%) | Ferrous waste and scrap |

### Europe (42 countries)

| Most common activity | Countries with it in top 3 |
|---|---|
| Tapestries | 5 |
| Base metals, silver or gold, clad with platinum | 3 |
| Hemp (cannabis sativa L.) | 3 |
| Photographic laboratory apparatus and equipment | 3 |
| Lead | 3 |

Every country in Europe, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| Albania | Rags (25.6%) | Reservoirs, tanks, vats and similar c… (21.0%) | Flour and meal (19.6%) | Footwear |
| Andorra | Mechano-therapy appliances (22.3%) | Aluminium (22.1%) | Fish (21.5%) | Electronic circuits |
| Austria | Cocoa (32.9%) | Railway or tramway coaches (29.1%) | Silk yarn and yarn spun from silk was… (28.3%) | Blood |
| Belarus | Waters (25.5%) | Animal products (24.8%) | Vegetables (22.7%) | Fertilizers, mineral or chemical |
| Belgium | Antimony ores and concentrates (29.9%) | Yarn (17.6%) | Rafts (17.1%) | Petroleum oils and oils from bitumino… |
| Bosnia Herzegovina | Antimony ores and concentrates (25.7%) | Cotton yarn (23.8%) | Handkerchiefs (21.8%) | Electrical energy |
| Bulgaria | Chemical products (32.5%) | Cork (27.8%) | Titanium oxides (26.2%) | Petroleum oils and oils from bitumino… |
| Croatia | Clocks (28.6%) | Musical boxes (26.8%) | Cereals (22.9%) | Medicaments |
| Czechia | Acids (20.9%) | Photographic plates, film, paper, pap… (18.0%) | Fibres (17.7%) | Vehicles |
| Denmark | Wool and hair (28.3%) | Hooks, eyes and eyelets (27.3%) | Clock cases and similar cases for oth… (19.4%) | Medicaments |
| Estonia | Gliders and hang gliders (32.1%) | Nuclear reactors (32.1%) | Globes (28.4%) | Vehicles |
| Finland | Paper pulp (24.3%) | Machinery and apparatus (21.8%) | Degras (21.6%) | Petroleum oils and oils from bitumino… |
| France | Photographic laboratory apparatus and… (20.3%) | Base metals, silver or gold, clad wit… (17.6%) | Nickel (12.5%) | Helicopters |
| Germany | Base metals, silver or gold, clad wit… (16.1%) | Hemp (cannabis sativa L.) (15.7%) | Leather or composition leather (11.4%) | Vehicles |
| Gibraltar | Cameras, cinematographic (18.9%) | Alcoholic preparations (17.2%) | Unused postage, revenue or similar st… (13.5%) | Petroleum oils and oils from bitumino… |
| Greece | Hemp (cannabis sativa L.) (27.3%) | Lead (26.1%) | Pearls (24.3%) | Petroleum oils and oils from bitumino… |
| Hungary | Photo-copying apparatus (22.1%) | Music (16.8%) | Tapestries (15.8%) | Vehicles |
| Iceland | Glass (26.8%) | Rafts (18.3%) | Yachts and other vessels (16.8%) | Aluminium |
| Ireland | Extracts and juices (11.8%) | Globes (11.5%) | Tapestries (11.0%) | Blood |
| Italy | Cereals (21.3%) | Coin (other than gold coin), not bein… (15.1%) | Vegetable oils (10.9%) | Medicaments |
| Latvia | Tapestries (24.4%) | Rubber (24.1%) | Presses, crushers and similar machine… (23.0%) | Wood, coniferous |
| Lithuania | Turbines (28.0%) | Plans and drawings (27.7%) | Lead (26.8%) | Petroleum oils and oils from bitumino… |
| Luxembourg | Hand sieves and hand riddles (25.3%) | Ceramic pipes, conduits, guttering an… (23.1%) | Rubber (22.5%) | Iron or non-alloy steel |
| Malta | Food preparations (19.5%) | Swimwear (17.7%) | Stamps (15.9%) | Petroleum oils and oils from bitumino… |
| Montenegro | Vegetable oils (24.6%) | Vegetables (21.5%) | Wood (18.6%) | Electrical energy |
| Netherlands | Nuclear reactors (25.0%) | Silversmiths' wares (20.4%) | Base metals or silver (13.5%) | Petroleum oils and oils from bitumino… |
| North Macedonia | Nuts (20.2%) | Vegetable saps and extracts (17.4%) | Quicklime (17.4%) | Catalysts, supported |
| Norway | Electric generating sets (18.4%) | Meat and edible meat offal (16.1%) | Fabrics, woven (15.4%) | Petroleum gases and other gaseous hyd… |
| Poland | Photographic laboratory apparatus and… (25.2%) | Generators (16.6%) | Railway or tramway maintenance or ser… (14.6%) | Vehicles |
| Portugal | Nitrile-function compounds (28.6%) | Gliders and hang gliders (26.3%) | Fabrics, woven (23.5%) | Vehicles |
| Rep. of Moldova | Stamps (21.2%) | Margarine (19.2%) | Lead (17.8%) | Insulated electric conductors |
| Romania | Yarn (26.8%) | Vehicles (23.6%) | Leather or composition leather (22.3%) | Vehicles |
| Russian Federation | Sugars (26.3%) | Copper (21.0%) | Oils of fish (21.0%) | Oils |
| San Marino | Millstones and grindstones (19.0%) | Tarpaulins, awnings and sunblinds (18.0%) | Pearls (17.8%) | Dish washing machines |
| Serbia | Carbon paper (21.7%) | Cinematographic film (19.7%) | Chlorates (19.4%) | Insulated electric conductors |
| Slovakia | Railway or tramway maintenance or ser… (26.5%) | Wood pulp (26.1%) | Hemp (cannabis sativa L.) (25.1%) | Vehicles |
| Slovenia | Titanium oxides (19.4%) | Antimony (17.3%) | Sound reproducing apparatus (17.3%) | Medicaments |
| Spain | Railway or tramway goods vans and wag… (34.9%) | Fabrics, woven (21.8%) | Plans and drawings (21.4%) | Vehicles |
| Sweden | Tapestries (21.8%) | Inorganic compounds n.e.s. (including… (19.9%) | Clocks (17.8%) | Vehicles |
| Switzerland | Boilers (17.1%) | Cocoa (15.0%) | Phenol or phenol-alcohol derivatives (14.0%) | Metals |
| Ukraine | Tapestries (20.1%) | Fruit, edible (18.3%) | Aircraft launching gear, deck-arresto… (18.1%) | Cereals |
| United Kingdom | Photographic laboratory apparatus and… (18.7%) | Silk (18.3%) | Base metals, silver or gold, clad wit… (17.7%) | Vehicles |

### North America (36 countries)

| Most common activity | Countries with it in top 3 |
|---|---|
| Glass | 7 |
| Copper | 5 |
| Ferrous waste and scrap | 5 |
| Ethylene polymers | 4 |
| Aluminium | 4 |

Every country in North America, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| Anguilla | Glues or adhesives (16.4%) | Ferrous waste and scrap (15.3%) | Glass (15.3%) | Medicaments |
| Antigua and Barbuda | Glass (22.0%) | Collections and collectors' pieces (21.6%) | Ethylene polymers (21.0%) | Cruise ships, excursion boats and sim… |
| Aruba | Ethylene polymers (27.4%) | Rafts (18.1%) | Glass (17.2%) | Jewellery |
| Bahamas | Instruments, apparatus and models (11.6%) | Aluminium (11.0%) | Metals (10.8%) | Petroleum oils and oils from bitumino… |
| Barbados | Globes (24.4%) | Combs, hair slides and the like (22.1%) | Vegetable oils (21.5%) | Alcoholic preparations |
| Belize | Vegetable oils (24.2%) | Copper (21.2%) | Meat preparations (18.9%) | Sugars |
| Bermuda | Paper and paperboard (16.3%) | Waters (15.3%) | Printed matter (15.3%) | Cruise ships, excursion boats and sim… |
| Bonaire | Alcoholic preparations (25.9%) | Paintings, drawings and pastels (20.3%) | Printed matter (14.2%) | Petroleum oils and oils from bitumino… |
| Br. Virgin Isds | Lead (12.5%) | Glass (10.5%) | Ethylene polymers (10.1%) | Paintings, drawings and pastels |
| Canada | Head-bands, linings, covers, hat foun… (31.1%) | Dairy produce (29.9%) | Vermiculite, perlite and chlorites (29.5%) | Oils |
| Cayman Isds | Collections and collectors' pieces (14.1%) | Petroleum gases and other gaseous hyd… (12.1%) | Aluminium (10.5%) | Yachts and other vessels |
| Costa Rica | Degras (15.0%) | Apparatus based on the use of x-rays,… (14.6%) | Eggs (13.6%) | Medical, surgical instruments and app… |
| Cuba | Juice (14.1%) | Reagents (13.6%) | Uranium (13.0%) ⚠ | Cigars, cheroots and cigarillos |
| Curaçao | Chalk (21.1%) | Globes (20.5%) | Sauces (19.7%) | Diamonds |
| Dominica | Unused postage, revenue or similar st… (22.8%) | Vegetables, root (21.1%) | Stamps (20.0%) | Iron or non-alloy steel |
| Dominican Rep. | Waters (22.8%) | Dog or cat food (22.7%) | Vegetables (20.6%) | Medical, surgical instruments and app… |
| El Salvador | Degras (23.4%) | Tapestries (22.0%) | Hand sieves and hand riddles (20.9%) | T-shirts, singlets and other vests |
| Greenland | Ferrous waste and scrap (21.0%) | Rafts (18.6%) | Yachts and other vessels (13.9%) | Fish |
| Grenada | Yachts and other vessels (30.4%) | Juice (28.7%) | Rags (28.6%) | Spices |
| Guatemala | Vegetable oils (25.9%) | Fabrics, woven and yarn (25.2%) | Vinegar and substitutes for vinegar (21.7%) | Fruit, edible |
| Haiti | Garments and clothing accessories (18.9%) | Nuts (17.7%) | Garments (16.8%) | T-shirts, singlets and other vests |
| Honduras | Lead (21.5%) | Vegetable saps and extracts (19.3%) | Fertilizers, mineral or chemical (18.6%) | Insulated electric conductors |
| Jamaica | Cocoa beans (23.1%) | Wood (22.8%) | Quicklime (20.8%) | Aluminium oxide |
| Mexico | Rail locomotives (16.1%) | Cinematographic film (11.4%) | Chlorine (10.5%) | Vehicles |
| Montserrat | Copper (30.6%) | Ferrous waste and scrap (29.0%) | Glass (20.8%) | Data processing machines |
| Nicaragua | Slips and petticoats (23.8%) | Underpants and briefs (19.6%) | Cereal groats and meal (19.5%) | Metals |
| Panama | Zinc (19.5%) | Cloths (17.3%) | Sculptures and statuary (17.1%) | Cruise ships, excursion boats and sim… |
| Saint Barthélemy | Ferrous waste and scrap (29.1%) | Aluminium (27.9%) | Copper (22.8%) | Jewellery |
| Saint Kitts and Nevis | Copper (41.9%) | Paper or paperboard (19.4%) | Collections and collectors' pieces (19.1%) | Helicopters |
| Saint Lucia | Vegetables (26.1%) | Hair preparations (25.4%) | Rangefinders (24.3%) | Petroleum oils and oils from bitumino… |
| Saint Maarten | Glass (23.6%) | Ties, bow ties and cravats (22.2%) | Wood (21.5%) | Ferrous waste and scrap |
| Saint Pierre and Miquelon | Ferrous waste and scrap (24.5%) | Plastics (24.2%) | Food preparations (16.6%) | Crustacean preparations |
| Saint Vincent and the Grenadines | Glass (22.7%) | Containers (21.8%) | Solvents and thinners (20.4%) | Cruise ships, excursion boats and sim… |
| Trinidad and Tobago | Aluminium (14.7%) | Pile-drivers and pile-extractors (11.4%) | Copper (11.2%) | Petroleum gases and other gaseous hyd… |
| Turks and Caicos Isds | Vegetable preparations (22.6%) | Ethylene polymers (20.6%) | Fabrics, woven (19.8%) | Petroleum oils and oils from bitumino… |
| USA | Antimony ores and concentrates (29.8%) | Gut articles (17.7%) | Iron or non-alloy steel (14.8%) | Oils |

### Oceania (24 countries)

| Most common activity | Countries with it in top 3 |
|---|---|
| Copper | 5 |
| Aluminium | 4 |
| Glass | 4 |
| Ethylene polymers | 3 |
| Ferrous waste and scrap | 3 |

Every country in Oceania, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| American Samoa | Food preparations (21.8%) | Aluminium (21.5%) | Paper and paperboard (20.0%) | Flours, meals and pellets |
| Australia | Natural calcium phosphates, natural a… (38.9%) | Molybdenum ores and concentrates (34.2%) | Copper (29.2%) | Iron ores and concentrates |
| Cook Isds | Rubber (13.6%) | Aluminium (13.1%) | Blouses, shirts and shirt-blouses (11.4%) | Yachts and other vessels |
| FS Micronesia | Vegetables (11.8%) | Molluscs (10.4%) | Crustacean preparations (8.5%) | Fish |
| Fiji | Cotton (24.5%) | Gliders and hang gliders (23.5%) | Tugs and pusher craft (22.8%) | Waters |
| French Polynesia | Ethylene polymers (18.6%) | Glass (18.3%) | Pebbles, gravel, broken or crushed st… (17.2%) | Pearls |
| Guam | Garments (19.5%) | Juice (18.4%) | Blouses, shirts and shirt-blouses (18.2%) | Ferrous waste and scrap |
| Kiribati | Rangefinders (13.1%) | Fish (8.7%) | Molluscs (7.7%) | Fish |
| Marshall Isds | Clothing (11.1%) | Ferrous waste and scrap (6.9%) | Containers (6.6%) | Cruise ships, excursion boats and sim… |
| N. Mariana Isds | Ships' propellers and blades therefor (23.7%) | Rubber (20.4%) | Heaters (18.9%) | Ferrous waste and scrap |
| Nauru | Ships' propellers and blades therefor (11.7%) | Suits (10.9%) | Coats (9.9%) | Fish |
| New Caledonia | Lead (16.2%) | Collections and collectors' pieces (9.8%) | Liquorice roots used primarily in per… (9.7%) | Ferro-alloys |
| New Zealand | Hemp (cannabis sativa L.) (22.2%) | Mattress supports (21.5%) | Chassis (19.7%) | Dairy produce |
| Niue | Aircraft and spacecraft (24.7%) | Ferrous waste and scrap (23.3%) | Copper (19.2%) | Abrasive powder or grain |
| Norfolk Isds | Copper (38.8%) | Glass (21.5%) | Bicycles and other cycles (21.3%) | Rubber |
| Palau | Suits (16.1%) | Suits (14.8%) | Oils, essential (13.3%) | Yachts and other vessels |
| Papua New Guinea | Cruise ships, excursion boats and sim… (21.7%) | Collections and collectors' pieces (21.4%) | Ferrous waste and scrap (20.0%) | Petroleum gases and other gaseous hyd… |
| Samoa | Ethylene polymers (29.0%) | Jams, fruit jellies, marmalades, frui… (27.0%) | Oral or dental hygiene preparations (24.7%) | Insulated electric conductors |
| Solomon Isds | Copper (17.5%) | Containers (15.7%) | Animal products (13.8%) | Wood |
| Tokelau | Aluminium (20.0%) | Blouses, shirts and shirt-blouses (15.9%) | Cigars, cheroots and cigarillos (15.7%) ⚠ | Vehicles |
| Tonga | Glass (23.4%) | Ethylene polymers (21.0%) | Waters (19.3%) | Petroleum oils and oils from bitumino… |
| Tuvalu | Furniture (16.2%) | Reagents (9.4%) | Glass (6.9%) | Fish |
| Vanuatu | Aluminium (18.1%) | Rafts (15.6%) | Lead (13.4%) | Fish |
| Wallis and Futuna Isds | Jewellery (38.7%) | Food preparations (32.6%) | Copper (29.7%) | Vehicles |

### South America (13 countries)

| Most common activity | Countries with it in top 3 |
|---|---|
| Cereals | 3 |
| Tapestries | 3 |
| Lead | 2 |
| Collections and collectors' pieces | 2 |
| Zinc | 2 |

Every country in South America, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| Argentina | Alcohols (26.0%) | Iron (22.0%) | Chassis (19.5%) | Oil-cake and other solid residues |
| Bolivia (Plurinational State of) | Cocoa (18.8%) | Cereals (17.3%) | Cereal flour (16.0%) | Petroleum gases and other gaseous hyd… |
| Brazil | Zinc ores and concentrates (41.3%) | Cereals (34.7%) | Lead (24.0%) | Oils |
| Chile | Wood pulp (21.1%) | Lead (20.6%) | Copper (15.0%) | Copper ores and concentrates |
| Colombia | Dairy produce (22.1%) | Iron or non-alloy steel (20.1%) | Soups and broths and preparations the… (19.7%) | Oils |
| Ecuador | Tapestries (18.7%) | Molluscs (15.6%) | Zinc (15.2%) | Oils |
| Falkland Isds (Malvinas) | Collections and collectors' pieces (9.9%) | Crustacean preparations (5.4%) | Crustaceans (4.9%) | Molluscs |
| Guyana | Reagents (12.2%) | Fish (10.7%) | Bran, sharps and other residues (9.5%) | Oils |
| Paraguay | Metals (20.5%) | Suits (18.2%) | Collections and collectors' pieces (18.1%) | Soya beans |
| Peru | Vessels and other floating structures (24.6%) | Tapestries (24.5%) | Yarn (24.5%) | Copper ores and concentrates |
| Suriname | Ethylene polymers (9.7%) | Rafts (9.3%) | Wheat or meslin flour (9.0%) | Metals |
| Uruguay | Tapestries (19.9%) | Cereals (15.5%) | Zinc (15.1%) | Wood pulp |
| Venezuela | Petroleum oils and oils from bitumino… (17.6%) ⚠ | Zirconium ores and concentrates (8.5%) | Nuts, edible (7.9%) | Oils |

### Unknown (2 countries)

| Most common activity | Countries with it in top 3 |
|---|---|
| Aluminium | 1 |
| Copper | 1 |
| Ferrous waste and scrap | 1 |
| Meat preparations | 1 |
| Rubber | 1 |

Every country in Unknown, with its three highest-ranked opportunities. ⚠ marks a row with a warning.

| Country | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| Fr. South Antarctic Terr. | Meat preparations (15.2%) | Rubber (13.1%) | Wood (12.7%) | Fish |
| Pitcairn | Copper (32.3%) | Ferrous waste and scrap (23.0%) | Aluminium (22.9%) | Petroleum oils and oils from bitumino… |

## India (non-commercial licence, CC BY-NC-SA 4.0)

![India states](img/india_states_common_top3.png)

Every state and union territory, with its three highest-ranked opportunities.

| State | Rank 1 (chance) | Rank 2 (chance) | Rank 3 (chance) | Strongest today |
|---|---|---|---|---|
| Andaman Nicobar Islands | Processing of meat (52.8%) | Broadcasting, publishing, gambling, a… (47.2%) | Construction installation and rentals (46.3%) | Retail of food, beverages, and tobacco |
| Andhra Pradesh | Pipline transport (37.8%) | Inland water transport (24.8%) | Manufacture of man-made fibers (18.9%) | Retail of food, beverages, and tobacco |
| Arunachal Pradesh | Inland water transport (33.8%) | Travel agency and tours (30.8%) | Research and scientific services (13.1%) | Education |
| Assam | Processing of meat (46.4%) | Mining and quarrying (32.1%) | Electric power generation and distrib… (26.3%) | Retail in non-specialized stores |
| Bihar | Electric power generation and distrib… (26.5%) | Manufacture of man-made fibers (20.2%) | Gas manufacture and distribution, ste… (19.6%) | Retail of food, beverages, and tobacco |
| Chandigarh | Animal feed (40.5%) | Casting of metals (40.3%) | Gas manufacture and distribution, ste… (36.2%) | Retail in specialized stores |
| Chhattisgarh | Processing of meat (59.9%) | Manufacture of man-made fibers (36.9%) | Travel agency and tours (23.1%) | Education |
| Dadra Nagar Haveli | Wholesale of food, beverages, and tob… (24.1%) | Manufacture of vegetable and animal o… (18.2%) | Manufacture of furniture (16.6%) | Manufacturing of equipment and goods,… |
| Daman Diu | Auxiliary insurance and pension servi… (34.0%) | Wholesale of food, beverages, and tob… (23.5%) | Manufacture of sporting equipment (16.6%) | Manufacturing of equipment and goods,… |
| Goa | Auxiliary insurance and pension servi… (31.4%) | Animal feed (29.6%) | Social work, residential care, and we… (26.0%) | Retail in non-specialized stores |
| Gujarat | Inland water transport (38.5%) | Technical testing (22.2%) | Manufacture of furniture (22.1%) | Retail in non-specialized stores |
| Haryana | Travel agency and tours (23.5%) | Processing of meat (19.3%) | Auxiliary insurance and pension servi… (15.3%) | Manufacturing of equipment and goods,… |
| Himachal Pradesh | Construction installation and rentals (19.4%) | Auxiliary insurance and pension servi… (17.6%) | Manufacture of other textiles (11.9%) | Education |
| Jammu Kashmir | Pipline transport (43.7%) | Technical testing (43.0%) | Wholesale of food, beverages, and tob… (34.4%) | Education |
| Jharkhand | Research and scientific services (25.9%) | Forestry and logging (25.3%) | Other wholesale and lottery ticket sa… (23.0%) | Retail of food, beverages, and tobacco |
| Karnataka | Casting of metals (30.2%) | Coke oven products (29.8%) | Technical testing (22.3%) | Retail of food, beverages, and tobacco |
| Kerala | Electric power generation and distrib… (32.4%) | Gas manufacture and distribution, ste… (21.6%) | Coastal and sea water transport (18.4%) | Education |
| Lakshadweep | Processing of meat (74.0%) | Maintenance and repair of motor vehic… (55.0%) | Insurance (53.1%) | Fishing and aquaculture |
| Madhya Pradesh | Auxiliary insurance and pension servi… (30.8%) | Water collection, treatment, supply (14.7%) | Manufacture of precious and non-ferro… (11.3%) | Retail in non-specialized stores |
| Maharashtra | Other wholesale and lottery ticket sa… (38.8%) | Coastal and sea water transport (37.2%) | Pipline transport (20.0%) | Education |
| Manipur | Postal activities (52.2%) | Travel agency and tours (18.4%) | Water collection, treatment, supply (14.3%) | Retail of food, beverages, and tobacco |
| Meghalaya | Sanitation, disposal, and recycling (23.9%) | Legal activities (14.6%) | Creative arts and entertainment (9.1%) | Education |
| Mizoram | Forestry and logging (27.3%) | Travel agency and tours (19.7%) | Construction and civil engineering (16.1%) | Education |
| Nagaland | Electric power generation and distrib… (19.2%) | Construction and civil engineering (18.3%) | Construction installation and rentals (13.7%) | Education |
| Nct Of Delhi | Gas manufacture and distribution, ste… (17.8%) | Construction installation and rentals (11.4%) | Auxiliary insurance and pension servi… (10.9%) | Retail in specialized stores |
| Odisha | Hotels and accomodations (28.3%) | Water collection, treatment, supply (24.4%) | Coastal and sea water transport (20.5%) | Retail in non-specialized stores |
| Puducherry | Electric power generation and distrib… (47.9%) | Renting of machinery (23.8%) | Manufacture of transport equipment (20.3%) | Retail in specialized stores |
| Punjab | Air transport (37.2%) | Libraries and museums (35.0%) | Auxiliary insurance and pension servi… (19.7%) | Retail in specialized stores |
| Rajasthan | Sanitation, disposal, and recycling (25.4%) | Legal activities (23.6%) | Manufacture of precious and non-ferro… (9.5%) | Education |
| Sikkim | Manufacture of furniture (75.8%) | Veterinary activities (57.9%) | Courier activities (27.9%) | Hotels and accomodations |
| Tamil Nadu | Auxiliary insurance and pension servi… (15.7%) | Coke oven products (7.2%) | Manufacture of precious and non-ferro… (5.5%) | Repair of personal goods, finishing o… |
| Tripura | Social work, residential care, and we… (58.6%) | Auxiliary insurance and pension servi… (24.6%) | Coastal and sea water transport (9.7%) | Education |
| Uttar Pradesh | Coastal and sea water transport (27.3%) | Auxiliary insurance and pension servi… (24.5%) | Libraries and museums (7.3%) | Retail of food, beverages, and tobacco |
| Uttarakhand | Libraries and museums (48.6%) | Technical testing (36.3%) | Manufacture of refined petroleum prod… (27.6%) | Education |
| West Bengal | Oil and gas production and services (19.3%) | Pipline transport (17.5%) | Sanitation, disposal, and recycling (15.2%) | Retail of food, beverages, and tobacco |

![India districts](img/india_districts_common_top3.png)

For India the lists are about **industries by number of workers**, not exports. They use the Economic Census of India (year 2005) through SHRUG. Districts and talukas (sub-districts) are in the CSV files of this issue and on the live page. The source has no village-level table. The paid commercial licence does not cover the India files.

## Limits (facts)

- The model only sees trade or employment tables. It does not see laws, prices, wages, ports, power supply, skills or politics.
- A chance is learned from the past. If the world changes in a new way, past patterns can fail.
- Trade data arrive late: this issue uses data up to 2024.
- Product names are official customs names (HS 4-digit). Some are broad and some sound odd.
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
| Strong / strength | The place has a bigger share of the activity than the world average (RCA of 1 or more). |
| RCA | Revealed comparative advantage: the place's share of an activity divided by the world's share. |
| Opportunity | An activity the place is not strong in today, ranked by its chance. |
| Chance | The model's estimate that the activity becomes a strength within 5 years. |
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
