# RQ2 conclusion (draft, updated after the fairness check, 13 Dec 2026)

**RQ2.** How do classical, embedding-based and pretrained transformer approaches compare for three-class review sentiment classification, and how well does each transfer from one product category to another?

## Findings
• **Against the star labels (full test sets, about 10,000 reviews per category):** Model A (TF-IDF) is best (macro-F1 0.649 Appliances, 0.673 All_Beauty), then Model C (0.579, 0.632), then Model B (0.555, 0.615). The intervals are narrow, so this ranking is reliable, and A beats C significantly on Appliances (McNemar p < 0.0001).
• **Against the human gold labels (same 300 reviews as the star comparison, re-weighted to the real star mix):** pooled macro-F1 is C 0.628, A 0.594, B 0.548. The gap between C and A is not distinguishable from zero (C minus A = +0.034, 95% CI -0.043 to +0.117). Only in All_Beauty is B clearly weaker than A (-0.091, CI 0.023 to 0.168 in A's favour).
• **The star-label advantage of Model A is partly an artefact of the labels.** Model A scores 0.093 lower (CI -0.144 to -0.045) against the human labels than against the stars on the same reviews; Model C shows no significant shift (+0.030, CI -0.040 to +0.109). Models trained on stars reproduce the stars' errors, so scores against stars flatter them.
• **Transfer:** moving to the other category costs Model A about 2 to 4 macro-F1 points and Model B 4 to 8 points (B transfers worst, especially onto All_Beauty); Model C, which is untrained, scores 0.579 and 0.632 in the two categories.
• **Why models fail:** mixed opinions (36 to 48% of sampled errors), subtle wording (14 to 32%), very short text (24% for C), and delivery or seller complaints (about 14% for A and C). Only 2 to 4% of sampled errors are obvious star-text mismatches. Most errors are 4 or 5 star reviews predicted neutral.

## Conclusion (cautious)
1. On star labels, the simple TF-IDF baseline beats both the embedding model and the untrained transformer, so "more complex" does not mean "better" here.
2. That advantage shrinks or disappears when models are judged by a human reader: on 300 reviews we cannot separate Model A from Model C, and Model C, which never saw the stars, is the only model whose score does not fall.
3. Sentence embeddings with Logistic Regression (Model B) are the weakest family against stars and transfer least well.
4. All three families lose only a few points across categories, so category-specific vocabulary is a modest rather than severe problem for this pair of categories.

## Limits to state in the report
• The gold set has 150 reviews per category, so human-label intervals are wide; claims about ranking against humans are tentative.
• One labeller; intra-rater kappa (relabel_50.csv, on or after 20 Dec) is still to come.
• Error types were coded from the first 330 characters of each review by one coder and need a spot check.
