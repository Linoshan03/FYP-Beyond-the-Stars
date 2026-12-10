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
