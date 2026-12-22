# First exploratory run (superseded)

Run `20261102T170352Z_real_fbdde3b6`, 2 November 2026. Kept for transparency.

Its known-answer checks failed 5 of 23. Reading them showed:
- G3 (planted signal) used a fixed pass mark of AUC 0.70 that even a perfect method could not reach on the real data (best possible 0.67 to 0.76). Redesigned: the signal strength is set so the best possible AUC is about 0.85, and a method must get 80% of the way from chance to that.
- G4 trained method B on shuffled outcomes, which need not land at exactly 0.5. Redesigned: real outcomes are shuffled within each place and the scores must fall to chance.
- The pooled comparison compared methods over different sets of years (B starts later). Fixed: pairs are compared only on years where both have a score.
- (G5 flat-score checks did not run because the main year is not tested in exploratory runs. Fixed: they use the latest tested year.)

The rerun `20261102T171906Z_real_7bd75ae9` passed all 43 checks. Both runs are disclosed in the preregistration draft, section 2.2.
