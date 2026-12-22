# Model card

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
Licence of this document: CC BY 4.0.

| Item | Fact |
|---|---|
| What the models do | Rank candidate activities for a place by the chance it becomes strong in them within 5 years |
| Methods | R random; A relatedness density; B1 logistic regression; B2 random forest; B histogram gradient boosting (scikit-learn); C language-model re-ranking of B's top 25 |
| Inputs (features) | density, current RCA, RCA trend, product complexity (PCI), place complexity (ECI), log place size, log activity size, activity world growth, place diversity, activity ubiquity |
| Training data for B, B1, B2 | earlier 'today' years whose 5-year outcome was already known at the prediction year |
| Tuning of B | 4 fixed settings (`config.yaml`, `ml_tuning.grid`), chosen on the newest past year only |
| Language models for C | `qwen2.5:7b-instruct`, `llama3.1:8b` through Ollama, temperature 0, seed 20261028. Exact weights (Ollama digest) in the registered run: Qwen `845dbda0ea48ed749caafd9e6037047aa19acfcfd82e704d7ca97d631a0b697e`, Llama `46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e` |
| What C may see | computed features only, names replaced by anonymous codes, candidates in random order |
| Seeds | master 20261028; `PYTHONHASHSEED=0` |
| Scores | `docs/BENCHMARK.md`, section 8 (registered test) and section 7 (exploratory, countries, early years); in words: `docs/RESULTS.md` |
| Result in one line | in the registered test, B beat A for country exports and Indian talukas; C did not beat B in any data group that could be judged |
| Robustness checks (plan, section 4.5) | `docs/ROBUSTNESS.md` |
| Not measured | whether the chance values are well calibrated (for example, if 20 of 100 suggestions with a chance of 20% come true) |
| Known limits | new strengths are rare, so most single suggestions do not come true; India data ends in 2013; trade data lags about 1 to 2 years; the job data of countries have an error in the source (`docs/DATA_BREAKS.md`); the number checker compares digits, not units, so AI-written plans can carry a wrong unit (`docs/RESULTS.md`, "The AI's answers"); scores describe ranking, not causes |
| Safety | weapons, ammunition and explosives are never shown as recommendations but are logged; risky legal goods carry a warning; scores are never altered (`docs/SAFETY.md`) |
| Not for | deciding alone where public money goes; planning harm; getting around trade controls |
