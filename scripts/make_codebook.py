"""Adds suggested_theme to results/topics_to_name.csv and writes results/theme_codebook.md.
theme_name is NEVER filled here: it is for the developer. Topics with the same final theme_name are treated as merged."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OTHER = "Other / unusable"

# category -> {theme: (definition, include, exclude)}
CODEBOOK = {
 "Appliances": {
  "Does not fit or wrong size": ("The part or product is physically the wrong size or shape and does not fit where it should.", "Too small or too large, does not fit my machine, wrong dimensions.", "Wrong model or compatibility error message (use 'Not compatible'); stopped fitting after weeks."),
  "Not compatible with my model or wrong part": ("It is listed for the buyer's model but is not compatible, or it is the wrong part.", "Not the right part, does not work with Keurig 2.0, not like the original brand part, error message about the part.", "Pure size complaints (use 'Does not fit')."),
  "Leaks": ("Water or liquid leaks from the product.", "Leaking filter, flooded floor, dripping hose, leaks after installing.", "Leaking only because it arrived damaged (use 'Arrived damaged')."),
  "Arrived damaged or defective": ("Product was damaged, dented, opened or defective when it arrived.", "Dented unit, broken on arrival, box crushed, opened packaging.", "Breaks after use (use 'Broke, cracked or poor build quality')."),
  "Broke, cracked or poor build quality": ("A part snaps, cracks, bends or falls off in use, or the build is flimsy or cheap.", "Plastic cracked, wheel fell off, handle loose, flimsy, cheap material.", "Electrical or functional failure with no visible breakage (use 'Stopped working')."),
  "Stopped working after weeks or months": ("It worked at first, then failed after a short time.", "Worked for 2 months then died, lasted one year, stopped making ice.", "Never worked (use 'Did not work')."),
  "Did not work or poor performance": ("It never worked, or does not do its job well.", "Did not work out of the box, weak, does not seal, does not clean, bad coffee.", "Worked then failed (use 'Stopped working')."),
  "Noise": ("Too loud, grinding, squeaking or rattling.", "Loud fan, grinding noise, noisy again after a few months.", "Noise as a symptom of a broken part, if the review mainly says it broke."),
  "Smell, taste or residue": ("Unpleasant smell or taste, chemical odour, residue.", "Water tastes bad, smells of chemicals, leaves residue on clothes.", ""),
  "Overheating, burning or melting": ("Heat damage: burnt out, melted, burn marks or safety risk from heat.", "Heating element burnt, melted gasket, burn hole.", "Simply not heating (use 'Did not work')."),
  "Not as pictured or items missing": ("Item differs from the photo or listing, or part of the order is missing.", "Not the one pictured, received 1 of 2, wrong colour.", "Wrong model compatibility (use 'Not compatible')."),
  "Warranty, service or returns problem": ("Complaint about warranty, customer service, repair or return handling.", "Past the return window, company would not replace, repair man, no refund.", "Product failure alone with no service complaint."),
 },
 "All_Beauty": {
  "Does not work or ineffective": ("The product does not do what it should.", "Does not cover, does not hold hair, peels off, does not remove colour, does not stay on.", "Stopped working after a while (use 'Stopped working or broke soon')."),
  "Bad smell, texture or skin reaction": ("Unpleasant smell, texture, feel or a reaction on skin or hair.", "Strong odour, dries out hair or skin, sticky, clumpy, irritation, breakout.", "Product ineffective with no sensory complaint."),
  "Wrong size, fit or length": ("Size, fit, length or thickness is wrong for the buyer.", "Too small, too tight, too short, too thin, much smaller than expected.", "Colour or look differing from the picture (use 'Not as described')."),
  "Not as described or pictured": ("Looks, colour, texture or quality differ from the listing or photos.", "Nothing like the picture, wrong shade, not what I expected, description says otherwise.", "Wrong item sent or items missing (use 'Wrong or missing items')."),
  "Wrong or missing items received": ("A different product was sent, or the quantity is short.", "Received 3 instead of 4, wrong lashes, missing pieces.", ""),
  "Fake or not genuine": ("Suspected counterfeit or not the same as the genuine brand product.", "Fake, knock-off, different from the store version.", ""),
  "Arrived damaged, broken or leaking": ("Damaged, broken, opened or leaking on arrival or in the packaging.", "Arrived broken, cracked, leaked in the bag, seal open.", "Breaks later in use (use 'Stopped working or broke soon')."),
  "Stopped working or broke soon": ("Failed or fell apart after a short period of use.", "Worked twice then stopped, battery dies, fell apart after a week.", "Never worked (use 'Does not work')."),
  "Cheap or poor quality": ("Cheap-looking, flimsy or poor materials, not worth the price.", "Poor quality, cheaply made, overpriced for what it is.", "Specific failure such as shedding or breaking."),
  "Hair sheds or tangles": ("Hair products shed, tangle or matte.", "Sheds terribly, hair falls out, tangles.", ""),
 },
}

# suggestions: (category, topic_id) -> (theme, confidence)
S = {}
def put(cat, theme, conf, ids):
    for i in ids: S[(cat, i)] = (theme, conf)
A, B = "Appliances", "All_Beauty"
put(A, "Does not fit or wrong size", "high", [0, 3, 14])
put(A, "Not compatible with my model or wrong part", "high", [9, 18, 33]); put(A, "Not compatible with my model or wrong part", "medium", [12])
put(A, "Leaks", "high", [2])
put(A, "Arrived damaged or defective", "high", [4])
put(A, "Broke, cracked or poor build quality", "high", [5, 19, 21]); put(A, "Broke, cracked or poor build quality", "medium", [1])
put(A, "Stopped working after weeks or months", "high", [8, 17, 26]); put(A, "Stopped working after weeks or months", "medium", [10, 23, 32])
put(A, "Did not work or poor performance", "high", [22]); put(A, "Did not work or poor performance", "medium", [24, 25, 27, 28, 34])
put(A, "Noise", "high", [7])
put(A, "Smell, taste or residue", "high", [6])
put(A, "Overheating, burning or melting", "high", [15])
put(A, "Not as pictured or items missing", "high", [16, 20])
put(A, "Warranty, service or returns problem", "high", [11]); put(A, "Warranty, service or returns problem", "medium", [13])
put(A, OTHER, "high", [30]); put(A, OTHER, "medium", [29]); put(A, OTHER, "low", [31])
put(B, "Does not work or ineffective", "high", [11, 12]); put(B, "Does not work or ineffective", "medium", [4, 17])
put(B, "Bad smell, texture or skin reaction", "high", [0])
put(B, "Wrong size, fit or length", "high", [1]); put(B, "Wrong size, fit or length", "medium", [5, 25])
put(B, "Not as described or pictured", "high", [2, 9]); put(B, "Not as described or pictured", "medium", [20, 21])
put(B, "Wrong or missing items received", "high", [10]); put(B, "Wrong or missing items received", "medium", [18])
put(B, "Fake or not genuine", "high", [24])
put(B, "Arrived damaged, broken or leaking", "high", [3]); put(B, "Arrived damaged, broken or leaking", "medium", [23])
put(B, "Stopped working or broke soon", "high", [7]); put(B, "Stopped working or broke soon", "medium", [16])
put(B, "Cheap or poor quality", "high", [8, 13])
put(B, "Hair sheds or tangles", "high", [15])
put(B, OTHER, "high", [14]); put(B, OTHER, "medium", [19, 22]); put(B, OTHER, "low", [6])

df = pd.read_csv(ROOT / "results" / "topics_to_name.csv")
assert df.theme_name.isna().all(), "theme_name already filled by someone: not touching it"
keys = list(zip(df.category, df.topic_id)); assert all(k in S for k in keys) and len(S) == len(keys), "every topic needs a suggestion"
df["suggested_theme"] = [S[k][0] for k in keys]; df["suggestion_confidence"] = [S[k][1] for k in keys]
df = df.drop(columns=["merge_into_topic_id"])
cols = [c for c in df.columns if c not in ("suggested_theme", "suggestion_confidence", "theme_name", "notes")] + ["suggested_theme", "suggestion_confidence", "theme_name", "notes"]
df[cols].to_csv(ROOT / "results" / "topics_to_name.csv", index=False)

# readable topic list with suggestions
with open(ROOT / "results" / "topics_to_name.md", "w") as fh:
    fh.write("Version 2: topics describe the REASON for complaining (product words were removed before modelling). Examples show the original review text.\n"
             "Each topic has a SUGGESTED theme (see theme_codebook.md). Fill only theme_name in topics_to_name.csv; topics with the same theme_name are merged.\n\n")
    for cat, d in df.groupby("category", sort=False):
        fh.write(f"# {cat}\n\n")
        for _, r in d.iterrows():
            fh.write(f"## Topic {r.topic_id}: {r.n_reviews} reviews ({r.share_of_negatives_pct}%)  ->  suggested: {r.suggested_theme} ({r.suggestion_confidence})\nWords: {r.top_words}\n")
            for e in (r.example_1, r.example_2, r.example_3):
                if isinstance(e, str) and e: fh.write(f"- {e}\n")
            fh.write("\n")

# codebook
with open(ROOT / "results" / "theme_codebook.md", "w") as fh:
    fh.write("# Theme codebook (draft for Linoshan to confirm)\n\n"
             "How to use: in results/topics_to_name.csv, type a theme name into theme_name for every topic. Copy names exactly from this file (or invent your own). Topics with the same theme_name are merged automatically. Suggestions are only suggestions: the column suggested_theme is mine, theme_name is yours. Use exactly `Other / unusable` for junk topics.\n\n"
             "Rules for every theme: a theme is the main REASON for the complaint, not the product. If a review gives two reasons, use the first or strongest one. Reviews with no reason ('waste of money', 'horrible') and non-English reviews go to `Other / unusable`.\n\n")
    for cat, themes in CODEBOOK.items():
        d = df[df.category == cat]; tot = d.n_reviews.sum(); fh.write(f"## {cat}\n\n")
        fh.write(f"Suggested grouping covers {tot:,} negative reviews in {len(d)} topics.\n\n| # | Theme (copy exactly) | Suggested topics | Reviews | Share |\n|---|---|---|---|---|\n")
        order = list(themes) + [OTHER]
        for n, t in enumerate(order, 1):
            x = d[d.suggested_theme == t]; ids = ", ".join(f"{i}" + ("*" if c != "high" else "") for i, c in zip(x.topic_id, x.suggestion_confidence))
            fh.write(f"| {n if t != OTHER else '-'} | {t} | {ids} | {x.n_reviews.sum():,} | {100 * x.n_reviews.sum() / tot:.0f}% |\n")
        fh.write("\n(* = medium or low confidence suggestion, please check the examples)\n\n")
        for t, (de, inc, exc) in themes.items():
            fh.write(f"**{t}**: {de}\n- Include: {inc}\n" + (f"- Exclude: {exc}\n" if exc else "") + "\n")
        o = d[d.suggested_theme == OTHER]
        fh.write(f"**{OTHER}**: junk or unusable topics, non-English reviews, and complaints that give no reason. Suggested topics: " + ", ".join(f"{i}" for i in o.topic_id) + ". These stay in the data but are excluded from the theme shares on the dashboard.\n\n")
        fh.write("Boundary rules:\n" + ("- Fit vs compatible: wrong physical size = 'Does not fit'; wrong model, wrong part or an error message = 'Not compatible'.\n- Broke vs damaged: breaks during use = 'Broke'; broken or dented on arrival = 'Arrived damaged'.\n- Stopped vs did not work: worked first then failed = 'Stopped working'; never worked = 'Did not work'.\n" if cat == "Appliances" else
        "- Not as described vs wrong item: looks different from the photo = 'Not as described'; a different product or too few pieces = 'Wrong or missing items'.\n- Damaged vs stopped: broken or leaking on arrival = 'Arrived damaged'; fails after some use = 'Stopped working or broke soon'.\n- Size vs not as described: length, thickness and fit problems = 'Wrong size'; colour and look = 'Not as described'.\n") + "\n")
print(df.groupby(["category", "suggested_theme"]).n_reviews.agg(["count", "sum"]).to_string())
