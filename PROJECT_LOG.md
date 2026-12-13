# PROJECT_LOG: Beyond the Stars

## Scope (from the proposal, the source of truth)
• Amazon Reviews 2023, two categories: Appliances and All_Beauty
• RQ1: how reliable are star ratings as sentiment labels (hand-labelled gold set, kappa)
• RQ2: Models A, B, C within and across categories (macro-F1, bootstrap intervals, 2 x 2 matrix)
• RQ3: complaint themes with BERTopic compared with LDA (c_v coherence, manual precision check)
• Four-page Streamlit dashboard; GitHub repository with README
• Must-haves only until every Must-have works

## Schedule
| Phase | Dates | Milestone |
|---|---|---|
| P0 Setup and Python foundations | 3 to 5 Dec | M0: environment ready |
| P1 Data foundation and EDA | 10 to 13 Dec | M1: data ready |
| P2 Sentiment models and gold set | 14 to 19 Dec | M2: RQ1 and RQ2 results |
| P3 Complaint themes | 20 to 23 Dec | M3: RQ3 results |
| P4 Streamlit dashboard | 24, 26 to 29 Dec | M4: dashboard working |
| P5 Final checks and code freeze | 30 to 31 Dec | M5: code freeze |

## Decisions
• LLM agent removed from scope
• Two categories only: Appliances and All_Beauty
• Error analysis (about 50 misclassified reviews per model) is a Must-have
• Model D (local LLM zero-shot) is optional, only if ahead of schedule
• Commits use the GitHub noreply email

## Environment
• Miniforge at ~/miniforge3, conda environment `beyond-stars` (Python 3.11), channel conda-forge only
• Create: `conda env create -f environment.yml`; exact versions in environment.lock.yml
• Import test: `python scripts/check_imports.py`
• Jupyter kernel: "Python 3.11 (beyond-stars)"

## Session log

