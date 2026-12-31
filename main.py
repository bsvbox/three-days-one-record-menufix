import os

# Day 1 record from runbynobody.com, copied word for word.
# Days 2 and 3 replace this text with the newer stamped record.
record = 'MenuFix, which sells: Turns messy takeout menu photos into clean allergen-tagged kitchen prep tables in two hours.\nThe job: Tag Peanut, Sesame, Soy, Gluten, Dairy or VERIFY for: (1) Sesame Cucumber $6; (2) Shrimp Wonton Soup w/ house chili oil $12; (3) Peanut Noodles $11; (4) Tofu Bibimbap w/…\nThe work: | Item | Peanut | Sesame | Soy | Gluten | Dairy | / |---|---|---|---|---|---| / | Sesame…\nThe Shift Lead, 57 out of 100: Sesame Cucumber gluten says not named, but your note calls its dressing an unlisted sauce, so that cell must be VERIFY. Fix it and cut the Notes paragraph.\nThe work again: | Item | Peanut | Sesame | Soy | Gluten | Dairy | / |---|---|---|---|---|---| / | Sesame Cucumber $6 | VERIFY | YES | VERIFY | VERIFY | VERIFY | / | Shrimp Wonton Soup w/ house chili oil $12 |…\nThe Shift Lead, 91 out of 100, good work: Every cell now follows the rule, unlisted sauces are VERIFY, and the notes are gone. Wrapper wheat is flagged. You start on the next shift.'
assert 1 <= len(record) <= 1000, len(record)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(record)
print(record)
