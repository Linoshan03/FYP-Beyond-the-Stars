# Theme codebook (draft for Linoshan to confirm)

How to use: in results/topics_to_name.csv, type a theme name into theme_name for every topic. Copy names exactly from this file (or invent your own). Topics with the same theme_name are merged automatically. Suggestions are only suggestions: the column suggested_theme is mine, theme_name is yours. Use exactly `Other / unusable` for junk topics.

Rules for every theme: a theme is the main REASON for the complaint, not the product. If a review gives two reasons, use the first or strongest one. Reviews with no reason ('waste of money', 'horrible') and non-English reviews go to `Other / unusable`.

## Appliances

Suggested grouping covers 5,476 negative reviews in 35 topics.

| # | Theme (copy exactly) | Suggested topics | Reviews | Share |
|---|---|---|---|---|
| 1 | Does not fit or wrong size | 0, 3, 14 | 1,103 | 20% |
| 2 | Not compatible with my model or wrong part | 9, 12*, 18, 33 | 508 | 9% |
| 3 | Leaks | 2 | 278 | 5% |
| 4 | Arrived damaged or defective | 4 | 254 | 5% |
| 5 | Broke, cracked or poor build quality | 1*, 5, 19, 21 | 760 | 14% |
| 6 | Stopped working after weeks or months | 8, 10*, 17, 23*, 26, 32* | 744 | 14% |
| 7 | Did not work or poor performance | 22, 24*, 25*, 27*, 28*, 34* | 480 | 9% |
| 8 | Noise | 7 | 222 | 4% |
| 9 | Smell, taste or residue | 6 | 239 | 4% |
| 10 | Overheating, burning or melting | 15 | 140 | 3% |
| 11 | Not as pictured or items missing | 16, 20 | 240 | 4% |
| 12 | Warranty, service or returns problem | 11, 13* | 303 | 6% |
| - | Other / unusable | 29*, 30, 31* | 205 | 4% |

(* = medium or low confidence suggestion, please check the examples)

**Does not fit or wrong size**: The part or product is physically the wrong size or shape and does not fit where it should.
- Include: Too small or too large, does not fit my machine, wrong dimensions.
- Exclude: Wrong model or compatibility error message (use 'Not compatible'); stopped fitting after weeks.

**Not compatible with my model or wrong part**: It is listed for the buyer's model but is not compatible, or it is the wrong part.
- Include: Not the right part, does not work with Keurig 2.0, not like the original brand part, error message about the part.
- Exclude: Pure size complaints (use 'Does not fit').

**Leaks**: Water or liquid leaks from the product.
- Include: Leaking filter, flooded floor, dripping hose, leaks after installing.
- Exclude: Leaking only because it arrived damaged (use 'Arrived damaged').

**Arrived damaged or defective**: Product was damaged, dented, opened or defective when it arrived.
- Include: Dented unit, broken on arrival, box crushed, opened packaging.
- Exclude: Breaks after use (use 'Broke, cracked or poor build quality').

**Broke, cracked or poor build quality**: A part snaps, cracks, bends or falls off in use, or the build is flimsy or cheap.
- Include: Plastic cracked, wheel fell off, handle loose, flimsy, cheap material.
- Exclude: Electrical or functional failure with no visible breakage (use 'Stopped working').

**Stopped working after weeks or months**: It worked at first, then failed after a short time.
- Include: Worked for 2 months then died, lasted one year, stopped making ice.
- Exclude: Never worked (use 'Did not work').

**Did not work or poor performance**: It never worked, or does not do its job well.
- Include: Did not work out of the box, weak, does not seal, does not clean, bad coffee.
- Exclude: Worked then failed (use 'Stopped working').

**Noise**: Too loud, grinding, squeaking or rattling.
- Include: Loud fan, grinding noise, noisy again after a few months.
- Exclude: Noise as a symptom of a broken part, if the review mainly says it broke.

**Smell, taste or residue**: Unpleasant smell or taste, chemical odour, residue.
- Include: Water tastes bad, smells of chemicals, leaves residue on clothes.

**Overheating, burning or melting**: Heat damage: burnt out, melted, burn marks or safety risk from heat.
- Include: Heating element burnt, melted gasket, burn hole.
- Exclude: Simply not heating (use 'Did not work').

**Not as pictured or items missing**: Item differs from the photo or listing, or part of the order is missing.
- Include: Not the one pictured, received 1 of 2, wrong colour.
- Exclude: Wrong model compatibility (use 'Not compatible').