### 8 Dec 2026: P0 Setup
• Done: Miniforge installed; `beyond-stars` environment built; all 17 libraries import; PyTorch MPS (M2 GPU) works; VS Code Python and Jupyter extensions present; Jupyter kernel registered; Git repo, .gitignore and first commit.
• Decisions: conda-forge only (removed Anaconda "defaults" from ~/.condarc); Streamlit pinned to >=1.60 because the solver picked 1.9, which broke with the new protobuf; proposal kept in docs/private/ and not committed.
• Files changed: .claude/settings.json, .gitignore, .vscode/settings.json, environment.yml, environment.lock.yml, scripts/check_imports.py, PROJECT_LOG.md, folder structure.
• Open problems: GitHub repository not yet created (needs Linoshan's GitHub login); about 3 days behind the plan (P0 was due 5 Dec), so P1 must be tight.
• Next step: create the GitHub repository and push; start P1 by downloading the four Appliances and All_Beauty files into data/raw/.

### 10 Dec 2026: P1 data foundation and Model A (target: Interim Submission 1)
• Done: downloaded the four raw files (1.6 GB); notebooks 01 to 05 built and run: load into DuckDB, clean and weak labels, Product Analysis Set and Modelling Sample with product-grouped 70/10/20 splits, EDA (8 charts in figures/), Model A baseline (results/), gold_set_to_label.csv (300 reviews, stars hidden).
• Key numbers: cleaned reviews Appliances 2,103,926 and All_Beauty 693,547; Modelling Sample 50,000 per category (no product in two splits, checked); Product Analysis Set 40 products per category (198,018 and 34,122 reviews). Model A test macro-F1: Appliances 0.649 (LogReg) and 0.650 (SVM); All_Beauty 0.673 (LogReg) and 0.668 (SVM). Neutral is the hardest class (F1 0.25 to 0.35).
• Decisions: 40 products in the Product Analysis Set (smallest has 499 reviews, so All_Beauty stays and the Health & Personal Care fallback is not needed); reviews under 3 words kept for counts but excluded from modelling; hash-based seeded sampling (seed 42); gold set drawn from the test split, text only (titles excluded because they often contain the star rating).
• Files changed: notebooks/01 to 05, scripts/download_data.py, results/model_a_*.csv, figures/fig01 to fig09, gold_set_to_label.csv, environment files.
• Open problems: Linoshan must fill the human_label column in gold_set_to_label.csv (negative, neutral or positive) without looking at stars; written annotation guideline not yet drafted; the Model A scores are against star labels only (gold-set scores come after labelling); the EDA shows the share of negative reviews rose from about 2015, to mention in the report.
• Next step: label the gold set, then Model B (sentence embeddings) and Model C (pretrained transformer), cross-category matrix and bootstrap intervals (P2).

### 10 Dec 2026 (later): labelling tool, Models B and C
• Done: annotation_guideline.md; labelling/label_app.py (Streamlit, saves each click to gold_set_to_label.csv, resumes at first unlabelled review); notebook 06 (Model B, MiniLM embeddings + LogReg) and 07 (Model C, pretrained RoBERTa, no training); results in results/model_b_* and model_c_*; fig10 and fig11.
• Key numbers (test macro-F1 against star labels): Model B Appliances 0.555, All_Beauty 0.615; Model C Appliances 0.579, All_Beauty 0.632; for comparison Model A about 0.65 and 0.67. Embedding 100,000 reviews took about 1.2 minutes on the M2 GPU; Model C took 1.4 minutes for 20,002 reviews.
• Decisions: guideline rule for delivery or seller complaints is to label the verdict on the product when it is judged, otherwise the sentiment expressed; embeddings cached in data/interim/ (not committed) for BERTopic reuse.
• Open problems: gold set still to be labelled by Linoshan; these scores are against star labels only, so they are not yet evidence about label reliability; bootstrap intervals and McNemar test not yet done.
• Next step: after labelling, score Models A, B and C against the gold labels, then Cohen's kappa by star level, cross-category matrix, bootstrap intervals, error analysis.

### 13 Dec 2026: P2 RQ1, evaluation, transfer, error analysis
• Done: notebooks 08 (RQ1 kappa), 09 (Models A, B, C vs stars and gold, bootstrap CIs, McNemar), 10 (2 x 2 transfer, A and B), 11 (error analysis, 148 unique reviews coded), 12 (relabel_50.csv); scripts/evalkit.py; results in results/ (rq1_*, evaluation_*, cross_category_*, error_analysis_*), figures fig12 to fig15; gold labels committed.
• RQ1 (kappa, stars vs human): Appliances 0.57 plain, 0.59 re-weighted (95% CI 0.47 to 0.74, moderate); All_Beauty 0.62 plain, 0.70 re-weighted (0.58 to 0.80, substantial); both categories re-weighted 0.64 (0.55 to 0.74). Weakest stars: 3-star (agreement 17% Appliances, 37% All_Beauty; most 3-star reviews read as negative), then 4-star (73% and 70%). 1-2 stars agree 87 to 100%.
• Models, macro-F1 vs stars on full test set: A_LogReg 0.649 / 0.673, B 0.555 / 0.615, C 0.579 / 0.632 (Appliances / All_Beauty). Vs human gold (re-weighted): A 0.549 / 0.648, B 0.540 / 0.557, C 0.617 / 0.635. Model A drops 0.11 (CI -0.19 to -0.05) against humans in Appliances; Model C does not drop. Gold intervals are wide (150 reviews per category).
• Transfer drop (macro-F1 vs stars): A_LogReg 0.038 and 0.039; A_LinearSVM 0.020 and 0.038; B 0.038 and 0.077. Small to moderate; B transfers worst.
• Error analysis (50 per model, vs stars): mixed opinions 36 to 48%; subtle wording (negation, narrative) 14 to 32%; short or vague text 24% for C; delivery, seller or listing issues 14% for A and C; star-text mismatch only 2 to 4%; most errors are 4 or 5 star reviews predicted neutral.
• Decisions: Model A main version = LogReg (better validation score); human-label scores re-weighted to the real star mix; bootstrap resamples products (test sets) or reviews within star level (gold); error types coded by Claude from the first 330 characters of each review, so Linoshan should spot-check results/error_analysis_coded.csv; kappa per star level is undefined (star label constant), so agreement with Wilson intervals is reported instead.
• Open problems: intra-rater kappa needs relabel_50.csv labelled on or after 20 Dec; gold-set error types and a second labeller optional; Model D optional; theme discovery (P3) not started.
• Next step: P3 BERTopic and LDA on negative reviews (reuse cached embeddings in data/interim/).

### 13 Dec 2026 (later): fairness check and start of P3
• Done: notebook 13 (fairness check on the same 300 gold reviews, paired bootstrap CIs, model gaps); results/rq2_conclusion_draft.md; notebook 14 (BERTopic and LDA on negative reviews); results/topics_to_name.csv and .md; theme_check_to_label.csv (100 per category); table negative_topic_assignments in DuckDB; fig16 and fig17.
• Fairness (pooled 300 gold reviews, re-weighted, macro-F1 human minus stars): A_LogReg -0.093 (CI -0.144 to -0.045), A_LinearSVM -0.098 (-0.158 to -0.039), B -0.044 (-0.101 to 0.020), C +0.030 (-0.040 to 0.109). Against humans C 0.628, A 0.594, B 0.548; C minus A not significant (+0.034, CI -0.043 to 0.117). RQ2 conclusion revised: A's lead over C holds only against stars.
• Topics: negative reviews used 8,216 Appliances and 11,013 All_Beauty (the 15,000 cap is not reached). BERTopic min_cluster_size 80 chosen by c_v among 12 to 35 topics: 19 topics (14.6% outliers) and 22 topics (29.9% outliers). c_v BERTopic vs LDA with same topic numbers: Appliances 0.537 vs 0.481; All_Beauty 0.508 vs 0.525. Diversity BERTopic 0.70 and 0.75, LDA 0.82 and 0.79.
• Decisions: topics fitted on the negative reviews of the Modelling Sample (reuses cached embeddings); outliers reassigned to nearest topic with was_outlier flag kept; BERTopic cluster size tuned by c_v while LDA is tied to its topic count (slight advantage to BERTopic, to state in the report).
• Open problems: many raw topics group by product type (washer, ice maker, shampoo) rather than by complaint reason, so curation into 8 to 12 complaint themes needs merging by reason; Linoshan to name topics in topics_to_name.csv and complete theme_check_to_label.csv; intra-rater relabel on or after 20 Dec.
• Next step: after naming, compute assignment precision from the manual check, assign themes to the Product Analysis Set (embed its negative reviews and transform with the saved BERTopic models in models/).

### 13 Dec 2026 (later): reason-focused topics (version 2, one attempt)
• Done: notebook 15. Product words (any word in at least 10 product titles of the category, 3,440 Appliances and 6,931 All_Beauty, minus a protected list of complaint-reason words) were masked in the negative reviews, which were re-embedded with MiniLM and run through the same BERTopic and LDA procedure (same tuning rule; LDA with the same topic count). Version 1 is kept as a finding in files ending _v1_product_type and table negative_topic_assignments_v1.
• Finding (RQ3): on raw reviews, embedding-based topics mostly describe WHICH product (version 1: 18 of 19 Appliances and 20 of 22 All_Beauty topics are product-type by word yardstick). After masking product words (version 2) the topics describe reasons: leaks, size and fit, damaged package, broke or cracked, smell or taste, noise, short lifespan, wrong item or not as described, picture or colour mismatch, installation, warranty and service, heat damage, cheap quality.
• Coherence c_v (different texts, so not a strict ranking between versions): v1 BERTopic 0.537 and 0.508, LDA 0.481 and 0.525; v2 BERTopic 0.460 and 0.443, LDA 0.473 and 0.406 (Appliances and All_Beauty). v2 BERTopic has 35 and 26 topics with 33% and 32% outliers. In v2 BERTopic beats LDA on All_Beauty but not Appliances.
• Caveat: the product-share yardstick is zero in v2 by construction (words were deleted), so the judgement that v2 is more reason-based rests on reading the topic words as well; many v2 topics overlap (several generic "does not work, waste of money" topics) and need merging; a few are junk (Spanish words, "son favor color"); skin reaction is only weakly present in All_Beauty.
• Decisions: version 2 promoted to the main version: results/topics_to_name.csv/.md and theme_check_to_label.csv regenerated from it (examples show original text); v1 versions kept under *_v1_product_type.
• Open problems: Linoshan to name and merge topics (35 and 26) into 8 to 12 themes per category and complete theme_check_to_label.csv; intra-rater relabel on or after 20 Dec.

### 13 Dec 2026 (later): theme codebook draft
• Done: scripts/make_codebook.py; results/theme_codebook.md (12 Appliances themes, 10 All_Beauty themes, each plus "Other / unusable", with definitions, include and exclude rules, boundary rules and suggested topics); results/topics_to_name.csv now has suggested_theme and suggestion_confidence for all 61 topics; topics_to_name.md shows each suggestion.
• Decisions: theme_name left empty for Linoshan; topics with the same theme_name are treated as merged, so the merge_into_topic_id column was removed; generic complaints with no reason ("waste of money", "horrible") and non-English topics go to "Other / unusable" (4% of Appliances and 6% of All_Beauty clustered reviews); shares in the codebook cover clustered reviews only (outliers were reassigned later by nearest topic).
• Open problems: Linoshan to fill theme_name and complete theme_check_to_label.csv; All_Beauty "Bad smell, texture or skin reaction" is one large topic (2,078 reviews), so skin reaction cannot be separated from smell without a further split.
• Next step: after theme_name is filled, map themes to all negative reviews, compute assignment precision from the manual check, and assign themes to the Product Analysis Set.
