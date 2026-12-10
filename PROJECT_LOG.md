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
