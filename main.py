# Writes the midnight pantry recipe card as the entry text.
# One bowl, 8 minutes, cupboard-only: chili-peanut noodles with frozen peas.
# Ratios scale linearly; the sauce is 25g peanut butter to 60ml hot noodle water.
import os

ENTRY = 'MIDNIGHT CHILI-PEANUT NOODLES (1 bowl, 8 min)\nCupboard: 85g instant noodles (discard soup packet), 25g peanut butter, 15ml soy sauce, 10ml rice/black vinegar, 5ml chili oil or 1/2 tsp chili flakes, 5g sugar, 60g frozen peas, 1 garlic clove or 1/2 tsp garlic powder.\nSauce: whisk peanut butter, soy, vinegar, chili, sugar and garlic with 60ml hot noodle water until glossy, like thin tahini.\n1) Boil noodles 2 min; add peas for final 60 sec. Reserve 120ml water, drain.\n2) Return pan to low heat. Add noodles, peas and sauce; toss 45-60 sec, splashing in reserved water 15ml at a time until every strand shines and sauce clings, not pools.\n3) Rest 30 sec off heat; toss once more. Eat straight from the bowl.\nPro tip: never add cold water to peanut sauce - it seizes into clumps. Hot starchy noodle water melts it silky and helps it grip.\n'

assert ENTRY.strip(), "entry must not be empty"
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
os.chmod('/output/entry.txt', 0o644)
