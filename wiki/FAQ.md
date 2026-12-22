# FAQ

**Is this a promise that an industry will succeed?**
No. A high rank means similar places often grew this activity. It is a first screen, not a decision.

**Does the AI make up numbers?**
No. Exact code computes every number. A number checker rejects any AI text that contains a number not found in the data. It compares the digits, not the unit: in the registered run, most AI-written plans about jobs put a money sign on a number of jobs ([count](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md#the-ais-answers)). No test and no ranking depends on these texts.

**Which AI models are tested?**
Qwen2.5 7B Instruct and Llama 3.1 8B. Both are open-weight and run locally with Ollama, at temperature 0 with a fixed seed.

**Why hide names from the AI in the history test?**
So it cannot use what it remembers about what happened after the 'today' year. It sees anonymous codes and computed numbers only.

**Has the registered test been run?**
Yes. It finished on 19 December 2026. Of 25 registered comparisons, 4 were supported, 13 were not, 6 are uninformative and 2 could not be tested. See [[Results so far]] and the [full report](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md).

**Has anyone calculated the results a second time?**
A second program did ([`tools/recheck_from_data.py`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/tools/recheck_from_data.py)). It was written from the text of the plan and uses no code of the study. It starts from the data tables and covers all 626,324 candidates of the main years. Everything agrees. Anyone can run it (`REPRODUCE.md`, step 4a). It was made in the same project, with the same AI assistance, so it is not a review by other people.

**Were the answers seen before the plan was registered?**
One practice run was made before that, on 2 November 2026, and the plan names it (section 2.2). It tested early 'today' years only: countries up to 2009, India up to 1998. For India, the census of 2013 with the answers of the registered test was taken out of its data. For countries, the trade data of later years were there, because the run also made lists for today, but it tested no year after 2009. The plan holds the SHA-256 of the run's list of files, so nobody can change these files later. All of them are public on branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run), and [`tools/recheck_exploratory.py`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/tools/recheck_exploratory.py) checks them.

**What is the number next to a product name, such as HS 7404?**
The official customs code of a group of products. A group holds one product or several: on the live page, "What is in this group" shows their official names, and [this table](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/PRODUCT_NAMES.md) lists all 1,241 groups. The files of the study use a short name, the first words of the first product in the group, so "Copper" with code HS 7404 is copper scrap. Names are copied from the data sources as they are, also with their spelling mistakes ("Pipline transport", "Iron of steel").

**Did the AI method beat the simpler methods?**
It did not beat machine learning in any data group that could be judged. It beat the classic formula for country exports, and was below it for Indian districts and talukas. This is reported in full.

**Can I use it commercially?**
Code: AGPL-3.0-only, or a commercial licence from the author. Outputs made from the Indian census data (SHRUG) are non-commercial under any licence. See [[Licence and commercial use]].

**Does it cost anything to run?**
No. Data, code and models are free.

**Does it cover villages?**
No. The source has no village-level table. The finest level is the taluka (sub-district).