**Warranty, service or returns problem**: Complaint about warranty, customer service, repair or return handling.
- Include: Past the return window, company would not replace, repair man, no refund.
- Exclude: Product failure alone with no service complaint.

**Other / unusable**: junk or unusable topics, non-English reviews, and complaints that give no reason. Suggested topics: 29, 30, 31. These stay in the data but are excluded from the theme shares on the dashboard.

Boundary rules:
- Fit vs compatible: wrong physical size = 'Does not fit'; wrong model, wrong part or an error message = 'Not compatible'.
- Broke vs damaged: breaks during use = 'Broke'; broken or dented on arrival = 'Arrived damaged'.
- Stopped vs did not work: worked first then failed = 'Stopped working'; never worked = 'Did not work'.

## All_Beauty

Suggested grouping covers 7,474 negative reviews in 26 topics.

| # | Theme (copy exactly) | Suggested topics | Reviews | Share |
|---|---|---|---|---|
| 1 | Does not work or ineffective | 4*, 11, 12, 17* | 803 | 11% |
| 2 | Bad smell, texture or skin reaction | 0 | 2,078 | 28% |
| 3 | Wrong size, fit or length | 1, 5*, 25* | 1,033 | 14% |
| 4 | Not as described or pictured | 2, 9, 20*, 21* | 1,026 | 14% |
| 5 | Wrong or missing items received | 10, 18* | 300 | 4% |
| 6 | Fake or not genuine | 24 | 92 | 1% |
| 7 | Arrived damaged, broken or leaking | 3, 23* | 648 | 9% |
| 8 | Stopped working or broke soon | 7, 16* | 346 | 5% |
| 9 | Cheap or poor quality | 8, 13 | 386 | 5% |
| 10 | Hair sheds or tangles | 15 | 131 | 2% |
| - | Other / unusable | 6*, 14, 19*, 22* | 631 | 8% |

(* = medium or low confidence suggestion, please check the examples)

**Does not work or ineffective**: The product does not do what it should.
- Include: Does not cover, does not hold hair, peels off, does not remove colour, does not stay on.
- Exclude: Stopped working after a while (use 'Stopped working or broke soon').

**Bad smell, texture or skin reaction**: Unpleasant smell, texture, feel or a reaction on skin or hair.
- Include: Strong odour, dries out hair or skin, sticky, clumpy, irritation, breakout.
- Exclude: Product ineffective with no sensory complaint.

**Wrong size, fit or length**: Size, fit, length or thickness is wrong for the buyer.
- Include: Too small, too tight, too short, too thin, much smaller than expected.
- Exclude: Colour or look differing from the picture (use 'Not as described').

**Not as described or pictured**: Looks, colour, texture or quality differ from the listing or photos.
- Include: Nothing like the picture, wrong shade, not what I expected, description says otherwise.
- Exclude: Wrong item sent or items missing (use 'Wrong or missing items').

**Wrong or missing items received**: A different product was sent, or the quantity is short.
- Include: Received 3 instead of 4, wrong lashes, missing pieces.

**Fake or not genuine**: Suspected counterfeit or not the same as the genuine brand product.
- Include: Fake, knock-off, different from the store version.

**Arrived damaged, broken or leaking**: Damaged, broken, opened or leaking on arrival or in the packaging.
- Include: Arrived broken, cracked, leaked in the bag, seal open.
- Exclude: Breaks later in use (use 'Stopped working or broke soon').

**Stopped working or broke soon**: Failed or fell apart after a short period of use.
- Include: Worked twice then stopped, battery dies, fell apart after a week.
- Exclude: Never worked (use 'Does not work').

**Cheap or poor quality**: Cheap-looking, flimsy or poor materials, not worth the price.
- Include: Poor quality, cheaply made, overpriced for what it is.
- Exclude: Specific failure such as shedding or breaking.

**Hair sheds or tangles**: Hair products shed, tangle or matte.
- Include: Sheds terribly, hair falls out, tangles.

**Other / unusable**: junk or unusable topics, non-English reviews, and complaints that give no reason. Suggested topics: 6, 14, 19, 22. These stay in the data but are excluded from the theme shares on the dashboard.

Boundary rules:
- Not as described vs wrong item: looks different from the photo = 'Not as described'; a different product or too few pieces = 'Wrong or missing items'.
- Damaged vs stopped: broken or leaking on arrival = 'Arrived damaged'; fails after some use = 'Stopped working or broke soon'.
- Size vs not as described: length, thickness and fit problems = 'Wrong size'; colour and look = 'Not as described'.

