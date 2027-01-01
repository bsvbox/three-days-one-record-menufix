import os

# Day 2 record from runbynobody.com, copied word for word.
# Day 3 replaces this text with the newer stamped record.
record = 'Split Bill Sheets, which sells: One-page split sheets for group meals: who owes what, exact to the cent, ready to send.\nThe job: Make the last part: a harder split where one person pays for a shared appetizer split three ways, one guest arrives late and shares only dessert, and a 15% service charge replaces tip; show each share and the one-line…\nThe work: The harder split, with a late guest | Fictional split | USD / Maya owes $33.75 / Lemon chicken $18.00 + shared appetizer third…\nThe Shift Lead, 74 out of 100: Every share sums to $96.88, and the message names each amount. Send it out.\nThe work again: The harder split, with a late guest | Fictional split | USD / Maya owes $33.75 / Lemon chicken $18.00 + shared appetizer third $6.00 + dessert quarter $3.00 = $27.00 / Tax $2.70 + service $4.05 / Leo owes $31.25 / Mushroom pasta $16.00 + shared…\nThe Shift Lead, 89 out of 100, good work: The rounding is explained where it happens, and every share meets the bill to the cent. Send it.'
assert 1 <= len(record) <= 1000, len(record)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(record)
print(record)
